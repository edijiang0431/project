"""Saved-result score publication leaves calculation precision and ordering intact."""
from dataclasses import replace
from html import unescape

import numpy as np
import pandas as pd
import pytest

from src.contracts import RELEVANCE, SCHEMAS, ScoringWeights
from src.dashboard_display import comparison_display
from src.dashboard_presentation import (
    COMMUNITY_MODE, COST_MODE, comparison_table, published_calculated_fields,
    published_score_contributions, score_contributions, score_publication_message,
    score_publication_suppressed,
)
from src.rendering import body_sections
from tests.test_dashboard_improvements import analyze


def assert_publication(result, suppressed):
    assert score_publication_suppressed(result) is suppressed
    assert bool(score_publication_message(result)) is suppressed
    for view in (comparison_display(result), comparison_table(result)):
        assert ('Score' not in view) is suppressed
        assert ('Scoring status' not in view) is suppressed
    fields = published_calculated_fields(result)
    assert ('campaign_priority_score' not in fields) is suppressed
    assert ('unscored_reasons' not in fields) is suppressed
    assert published_score_contributions(result).empty is suppressed


def test_zero_disclosure_withholds_only_public_score_fields(quotes, prep):
    result = analyze(quotes, prep)
    before = {name: getattr(result, name).copy(deep=True) for name in SCHEMAS}
    metadata = result.metadata
    assert_publication(result, True)
    expected = before['corridor_summary'].drop(columns=['campaign_priority_score', 'unscored_reasons'])
    pd.testing.assert_frame_equal(published_calculated_fields(result), expected)
    assert score_contributions(result).Contribution.sum() == pytest.approx(2 / 3)
    assert result.corridor_summary.campaign_priority_score.tolist() == pytest.approx([2 / 3, 0])
    for name, frame in before.items():
        pd.testing.assert_frame_equal(getattr(result, name), frame)
    assert result.metadata == metadata
    # The publication helper returns an independent frame.
    fields = published_calculated_fields(result)
    fields.iloc[0, fields.columns.get_loc('cost_normalized')] = 99
    pd.testing.assert_frame_equal(result.corridor_summary, before['corridor_summary'])


@pytest.mark.parametrize('weights,suppressed', [
    (ScoringWeights(0, 1, 0), False),
    (ScoringWeights(1, 0, 0), True),
])
def test_zero_weights_keep_configured_semantics(quotes, prep, weights, suppressed):
    result = analyze(quotes, prep, weights=weights)
    assert_publication(result, suppressed)
    assert result.metadata.weights == weights
    assert result.metadata.scoring_mode == COST_MODE


def test_zero_disclosure_weight_suppresses_even_when_raw_disclosure_varies(quotes, prep):
    quotes.loc[0, 'transparent'] = 'no'
    result = analyze(quotes, prep, weights=ScoringWeights(1, 0, 0))
    assert result.corridor_summary.transparency_normalized.nunique() == 2
    assert_publication(result, True)


def test_varied_disclosure_publishes_even_with_identical_cost_order(quotes, prep):
    quotes.loc[0, 'transparent'] = 'no'
    result = analyze(quotes, prep)
    assert result.corridor_summary.destination_code.tolist() == ['MEX', 'IND']
    assert result.corridor_summary.cost_normalized.tolist() == [1, 0]
    assert_publication(result, False)


def test_constant_nonzero_disclosure_does_not_trigger_rule(quotes, prep):
    quotes.loc[[0, 3], 'transparent'] = 'no'
    result = analyze(quotes, prep)
    assert result.corridor_summary.transparency_normalized.tolist() == pytest.approx([1 / 3, 1 / 3])
    assert_publication(result, False)


