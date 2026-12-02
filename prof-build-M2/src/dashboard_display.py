"""Dashboard-only labels and formatting; stored numbers and exports stay exact."""
import math

import pandas as pd


LABELS = {
    'source_code': 'Origin country code', 'destination_code': 'Receiving country code',
    'sending_country': 'Origin country', 'receiving_country': 'Receiving country',
    'destination_name': 'Receiving country', 'reporting_period': 'Survey quarter',
    'period_start': 'Quarter start date', 'service_id': 'Service ID',
    'collection_date': 'Quote collection date', 'provider': 'Provider',
    'access_point': 'Sender access method', 'channel_category': 'Service channel',
    'pickup_method': 'Recipient payout method', 'transparent': 'Exchange rate disclosed',
    'transfer_amount_usd': 'Transfer amount (USD)', 'fee_currency': 'Fee currency',
    'transfer_fee': 'Transfer fee (stated currency)',
    'median_transfer_fee': 'Median transfer fee (stated currency)',
    'minimum_transfer_fee': 'Lowest transfer fee (stated currency)',
    'maximum_transfer_fee': 'Highest transfer fee (stated currency)',
    'transfer_fee_usd': 'Transfer fee (USD)', 'fx_margin_usd': 'Exchange-rate margin (USD)',
    'component_total_usd': 'Fee plus exchange-rate margin (USD)',
    'published_total_usd': 'Published total cost (USD)',
    'component_minus_published_usd': 'Components minus published total (USD)',
    'breakdown_status': 'Dollar breakdown availability', 'disclosure_status': 'Exchange-rate disclosure',
    'total_cost_pct': 'Total cost (%)', 'median_total_cost': 'Median total cost (%)',
    'exchange_rate_margin': 'Exchange-rate margin (%)',
    'median_exchange_margin': 'Median exchange-rate margin (%)',
    'observations': 'Eligible cost quotes', 'total_quotes': 'Total quotes',
    'non_transparent_quotes': 'Quotes without disclosed exchange rate',
    'non_transparent_quote_share': 'Quotes without disclosed exchange rate (%)',
    'non_transparent_exclusions': 'Costs excluded: exchange rate undisclosed (quotes)',
    'transparent_missing_cost_quotes': 'Costs excluded: disclosed rate but missing cost (quotes)',
    'coverage_pct': 'Quotes with eligible total cost (%)',
    'eligible_cost_quotes': 'Eligible cost quotes', 'fee_observations': 'Eligible fee quotes',
    'eligible_fee_quotes': 'Eligible fee quotes', 'fx_margin_observations': 'Eligible exchange-rate margin quotes',
    'zero_fee_quotes': 'Quotes with zero transfer fee',
    'internet_median_pct': 'Internet-only median total cost (%)',
    'counter_median_pct': 'Counter-only median total cost (%)',
    'internet_eligible_quotes': 'Internet-only eligible cost quotes',
    'counter_eligible_quotes': 'Counter-only eligible cost quotes',
    'counter_minus_internet_percentage_points': 'Counter minus Internet median cost (percentage points)',
    'counter_minus_internet_usd': 'Counter minus Internet median cost (USD)',
    'cost_normalized': 'Relative cost (0 to 1)',
    'transparency_normalized': 'Undisclosed exchange-rate share (0 to 1)',
    'relevance_normalized': 'Community evidence component (0 to 1)',
    'campaign_priority_score': 'Campaign priority score', 'unscored_reasons': 'Scoring status',
    'cost_weight': 'Cost weight (0 to 1)', 'transparency_weight': 'Disclosure weight (0 to 1)',
    'relevance_weight': 'Community evidence weight (0 to 1)',
    'relevance_rating': 'Community evidence rating (0 to 5)',
    'relevance_rationale': 'Community evidence rationale', 'relevance_evidence_source': 'Community evidence source',
    'relevance_evidence_date': 'Community evidence date',
    'population_estimate': 'Estimated population (people)',
    'margin_of_error': 'Population margin of error (people)',
    'county_foreign_born_total': 'County foreign-born population (people)',
    'county_total_margin_of_error': 'County population margin of error (people)',
    'acs_category': 'ACS population category', 'match_status': 'Country matching status',
    'Component value': 'Component value (0 to 1)', 'Weight': 'Weight (0 to 1)',
    'Contribution': 'Weighted score contribution',
}
COUNTS = {'observations', 'total_quotes', 'non_transparent_quotes', 'non_transparent_exclusions',
          'transparent_missing_cost_quotes', 'eligible_cost_quotes', 'fee_observations',
          'eligible_fee_quotes', 'fx_margin_observations', 'zero_fee_quotes',
          'internet_eligible_quotes', 'counter_eligible_quotes', 'population_estimate',
          'margin_of_error', 'county_foreign_born_total', 'county_total_margin_of_error',
          'Eligible cost quotes', 'Total quotes', 'Flagged quotes'}
