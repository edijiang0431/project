"""Observable prepared-record cautions for complete, saved analysis results.

These are disclosures, never corrections or alternate calculation inputs. The
prepared snapshot is required because provider_details omits retained fields
needed for the identical-profile comparison. Callers must supply the snapshot
used for the saved analysis, never pending controls or searched provider rows.
"""
from dataclasses import dataclass, field
from decimal import Decimal

import pandas as pd

from .contracts import PREPARED, require_columns


IDENTITY = ['destination_code', 'receiving_country', 'reporting_period',
            'provider', 'service_id', 'transfer_amount_usd', 'total_cost_pct',
            'published_total_usd']
PROFILE_COLUMNS = IDENTITY + ['profile_group', 'matching_record_count']
COMPONENT_COLUMNS = IDENTITY + ['nominal_amount_usd', 'fee_usd', 'margin_pct',
    'component_total_pct', 'published_minus_components_pp',
    'published_minus_components_usd', 'conditional_rounding_bound_pp']

EXCEEDS_EXPLANATION = (
    'Published values are retained; their accuracy has not been independently '
    'established. Check the original quote before citation. The USD equivalent '
    'is the published percentage multiplied by the selected nominal USD basket.')
PROFILES_EXPLANATION = (
    'These records match in every retained prepared field except service ID '
    '(including both baskets and the two derived fields). Different IDs may '
    'not represent distinct sampling units; unrecorded product distinctions '
    'and the cause remain unresolved. Recorded removal sensitivity changes '
    'some broad-selection medians and scores. All rows and values are retained; '
    'no deduplication is applied.')
COMPONENT_EXPLANATION = (
    'The documented comparison selects absolute published-minus-component '
    'differences greater than 0.05 percentage points. Components are USD fee '
    '/ recorded nominal USD amount × 100 + published FX margin (%). Differences '
    'are percentage points; USD differences multiply by the nominal amount / 100. '
    'If fee, margin and total are each independently rounded to the nearest '
    '0.01 in their stated units, the conservative rounding envelope is '
    '0.005 / nominal amount × 100 + 0.005 + 0.005 percentage points. '
    'Publisher rounding conventions are not independently established; the '
    'cause of these discrepancies remains unresolved. Published totals and all '
    'rows are retained; component totals are diagnostic evidence, not corrections. '
    'Check the original quote and included charges before citation.')


@dataclass(frozen=True)
class DataCautions:
    exceeds_principal: pd.DataFrame
    identical_profiles: pd.DataFrame
    component_residuals: pd.DataFrame
    saved_results: object = field(repr=False, compare=False)

    def require_results(self, results):
        if self.saved_results is not results:
            raise ValueError('Record cautions do not belong to these saved results')

    def sections(self):
        """Nonempty (title, explanation, complete numeric detail frame) sections."""
        sections = []
        if not self.exceeds_principal.empty:
            sections.append((
                f'Historical quoted cost exceeds the nominal amount sent: {len(self.exceeds_principal)} selected quotes',
                EXCEEDS_EXPLANATION, self.exceeds_principal))
        if not self.identical_profiles.empty:
            groups = self.identical_profiles.profile_group.nunique()
            sections.append((
                f'Identical retained profiles: {len(self.identical_profiles)} selected records in {groups} groups',
                PROFILES_EXPLANATION, self.identical_profiles))
        if not self.component_residuals.empty:
            sections.append((
                f'Published total differs from visible components: {len(self.component_residuals)} selected quotes',
                COMPONENT_EXPLANATION, self.component_residuals))
        return tuple(sections)


def _source_rows(results, prepared_quotes):
    require_columns(prepared_quotes, PREPARED)
    saved = results.provider_details
    if saved.service_id.duplicated().any() or prepared_quotes.id.duplicated().any():
        raise ValueError('Data cautions require unique service IDs in the saved results and prepared snapshot')
    indexed = prepared_quotes.set_index('id', drop=False)
    if not saved.service_id.isin(indexed.index).all():
        raise ValueError('Prepared snapshot does not contain every saved service ID')
    source = indexed.loc[saved.service_id.tolist()].reset_index(drop=True)
    prefix = 'cc1' if results.metadata.transfer_amount_usd == 200 else 'cc2'
    checks = {
        'service_id': source.id, 'provider': source.firm,
        'source_code': source.source_code, 'destination_code': source.destination_code,
        'receiving_country': source.destination_name, 'reporting_period': source.period,
        'transparent': source.transparent, 'collection_date': source.date,
        'transfer_fee': source[prefix + '_lcu_fee'],
        'fee_currency': source[prefix + '_lcu_code'],
        'total_cost_pct': source[prefix + '_total_cost_pct'].where(source.transparent.eq('yes')),
        'exchange_rate_margin': source[prefix + '_fx_margin'].where(source.transparent.eq('yes')),
    }
    try:
        for field, expected in checks.items():
            pd.testing.assert_series_equal(saved[field].reset_index(drop=True), expected,
                check_dtype=False, check_names=False, check_exact=True)
    except AssertionError as error:
        raise ValueError('Prepared snapshot disagrees with saved provider records') from error
    return source, prefix