def test_missing_positive_cost_preserves_unavailable_score_status(quotes, prep):
    quotes.loc[quotes.destination_code.eq('IND'), 'cc1_total_cost_pct'] = np.nan
    result = analyze(quotes, prep)
    assert result.corridor_summary.campaign_priority_score.isna().all()
    assert_publication(result, False)
    assert 'Unavailable' in comparison_table(result).Score.tolist()
    assert any(comparison_table(result)['Scoring status'].ne('Available'))


def test_single_displayed_corridor_uses_saved_shared_reference(quotes, prep):
    result = analyze(quotes, prep, destinations=['MEX'])
    assert len(result.corridor_summary) == 1
    assert result.metadata.cost_reference.valid_corridors == 2
    assert_publication(result, True)


def test_singleton_reference_keeps_unavailable_scoring(quotes, prep):
    result = analyze(quotes.loc[quotes.destination_code.eq('MEX')].copy(), prep)
    assert result.metadata.cost_reference.valid_corridors == 1
    assert_publication(result, False)


def test_other_mode_never_implicitly_changes_publication(quotes, prep):
    relevance = pd.DataFrame([
        ['MEX', 4, 'research rating', 'fixture source', '2024-01-01'],
        ['IND', 3, 'research rating', 'fixture source', '2024-01-01'],
    ], columns=RELEVANCE)
    for frame in (None, relevance):
        result = analyze(quotes, prep, mode=COMMUNITY_MODE, relevance=frame)
        assert_publication(result, False)
        assert result.metadata.scoring_mode == COMMUNITY_MODE


@pytest.mark.parametrize('field', ['cost_normalized', 'transparency_normalized', 'campaign_priority_score'])
def test_missing_positive_component_does_not_opportunistically_suppress(quotes, prep, field):
    result = analyze(quotes, prep)
    result.corridor_summary.loc[result.corridor_summary.index[0], field] = np.nan
    assert_publication(result, False)


def test_zero_weight_missing_component_stays_inapplicable(quotes, prep):
    result = analyze(quotes, prep, weights=ScoringWeights(1, 0, 0))
    result.corridor_summary['transparency_normalized'] = np.nan
    assert_publication(result, True)


@pytest.mark.parametrize('cost,disclosure', [(np.nan, 1 / 3), (np.inf, 1 / 3), (2 / 3, np.nan)])
def test_nonfinite_weights_do_not_trigger_policy(quotes, prep, cost, disclosure):
    result = analyze(quotes, prep)
    result = replace(result, metadata=replace(result.metadata, weights=ScoringWeights(cost, disclosure, 0)))
    assert not score_publication_suppressed(result)


def test_empty_result_does_not_trigger_policy(quotes, prep):
    result = analyze(quotes, prep)
    result = replace(result, corridor_summary=result.corridor_summary.iloc[:0].copy())
    assert not score_publication_suppressed(result)
    assert score_publication_message(result) == ''
    pd.testing.assert_frame_equal(published_calculated_fields(result), result.corridor_summary)


@pytest.mark.parametrize('suppressed', [True, False])
def test_html_applies_policy_to_summary_exact_fields_and_contributions(quotes, prep, suppressed):
    if not suppressed:
        quotes.loc[0, 'transparent'] = 'no'
    result = analyze(quotes, prep)
    before = {name: getattr(result, name).copy(deep=True) for name in SCHEMAS}
    html = unescape(''.join(body_sections(result)))
    assert ('Combined score withheld' in html) is suppressed
    assert ('<th>Score</th>' not in html) is suppressed
    assert ('<th>Scoring status</th>' not in html) is suppressed
    assert ('<th>campaign_priority_score</th>' not in html) is suppressed
    assert ('<th>unscored_reasons</th>' not in html) is suppressed
    assert ('<th>Contribution</th>' not in html) is suppressed
    assert '<th>cost_normalized</th>' in html
    assert '<th>transparency_weight</th>' in html
    assert format(result.metadata.weights.cost, '.17g') in html
    for name, frame in before.items():
        pd.testing.assert_frame_equal(getattr(result, name), frame)