MONEY = {'transfer_fee', 'median_transfer_fee', 'minimum_transfer_fee', 'maximum_transfer_fee',
         'transfer_amount_usd', 'transfer_fee_usd', 'fx_margin_usd', 'component_total_usd',
         'published_total_usd', 'component_minus_published_usd', 'counter_minus_internet_usd'}
SCORES = {'campaign_priority_score', 'Score', 'cost_normalized', 'transparency_normalized',
          'relevance_normalized', 'cost_weight', 'transparency_weight', 'relevance_weight',
          'Component value', 'Weight', 'Contribution'}


def number(value, decimals=3, trim=True):
    """Readable finite numbers; retain the sign of tiny nonzero costs."""
    if pd.isna(value):
        return 'Unavailable'
    if isinstance(value, str):
        return value
    if not math.isfinite(value):
        return 'Unavailable'
    text = f'{value:,.{decimals}f}'
    if value != 0 and round(value, decimals) == 0:
        return f'{value:.3g}'  # e.g. -0.0004, never misleading -0.00
    if trim and decimals:
        text = text.rstrip('0').rstrip('.')
    return text.lstrip('-') if value == 0 else text


def _display_parts(data, undisclosed=None):
    """Shared precision/labels for the grid and explicitly readable cell text."""
    out = data.copy(deep=True)
    formatters = {}
    for col in out:
        if col == 'unscored_reasons':
            out[col] = out[col].map(lambda values: '; '.join(values) or 'Available')
        if pd.api.types.is_datetime64_any_dtype(out[col]):
            out[col] = out[col].dt.strftime('%Y-%m-%d')
        if pd.api.types.is_numeric_dtype(out[col]):
            decimals = 0 if col in COUNTS else 2 if col in MONEY else 3
            if col in SCORES:
                decimals = 9
                distinct = out[col].dropna().unique()
                while decimals < 16 and len({number(v, decimals) for v in distinct}) < len(distinct):
                    decimals += 1
            if col == 'non_transparent_quote_share':
                formatters[col] = lambda value: number(value * 100)
            else:
                formatters[col] = lambda value, d=decimals, trim=col not in MONEY: number(value, d, trim)
    indices, columns = [], []
    if undisclosed is not None:
        columns = [c for c in ('total_cost_pct', 'exchange_rate_margin') if c in out]
        indices = out.index[undisclosed.reindex(out.index, fill_value=False)]
        if columns and len(indices):
            # These are unavailable by eligibility; retain NaN in numeric downloads.
            out.loc[indices, columns] = float('nan')
    labels = {c: column_label(c) for c in out}
    out.rename(columns=labels, inplace=True)
    return out, {labels[c]: f for c, f in formatters.items()}, indices, [labels[c] for c in columns]


def column_label(column):
    return LABELS.get(column, column.replace('_', ' ').capitalize() if '_' in column else column)


def display_table(data, undisclosed=None):
    """Styler keeps numeric Arrow/CSV values and sorting separate from display text."""
    out, formatters, indices, columns = _display_parts(data, undisclosed)
    style = out.style.format(formatters, na_rep='Unavailable')
    if len(indices) and columns:
        style.format(na_rep='Unknown: non-transparent', subset=pd.IndexSlice[indices, columns])
    return style


def readable_frame(data, positions, undisclosed=None):
    """Format only the requested rows, choosing score precision over the full view."""
    out, formatters, indices, columns = _display_parts(data, undisclosed)
    out = out.iloc[list(positions)].copy()
    for column in out:
        formatter = formatters.get(column, str)
        out[column] = out[column].map(lambda value: 'Unavailable' if pd.isna(value) else formatter(value))
        if column in columns:
            out.loc[out.index.isin(indices), column] = 'Unknown: non-transparent'
    return out


def comparison_display(results):
    """Numeric dashboard comparison; HTML briefing retains its existing formatter."""
    df = results.corridor_summary
    return pd.DataFrame({
        'Receiving country': df.receiving_country,
        'Median total cost (%)': df.median_total_cost,
        'Eligible cost quotes': df.observations,
        'Flagged / total quotes (%)': [
            f'{r.non_transparent_quotes:,} / {r.total_quotes:,} ({number(100 * r.non_transparent_quote_share)}%)'
            if r.total_quotes > 0 and pd.notna(r.non_transparent_quote_share) else 'Unavailable'
            for r in df.itertuples()],
        'Score': df.campaign_priority_score,
        'Scoring status': df.unscored_reasons.map(lambda reasons: '; '.join(reasons) or 'Available'),
    })