def _saved_base(results):
    amount = results.metadata.transfer_amount_usd
    if isinstance(amount, bool) or not isinstance(amount, int) or amount not in (200, 500):
        raise ValueError('Data cautions require a selected USD 200 or USD 500 basket')
    saved = results.provider_details.reset_index(drop=True)
    if not saved.transfer_amount_usd.eq(amount).all():
        raise ValueError('Saved provider basket disagrees with analysis metadata')
    base = saved.loc[:, IDENTITY[:-1]].copy()
    base['published_total_usd'] = base.total_cost_pct * amount / 100
    eligible = saved.transparent.eq('yes') & saved.total_cost_pct.notna()
    return saved, base, eligible


def published_cost_exceeds_principal(results):
    """Standalone E1 check needing only complete saved provider_details.

    This does not assess identical retained profiles or source component units.
    Raw export callers lacking a prepared snapshot must disclose those checks
    as unassessed, rather than represent empty tables as an all-clear result.
    """
    saved, base, eligible = _saved_base(results)
    return base.loc[eligible & saved.total_cost_pct.gt(100)].reset_index(drop=True)


def data_cautions(results, prepared_quotes, source_preparation):
    """Build all cautions without altering saved results or the source snapshot.

    The >100% rule uses transparent, known selected-basket published costs.
    Identical profiles compare ALL PREPARED fields except id, with missing
    values matching missing values. Residuals use the existing R7 >.05pp
    comparison, not a new accuracy threshold. Only known USD components and a
    recorded nominal USD amount equal to the selected basket are comparable.

    source_preparation must describe the already validated load_data snapshot
    supplied by its owning DashboardSession. Its full metadata/fingerprint is
    checked against the saved analysis, as are all shared quote identity and
    pricing fields. A compressed-file hash cannot be reconstructed from a
    DataFrame: callers must not modify hidden retained fields and reuse the old
    preparation record. No file is read, hashed or reloaded by this helper.
    """
    if source_preparation != results.metadata.preparation:
        raise ValueError('Prepared source metadata/fingerprint disagrees with saved analysis')
    saved, base, eligible = _saved_base(results)
    amount = results.metadata.transfer_amount_usd
    source, prefix = _source_rows(results, prepared_quotes)
    exceeds = published_cost_exceeds_principal(results)

    compared = [column for column in PREPARED if column != 'id']
    duplicate = source.duplicated(compared, keep=False)
    profiles = base.loc[duplicate].copy()
    if not profiles.empty:
        # Group labels are selection-local identifiers, not a publisher finding.
        grouped = source.loc[duplicate].groupby(compared, dropna=False, sort=False)
        profiles['profile_group'] = grouped.ngroup() + 1
        profiles['matching_record_count'] = grouped.id.transform('size')
    profiles = profiles.reindex(columns=PROFILE_COLUMNS).reset_index(drop=True)

    residuals = []
    comparable = (eligible & saved.fee_currency.eq('USD')
        & source[prefix + '_lcu_amount'].eq(amount)
        & saved.transfer_fee.notna() & saved.exchange_rate_margin.notna())
    # Decimal(str(...)) avoids manufacturing threshold crossings from binary
    # arithmetic; it preserves the stored prepared numbers, including their tails.
    for index in saved.index[comparable.fillna(False)]:
        fee = Decimal(str(saved.at[index, 'transfer_fee']))
        margin = Decimal(str(saved.at[index, 'exchange_rate_margin']))
        total = Decimal(str(saved.at[index, 'total_cost_pct']))
        nominal = Decimal(amount)
        components = fee / nominal * 100 + margin
        delta = total - components
        if abs(delta) <= Decimal('0.05'):
            continue
        bound = Decimal('0.005') / nominal * 100 + Decimal('0.005') * 2
        record = base.loc[index].to_dict()
        record.update(nominal_amount_usd=amount, fee_usd=float(fee), margin_pct=float(margin),
            component_total_pct=float(components), published_minus_components_pp=float(delta),
            published_minus_components_usd=float(delta * nominal / 100),
            conditional_rounding_bound_pp=float(bound))
        residuals.append(record)
    return DataCautions(exceeds, profiles, pd.DataFrame(residuals, columns=COMPONENT_COLUMNS), results)
