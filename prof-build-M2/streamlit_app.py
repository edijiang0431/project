"""Local RemitRight LA dashboard; no notebook or Jupyter kernel required."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import subprocess

import pandas as pd
import streamlit as st

from src.contracts import CHANNELS, RELEVANCE, ScoringWeights, period_key
from src.dashboard_workflow import DashboardSession
from src.accessible_tables import companion
from src.dashboard_display import display_table, numeric_grid, comparison_display, number
from src.dashboard_presentation import (
    COMMUNITY_MODE, COST_MODE, MODES, POOLING, DIRECTION, default_weights,
    current_warnings, score_contributions, small_sample_messages,
    period_grid, trend_figure, recent_provider_rows, channel_period_details, quarter_label,
    pricing_caveats,
    COST_SAMPLE_CAUTION, cost_sample_messages,
    QUARTERLY_COST_SAMPLE_CAUTION, quarterly_cost_sample_groups,
)
from src.load_data import load_data, load_preparation_metadata
from src.load_relevance import load_relevance, validate_relevance
from src.acs_evidence import ACS_SOURCE, SOURCE_URL, LIMITATION as ACS_LIMITATION, acs_relevance
from src.rendering import LIMITATIONS, ACCESS_CHECKLIST, PAYOUT_NOTE, fee_distribution_figures, record_caution_messages
from src.evidence_summaries import channel_cost_comparison, cost_coverage, key_findings, fee_distribution, service_cost_breakdown
import matplotlib.pyplot as plt
from src.period_presets import latest_four_calendar_quarters

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data' / 'rpw_usa_clean.csv.gz'
EVIDENCE = ROOT / 'inputs' / 'community_relevance.csv'
ACS_EVIDENCE = ROOT / 'inputs' / 'acs_b05006_la.csv'


@st.cache_resource(show_spinner=False)
def log_runtime_commit():
    """Record the checkout used by the running app when Git metadata is available."""
    try:
        result = subprocess.run(
            ['git', 'rev-parse', '--verify', 'HEAD'],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=2,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return
    commit = result.stdout.strip()
    if re.fullmatch(r'[0-9a-f]{40}', commit):
        print(f'RemitRight LA runtime commit: {commit}', flush=True)


def table(data, name, undisclosed=None, scope="Saved analysis results; selections shown under Saved analysis apply.", cautions=()):
    """Only displayed text is rounded; numeric sorting and CSV retain precision."""
    # This threshold chooses transport, never limits rows or calculation inputs.
    if data.size > 262144:
        frame, config, explanation = numeric_grid(data, undisclosed)
        st.caption(explanation)
        st.dataframe(frame, column_config=config, hide_index=True, width='stretch')
    else:
        styled = display_table(data, undisclosed)
        with pd.option_context('styler.render.max_elements', max(262144, data.size),
                               'styler.render.max_rows', None, 'styler.render.max_columns', None):
            st.dataframe(styled, hide_index=True, width='stretch')
    companion(data, name, scope, cautions, undisclosed)


def evidence_controls(session):
    with st.sidebar.expander('Community evidence', expanded=False):
        st.caption('Choose documented researcher ratings or the optional ACS community-size proxy. Loading does not overwrite files. Population is not a measure of remittance activity or community need.')
        st.download_button('Download community CSV template', ','.join(RELEVANCE) + '\n', file_name='community_relevance_template.csv', mime='text/csv', key='evidence_template', on_click='ignore')
        st.caption('Required columns: destination_code, relevance_rating, rationale, evidence_source, evidence_date. Ratings: 0 to 5; dates: YYYY-MM-DD.')
        source = st.radio('Evidence source', ['Project CSV', ACS_SOURCE, 'Upload CSV', 'No community evidence'], key='evidence_source')
        upload = st.file_uploader('Community evidence CSV', type=['csv'], key='evidence_upload') if source == 'Upload CSV' else None
        try:
            if source == ACS_SOURCE:
                raw = ACS_EVIDENCE.read_bytes()
                token = (source, sha256(raw).hexdigest())
                details = pd.read_csv(BytesIO(raw))
                st.caption(ACS_LIMITATION)
                st.markdown(f'[US Census Bureau: ACS 2024 5-year, Table B05006]({SOURCE_URL})')
                st.caption('Scoring rule: rating = 5 × country estimate / ALL county foreign-born residents. The composite divides by 5, so its community input is that population share. This is a design choice, not a Census rating. Evidence date is retrieval date; the survey covers 2020–2024. Uncertainty is shown but is not propagated into the score.')
                if details.margin_of_error.ge(details.population_estimate).any():
                    st.warning('Some population estimates have a margin of error as large as or larger than the estimate. Their small differences do not provide firm evidence for ranking communities; review the uncertainty before using the score.')
                table(details[['destination_name', 'acs_category', 'population_estimate', 'margin_of_error', 'county_foreign_born_total', 'county_total_margin_of_error', 'match_status']], 'ACS evidence preview', scope='Optional population evidence preview; loading and Update analysis are required to apply it.')
                st.download_button('Download ACS evidence details', raw, file_name=ACS_EVIDENCE.name, mime='text/csv', key='acs_details', on_click='ignore')
            elif source == 'Project CSV':
                exists = EVIDENCE.exists()
                raw = EVIDENCE.read_bytes() if exists else b''
                token = (source, sha256(raw).hexdigest() if exists else 'missing')
                if not exists:
                    st.caption('The optional project CSV is absent. Continuing with no community evidence, matching the notebook.')
            elif source == 'No community evidence':
                raw = (','.join(RELEVANCE) + '\n').encode('utf-8')
                token = (source, sha256(raw).hexdigest())
            else:
                raw = upload.getvalue() if upload else None
                token = (source, sha256(raw).hexdigest()) if raw is not None else None
        except OSError as exc:
            raw, token = None, None
            st.error(f'Cannot read community evidence: {exc}')
        if raw and source == 'Upload CSV':
            try:
                preview = pd.read_csv(BytesIO(raw), dtype=str, keep_default_na=False)
                st.caption(f'Chosen upload: {upload.name}. Preview only; not applied until loaded and analysis updated. Showing up to 10 of {len(preview)} rows.')
                if preview.empty:
                    st.info('This CSV has a header but no evidence rows. No ratings will be inferred; community relevance remains unavailable.')
                else:
                    table(preview.head(10), 'Community CSV preview', scope='First ten CSV preview rows only; these are not necessarily applied to saved results.')
            except (ValueError, UnicodeError) as exc:
                st.error(f'CSV preview could not be read: {exc}')
        if 'relevance' not in st.session_state:
            st.session_state.relevance = pd.DataFrame(columns=['destination_code', 'relevance_rating', 'rationale', 'evidence_source', 'evidence_date'])
            st.session_state.evidence_token = None
            st.session_state.evidence_error = None
            # Match notebook startup: load the project CSV once, even when header-only.
            if source == 'Project CSV' and raw is not None:
                try:
                    st.session_state.relevance = load_relevance(EVIDENCE, set(session.quotes.destination_code))
                    st.session_state.evidence_token = token
                except (ValueError, OSError) as exc:
                    st.session_state.evidence_error = str(exc)
        if st.button('Load community evidence', key='load_evidence'):
            st.session_state.pop('export_artifact', None)
            try:
                if raw is None:
                    raise ValueError('Choose a CSV file first.')
                if source == ACS_SOURCE:
                    rel = acs_relevance(pd.read_csv(BytesIO(raw)), set(session.quotes.destination_code))
                elif source == 'Project CSV':
                    rel = load_relevance(EVIDENCE, set(session.quotes.destination_code))
                else:
                    rel = validate_relevance(pd.read_csv(BytesIO(raw), dtype=str, keep_default_na=False), set(session.quotes.destination_code))
                st.session_state.relevance = rel
                st.session_state.evidence_token = token
                st.session_state.evidence_error = None
            except (ValueError, OSError, UnicodeError) as exc:
                st.session_state.evidence_token = None
                st.session_state.evidence_error = str(exc)
        ready = token is not None and token == st.session_state.evidence_token
        if st.session_state.evidence_error:
            st.error(st.session_state.evidence_error)
        if not ready:
            st.warning('Load the selected community evidence before updating or exporting.')
        else:
            st.caption(f'{len(st.session_state.relevance)} evidence rows loaded. Use Load community evidence after editing the CSV.')
    if ready:
        st.sidebar.caption(f'Loaded evidence: {source}, {len(st.session_state.relevance)} rows. Applied to results only after Update analysis.')
    else:
        st.sidebar.caption('Evidence pending or invalid. Load a valid CSV, or choose No community evidence and load that explicit choice.')
    return ready


def raw_table(data, name, cautions=(), scope="Saved analysis technical values; technical identifiers remain available."):
    if data.empty:
        st.info('No rows for this view. No values have been substituted for missing evidence.')
        return
    st.caption('Display values are rounded; numeric sorting and table CSV downloads retain stored precision. Missing values are unavailable, not zero. Technical identifiers remain available.')
    table(data, name, cautions=cautions, scope=scope)


def period_summary_text(results):
    m = results.metadata
    if not m.resolved_periods:
        return 'No selected survey quarters'
    first, last = map(quarter_label, (m.resolved_periods[0], m.resolved_periods[-1]))
    observed = results.period_summary.reporting_period.nunique()
    return f'{first} to {last} | {len(m.resolved_periods)} selected survey quarters; {observed} observed with matching quotes'


def provider_table(rows, name, cautions=()):
    if rows.empty:
        st.info('No historical sampled quotes match this view-only search or drill-down. The saved analysis is unchanged.')
        return
    out = service_cost_breakdown(rows)
    out['reporting_period'] = out.reporting_period.map(quarter_label)
    out['collection_date'] = out.collection_date.dt.strftime('%Y-%m-%d')
    out['disclosure_status'] = out.transparent.map({'yes': 'Transparent', 'no': 'Flagged non-transparent'})
    visible = ['service_id', 'provider', 'receiving_country', 'reporting_period', 'collection_date', 'channel_category', 'pickup_method', 'total_cost_pct', 'disclosure_status', 'transfer_fee', 'fee_currency', 'exchange_rate_margin', 'transfer_fee_usd', 'fx_margin_usd', 'component_total_usd', 'published_total_usd', 'component_minus_published_usd', 'breakdown_status']
    # Formatting helper preserves original eligibility and labels undisclosed cost/margin.
    display = out[visible + ['transparent', 'access_point']].copy()
    st.caption(PAYOUT_NOTE)
    table(display.drop(columns=['transparent', 'access_point']), name, undisclosed=display.transparent.eq('no'), cautions=cautions, scope='Current view-only provider search/filter or channel drill-down rows from the saved analysis. Complete HTML briefings retain all saved provider rows. ' + PAYOUT_NOTE)
    with st.expander('Technical identifiers and stored provider values'):
        raw_table(rows, name + ' technical values', cautions=cautions, scope='The same current view-only provider rows, including stored identifiers and the transfer basket. Full saved briefings retain all rows.')


def show_results(results, record_cautions=None):
    m = results.metadata
    st.subheader('Saved analysis')
    record_messages = ()
    if record_cautions is not None:
        record_cautions.require_results(results)
        record_messages = record_caution_messages(record_cautions)
        if record_messages:
            with st.expander('Affected historical records: cost and source-data cautions'):
                st.caption('Complete saved-result records, independent of provider search and pending controls. All published rows and values are retained.')
                for title, explanation, records in record_cautions.sections():
                    st.subheader(title)
                    st.write(explanation)
                    displayed = records.copy()
                    displayed['reporting_period'] = displayed.reporting_period.map(quarter_label)
                    table(displayed, title, cautions=(explanation,))
    names = [d.destination_name for d in m.resolved_destinations]
    country_summary = ', '.join(names) if len(names) <= 3 else f'{len(names)} receiving countries'
    st.write(f'USA to {country_summary} | USD {m.transfer_amount_usd} | {period_summary_text(results)}')
    weight_text = f'cost {number(m.weights.cost)}, disclosure {number(m.weights.transparency)}'
    if m.scoring_mode == COMMUNITY_MODE:
        weight_text += f', community {number(m.weights.relevance)}'
    st.write(f'Executed mode: **{m.scoring_mode}**. Applicable weights (rounded): {weight_text}. Exact weights are in Complete executed settings.')
    st.subheader('Key findings and evidence readiness')
    findings = key_findings(results)
    for finding in findings.to_dict('records'):
        with st.expander(finding['Country'] + ' — findings and next steps', expanded=len(findings) <= 3):
            st.write(finding['Price evidence'])
            st.write('Community evidence: ' + finding['Community evidence'])
            st.write('Next step: ' + finding['Next step'])
    counts = st.columns(3)
    counts[0].metric('Matching quotes', f'{m.matching_row_count:,}')
    counts[1].metric('Eligible cost quotes', f'{int(results.corridor_summary.observations.sum()):,}')
    counts[2].metric('Non-transparent quotes', f'{int(results.corridor_summary.non_transparent_quotes.sum()):,}')
    st.caption('Historical sampled services, not customers, transaction volumes, or market shares. Non-transparent and missing costs are excluded from cost medians, not from disclosure denominators.')
    negative_cautions = (*pricing_caveats(results), *record_messages)
    pooled_cautions = (COST_SAMPLE_CAUTION, *cost_sample_messages(results, 'ranking'), *negative_cautions)
    channel_cautions = (COST_SAMPLE_CAUTION, *small_sample_messages(results), *negative_cautions)
    for message in negative_cautions:
        st.warning(message)
    if m.matching_row_count == 0:
        st.info('No matching quotes for these receiving countries and periods. Choose another selection and Update analysis; no cost or score is available.')
    else:
        summary, trends, channels, fees, providers = st.tabs(['Corridor comparison', 'Survey quarters', 'Channels', 'Fees and FX margins', 'Provider evidence'])
        with summary:
            st.caption('Pooled actual costs and counts come first. Missing scores do not erase descriptive price evidence.')
            table(comparison_display(results), 'Corridor comparison', cautions=pooled_cautions)
            st.caption(COST_SAMPLE_CAUTION)
            ranking_cautions = cost_sample_messages(results, 'ranking')
            if ranking_cautions:
                st.warning('Corridor median cautions:\n\n' + '\n'.join('- ' + message for message in ranking_cautions))
            if results.corridor_summary.campaign_priority_score.isna().any():
                st.info('Some scores are unavailable. See Scoring status and the input guidance below; missing components remain unavailable.')
            for message in current_warnings(results):
                st.info(message)
            absent = [d.destination_name for d in m.resolved_destinations if d.destination_code not in set(results.corridor_summary.destination_code)]
            if absent:
                st.info('No matching quotes in the selected periods for: ' + ', '.join(absent))
            st.caption(DIRECTION)
            with st.expander('Score components, contributions and exact calculated fields'):
                st.write('Contribution = applicable weight times component. A missing zero-weight component contributes zero but its component value stays unavailable. Positive-weight missing components leave the total score unavailable.')
                st.write('Relative cost uses all available USA-origin corridors for the selected periods and basket, before displayed-country filtering. At least two valid reference medians are required. Equal medians normalize to zero; actual costs are unchanged.')
                st.write(vars(m.cost_reference) if m.cost_reference is not None else 'Reference metadata unavailable.')
                raw_table(score_contributions(results), 'Score contributions', cautions=pooled_cautions)
                raw_table(results.corridor_summary, 'Corridor calculated fields', cautions=pooled_cautions)
        with trends:
            st.caption(POOLING)
            if m.calendar_window:
                st.info(f'Requested calendar window: {quarter_label(m.calendar_window[0])} to {quarter_label(m.calendar_window[-1])}. Missing survey quarters remain gaps.')
                for destination in m.resolved_destinations:
                    usable = results.period_summary.loc[results.period_summary.destination_code.eq(destination.destination_code), 'median_total_cost'].notna().sum()
                    if usable < 2:
                        st.warning(destination.destination_name + ': fewer than two usable time points; no trend conclusion.')
            scale = st.radio('Cost chart scale', ['Start at zero', 'Focus on variation'], horizontal=True, key='cost_scale')
            st.caption('Scale changes only this chart. Focus on variation uses a tighter axis and can magnify apparent changes. All quarterly points remain. Offline charts use the zero-inclusive scale.')
            grid = period_grid(results)
            if grid['Median total cost (%)'].lt(0).any():
                st.info('Valid negative costs are present. The zero-inclusive scale extends below zero so these observations are not clipped.')
            st.plotly_chart(trend_figure(results, 'cost', scale), width='stretch', key='cost_trend')
            st.caption('Numbers in parentheses are eligible cost quote counts.')
            trend_cautions, zero_cost_quarters = quarterly_cost_sample_groups(results)
            if trend_cautions:
                st.warning(QUARTERLY_COST_SAMPLE_CAUTION + '\n\n' + '\n'.join('- ' + message for message in trend_cautions))
            if zero_cost_quarters:
                st.info('No eligible cost quotes; no median is available for:\n\n' + '\n'.join('- ' + message for message in zero_cost_quarters))
            st.subheader('Usable-cost coverage for the selected basket')
            st.caption('Eligible costs / all matching quotes. Transparent quotes with missing costs are separate from non-transparent exclusions. Missing surveys and zero-quote selections have unavailable coverage.')
            quarter_cautions = (COST_SAMPLE_CAUTION, *negative_cautions)
            if trend_cautions:
                quarter_cautions += (QUARTERLY_COST_SAMPLE_CAUTION + '\n\n' + '\n'.join('- ' + message for message in trend_cautions),)
            if zero_cost_quarters:
                quarter_cautions += ('No eligible cost quotes; no median is available for:\n' + '\n'.join(zero_cost_quarters),)
            table(cost_coverage(results), 'Usable-cost coverage', cautions=quarter_cautions)
            st.caption('Hover for country, quarter, actual median cost percentage and eligible quote count. One observed point does not establish a trend.')
            st.subheader('Disclosure trend')
            st.caption('Flagged quotes / all matching quotes, displayed as a percentage. A zero means no sampled quote was flagged; it is not proof about every service in the market.')
            st.plotly_chart(trend_figure(results, 'disclosure'), width='stretch', key='disclosure_trend')
            st.caption('Gaps are never filled with zero or interpolated. No survey data = absent globally; Not selected = available but excluded; No data = no usable value for this destination and metric.')
            with st.expander('Quarter-by-quarter values and gap classifications'):
                display = grid.copy()
                display['Non-transparent share (%)'] = 100 * display.pop('Disclosure share')
                table(display.drop(columns=['Code', 'Period']), 'Quarterly values and gaps', cautions=quarter_cautions)
                raw_table(results.period_summary, 'Quarterly calculated fields', cautions=quarter_cautions)
        with channels:
            st.caption('Internet-only, Counter-only, Mixed and Other/unknown remain separate. These are different sampled services and periods; comparisons do not show that switching causes savings or identify a best channel.')
            with st.expander('Internet-access discussion checklist'):
                st.caption('Discuss with the sender before encouraging a switch. These are questions, not inferred personal facts; this app stores no answers.')
                for question in ACCESS_CHECKLIST:
                    st.markdown('- ' + question)
            columns = ['receiving_country', 'channel_category', 'median_total_cost', 'observations', 'total_quotes', 'non_transparent_quotes', 'non_transparent_quote_share']
            channel_display = results.channel_summary[columns].copy()
            channel_display['non_transparent_quote_share'] *= 100
            channel_display = channel_display.rename(columns={'non_transparent_quote_share': 'Non-transparent quotes (%)'})
            table(channel_display, 'Channel comparison', cautions=channel_cautions)
            st.subheader('Channel median difference in dollars')
            st.caption('Counter-only minus Internet-only, in percentage points and USD-equivalent dollars for the selected basket. Positive means counter services have the higher median; this is not guaranteed individual savings.')
            table(channel_cost_comparison(results), 'Channel median differences', cautions=channel_cautions)
            for message in small_sample_messages(results):
                st.warning(message)
            with st.expander('Channel period and provider details (view-only drill-down)'):
                st.caption('These controls affect only this evidence view, not the saved analysis, score or complete HTML export.')
                country = st.selectbox('Channel receiving country', sorted(results.channel_summary.receiving_country.unique()), key='channel_country')
                channel = st.selectbox('Channel category', CHANNELS, key='channel_category')
                details, rows = channel_period_details(results, country, channel)
                if rows.empty:
                    st.info('No observations for this channel and receiving country in the saved selection. No median is fabricated.')
                else:
                    details['reporting_period'] = details.reporting_period.map(quarter_label)
                    table(details, 'Channel quarterly details', cautions=channel_cautions, scope='Current view-only channel/country drill-down from the saved analysis.')
                    provider_table(rows, 'Channel provider evidence', cautions=negative_cautions)
        with fees:
            st.caption('Transfer fees are in the stated fee currency; exchange-rate margins are percentages. Each has its own eligible observation count. Separately calculated medians cannot simply be added to reproduce median total cost, even after converting units.')
            table(results.fee_summary, 'Transfer fee medians', cautions=negative_cautions)
            table(results.fx_margin_summary, 'Exchange-rate margin medians', cautions=negative_cautions)
            st.subheader('Visible-fee distribution')
            st.caption('Transparent nonmissing fees only, grouped by actual currency. Zero visible fee is not zero total cost. Box plots describe sampled services, not customer usage.')
            table(fee_distribution(results), 'Visible-fee distribution', cautions=negative_cautions)
            for figure in fee_distribution_figures(results):
                st.pyplot(figure)
                plt.close(figure)
        with providers:
            st.caption(f'Historical sampled quotes: all {m.matching_row_count:,} matching service rows are accessible. Initial order: most recent selected quarter, collection date, then provider/country/service ID. Search and sort affect only this table; complete exports retain all matching rows.')
            query = st.text_input('Search provider evidence', placeholder='e.g. MoneyGram 2025 Q3',
                                  help='Every term must match the provider, destination, quarter, or service ID.',
                                  key='provider_search')
            sort = st.selectbox('Provider table ordering', ['Most recent selected records', 'Total cost (%)', 'Transfer fee', 'FX margin (%)', 'Provider'], key='provider_sort')
            ascending = st.checkbox('Ascending order for the selected field', key='provider_ascending')
            with st.expander('Optional provider-table numeric filters'):
                st.caption('View only: these filters do not change corridor scores, analytical eligibility or complete exports. Fee bounds are in each row\'s stated currency; do not compare currencies as if equal.')
                filters = {}
                for field, label in [('total_cost_pct', 'Total cost (%)'), ('transfer_fee', 'Transfer fee (stated currency)'), ('exchange_rate_margin', 'FX margin (%)')]:
                    low = st.number_input('Minimum ' + label, value=None, key='provider_min_' + field)
                    high = st.number_input('Maximum ' + label, value=None, key='provider_max_' + field)
                    filters[field] = (low, high)
                keep_unavailable = st.checkbox('Keep quotes with unavailable filtered metrics', value=True, key='provider_keep_unknown')
            try:
                rows = recent_provider_rows(results, query, sort, ascending, filters, keep_unavailable)
            except ValueError as exc:
                st.error(str(exc))
                rows = results.provider_details.iloc[:0].copy()
            st.caption('Dollar breakdown: FX margin (%) × selected USD-equivalent basket / 100; component total adds the USD fee. Full precision is retained. Published totals remain visible and may differ slightly due to source rounding. No non-USD fee conversion is assumed; unknown components stay unavailable.')
            st.caption(f'Showing {len(rows):,} of {m.matching_row_count:,} matching quotes. Missing costs are unavailable, not free. Row order is not a recommendation.')
            provider_table(rows, 'Provider evidence', cautions=negative_cautions)
    with st.expander('Complete executed settings'):
        st.write({'Origin': 'USA', 'Scoring mode': m.scoring_mode,
                  'Requested destinations': list(m.requested_destination_codes) or 'All available',
                  'Resolved destinations': [f'{d.destination_name} ({d.destination_code})' for d in m.resolved_destinations],
                  'Requested periods': list(m.requested_periods) or 'All available', 'Resolved periods': list(m.resolved_periods),
                  'Transfer basket (USD)': m.transfer_amount_usd,
                  'Exact weights': {'cost': repr(m.weights.cost), 'disclosure': repr(m.weights.transparency), 'community': repr(m.weights.relevance)},
                  'Actual collection date range': f'{m.collection_date_min} to {m.collection_date_max}' if m.collection_date_min is not None else 'Unavailable'})
    with st.expander('Community evidence applied to displayed results'):
        st.caption('This is the executed evidence snapshot. A newly chosen upload or loaded CSV is not applied until Update analysis succeeds.')
        if m.validated_relevance_snapshot:
            raw_table(pd.DataFrame([vars(r) for r in m.validated_relevance_snapshot]), 'Applied community evidence')
        else:
            st.info('No community evidence was applied. Descriptive costs and disclosure remain available; a positive community weight requires complete documented evidence for a composite score.')
        if m.scoring_mode == COST_MODE:
            st.write('Any evidence shown here is descriptive only. Community relevance is excluded from this score.')
    with st.expander('Methodology and score interpretation'):
        st.write(POOLING)
        st.write(DIRECTION)
        st.write('Cost normalization uses a shared reference of all available USA-origin corridors for the selected periods and basket. Country display filters do not change the bounds; periods, basket and data version can. Disclosure is the fraction flagged non-transparent. Community relevance uses the documented 0-5 input divided by 5. Researcher ratings and the optional ACS population-share proxy are different evidence sources; see the applied snapshot for the source and scoring rule. Neither measures actual remittance participation.')
        st.write({'Cost reference': vars(m.cost_reference) if m.cost_reference is not None else None, 'Data version (prepared SHA-256)': m.preparation.prepared_sha256})
    with st.expander('Historical-data limitations and attribution'):
        st.write(LIMITATIONS)
        st.write('Remittance Prices Worldwide, World Bank Group | CC BY 4.0. Adaptation: cleaned USA quotes and derived summaries.')
    with st.expander('Detailed preparation provenance and validation'):
        p = m.preparation
        st.write({'Source workbook': p.source_filename, 'Source SHA-256': p.source_sha256, 'Prepared file': p.prepared_filename, 'Prepared SHA-256': p.prepared_sha256, 'Prepared at (UTC)': str(p.prepared_at_utc)})
        for label, items in [('Validation', p.validation_summary), ('Reference comparison', p.change_summary), ('Preparation warnings', p.preparation_warnings), ('Runtime warnings', m.runtime_validation_warnings)]:
            st.write(label)
            for item in items:
                st.write(item)
            if not items:
                st.caption('None.')


def reset_mode_weights():
    weights = default_weights(st.session_state.scoring_mode)
    st.session_state.cost_weight = weights.cost
    st.session_state.transparency_weight = weights.transparency
    st.session_state.relevance_weight = weights.relevance
    st.session_state.pop('export_artifact', None)


def apply_recent_window():
    periods, window = latest_four_calendar_quarters(st.session_state.analysis_session.quotes.period.unique())
    st.session_state.periods = periods
    st.session_state.calendar_window = window
    st.session_state.apply_period_preset = True


def clear_calendar_window():
    st.session_state.calendar_window = ()


def export_inputs():
    """Read authoritative current controls/evidence on every fragment rerun."""
    state = st.session_state
    mode = state.scoring_mode
    weights = ScoringWeights(state.cost_weight, state.transparency_weight,
                             state.relevance_weight if mode == COMMUNITY_MODE else 0.0)
    args = (state.periods, state.destinations, state.amount, weights, state.relevance)
    source = state.evidence_source
    try:
        if source == ACS_SOURCE:
            token = (source, sha256(ACS_EVIDENCE.read_bytes()).hexdigest())
        elif source == 'Project CSV':
            token = (source, sha256(EVIDENCE.read_bytes()).hexdigest() if EVIDENCE.exists() else 'missing')
        elif source == 'No community evidence':
            token = (source, sha256((','.join(RELEVANCE) + '\n').encode('utf-8')).hexdigest())
        else:
            upload = state.get('evidence_upload')
            token = (source, sha256(upload.getvalue()).hexdigest()) if upload is not None else None
    except OSError:
        token = None
    ready = (token is not None and token == state.get('evidence_token')
             and not state.get('evidence_error'))
    return args, mode, state.get('calendar_window', ()), ready


@st.fragment
def export_controls():
    """Export events do not rerender unchanged grids/charts outside the fragment."""
    session = st.session_state.analysis_session
    args, mode, window, evidence_ready = export_inputs()
    current = evidence_ready and session.matches(*args, scoring_mode=mode, calendar_window=window)
    if not current:
        st.session_state.pop('export_artifact', None)
    st.subheader('Offline HTML briefing')
    st.caption('Create and download the exact saved analysis, with mode, weights, applied evidence, complete provider rows and embedded static charts. View-only search, sort and chart scale do not change the export.')
    if st.button('Create HTML briefing', key='export', disabled=not current):
        try:
            path = session.export(*args, output_dir=ROOT / 'exports', scoring_mode=mode, calendar_window=window)
            st.session_state.export_artifact = (path.name, path.read_bytes())
            st.success(f'Briefing created locally: {path.name}')
        except (ValueError, OSError) as exc:
            st.session_state.pop('export_artifact', None)
            st.error(str(exc))
    if current and 'export_artifact' in st.session_state:
        name, content = st.session_state.export_artifact
        st.download_button('Download HTML briefing', content, file_name=name, mime='text/html', key='download', on_click='ignore')


def main():
    st.set_page_config(page_title='RemitRight LA', page_icon=':material/currency_exchange:', layout='wide')
    log_runtime_commit()
    st.title('RemitRight LA')
    st.write('Historical U.S. remittance evidence for staff-selected outreach research. Mexico is illustrative, not a recommendation.')
    st.caption('Historical sampled quotes, not live prices. Check current prices and community relevance before publishing.')
    if 'analysis_session' not in st.session_state:
        try:
            with st.spinner('Validating and loading prepared data...'):
                prep = load_preparation_metadata(str(DATA) + '.validation.json', DATA)
                st.session_state.analysis_session = DashboardSession(load_data(DATA, prep), prep)
        except (ValueError, OSError) as exc:
            st.error(f'Historical data could not be loaded: {exc}. Check the bundled prepared data and validation metadata, then reload the app to retry.')
            st.stop()
    session = st.session_state.analysis_session
    names = session.quotes[['destination_code', 'destination_name']].drop_duplicates().set_index('destination_code').destination_name.to_dict()
    periods = sorted(session.quotes.period.unique(), key=period_key, reverse=True)
    with st.sidebar:
        st.header('Selected controls')
        st.caption('Destinations are receiving countries. Origin is USA. An empty list means all available countries.')
        destinations = st.multiselect('Destinations', sorted(names, key=lambda c: (names[c], c)), default=['MEX'], format_func=lambda c: f'{names[c]} ({c})', key='destinations')
        st.caption('Choose survey quarters. Empty means all available quarters; missing survey quarters remain gaps.')
        st.button('Latest four calendar quarters', on_click=apply_recent_window, key='latest_four')
        selected_periods = st.multiselect('Survey periods', periods, default=[periods[0]], format_func=quarter_label, key='periods', on_change=clear_calendar_window)
        window = st.session_state.get('calendar_window', ())
        if window:
            st.caption(f'Requested window: {quarter_label(window[0])} to {quarter_label(window[-1])}. Available surveys used: ' + ', '.join(map(quarter_label, selected_periods)) + '. Missing surveys remain gaps; no backfill.')
        st.caption('USD 200 or 500 selects the transfer-cost basket; it does not filter by provider fees.')
        amount = st.selectbox('Transfer amount (USD)', [200, 500], key='amount')
        mode = st.selectbox('Scoring mode', MODES, index=MODES.index(COST_MODE), key='scoring_mode', on_change=reset_mode_weights)
        action = st.container()
        st.caption('Update applies these selections. Saved-result settings remain unchanged until a successful update.')
        st.caption('Weights express relative importance in the selected score, not fees charged to the sender. Switching modes restores that mode\'s defaults.')
        defaults = default_weights(mode)
        with st.expander('Advanced scoring settings'):
            st.write('Each weight must be 0 to 1 and applicable weights must sum to 1 (tolerance 1e-9). Inputs are never silently normalized. Default cost/disclosure weights in the two-component mode are exactly 2/3 and 1/3.')
            cost = st.number_input('Cost weight', min_value=0.0, max_value=1.0, value=defaults.cost, step=0.01, format='%.12f', key='cost_weight')
            disclosure = st.number_input('Disclosure weight', min_value=0.0, max_value=1.0, value=defaults.transparency, step=0.01, format='%.12f', key='transparency_weight')
            relevance = st.number_input('Community relevance weight', min_value=0.0, max_value=1.0, value=defaults.relevance, step=0.01, format='%.12f', key='relevance_weight') if mode == COMMUNITY_MODE else 0.0
            st.caption(f'Applicable weight sum: {number(cost + disclosure + relevance, 9)}. No redistribution.')
        st.write(f'Selected mode: **{mode}**')
        st.caption(f'Applicable weights (rounded): cost {number(cost)}; disclosure {number(disclosure)}' + (f'; community {number(relevance)}' if mode == COMMUNITY_MODE else '; community excluded'))
        if mode == COST_MODE:
            st.caption('No community evidence is required for this score. Optional valid evidence remains available separately.')
        st.caption('Optional community evidence: choose ACS community-size proxy below, Load community evidence, then Update analysis; or upload documented researcher ratings using the CSV template.')
    evidence_ready = evidence_controls(session)
    args = (selected_periods, destinations, amount, ScoringWeights(cost, disclosure, relevance), st.session_state.relevance)
    with action:
        submitted = st.button('Update analysis', type='primary', key='update', disabled=not evidence_ready)
        submitted = (st.session_state.pop('apply_period_preset', False) and evidence_ready) or submitted
    initial = False
    if not st.session_state.get('initial_analysis_attempted', False):
        # Mark before execution: failures require an explicit retry, not every rerun.
        st.session_state.initial_analysis_attempted = True
        initial = evidence_ready and session.last_successful_results is None
    if submitted or initial:
        st.session_state.pop('export_artifact', None)
        try:
            with st.spinner('Updating analysis...'):
                session.analyze(*args, scoring_mode=mode, calendar_window=window)
        except (ValueError, TypeError) as exc:
            st.error(f"{'Initial analysis could not be created' if initial else 'Analysis could not be updated'}: {exc}. Correct the settings and click Update analysis to retry. Export is blocked.")
    current = evidence_ready and session.matches(*args, scoring_mode=mode, calendar_window=window)
    if session.last_successful_results is not None and session.current_run_valid:
        if not current:
            st.warning('Selected controls or evidence differ from the displayed results. Update analysis to apply them; export is blocked until the results match.')
        show_results(session.last_successful_results, session.data_cautions())
    else:
        st.info('Choose settings, then click Update analysis to display results.')
    export_controls()


if __name__ == '__main__':
    main()
