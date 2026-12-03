"""Focused current saved-result/HTML cases; prepared-data consistency, not R5."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'prof-build-M2'))
import pandas as pd
from src.contracts import RELEVANCE, SCHEMAS
from src.dashboard_presentation import COST_MODE, default_weights, pricing_caveats, recent_provider_rows
from src.dashboard_workflow import DashboardSession
from src.load_data import load_data, load_preparation_metadata
from verify_repair_outputs import Tables


def main():
    path = ROOT / 'prof-build-M2/data/rpw_usa_clean.csv.gz'
    prep = load_preparation_metadata(str(path)+'.validation.json', path)
    source = load_data(path, prep)
    scratch = ROOT.parent / 'r7-repair-case-exports'
    output = dict(prepared_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), cases=[])
    for code, period, amount, expected in [
            ('NPL', '2023_2Q', 200, (1, 0, 0)), ('NPL', '2023_2Q', 500, (0, 0, 0)),
            ('CUB', '2025_3Q', 200, (0, 0, 0)), ('BRA', '2025_3Q', 200, (0, 0, 0)),
            ('MEX', '2025_3Q', 200, (0, 0, 0)), ('IND', '2016_3Q', 200, (0, 2, 0)),
            ('DOM', '2016_4Q', 200, (0, 0, 1))]:
        session = DashboardSession(source, prep)
        args = ([period], [code], amount, default_weights(COST_MODE), pd.DataFrame(columns=RELEVANCE))
        result = session.analyze(*args, scoring_mode=COST_MODE)
        frozen = {name: getattr(result, name).copy(deep=True) for name in SCHEMAS}
        report = session.data_cautions()
        counts = tuple(len(getattr(report, name)) for name in ('exceeds_principal', 'identical_profiles', 'component_residuals'))
        assert counts == expected, (code, period, amount, counts)
        html = session.export(*args, scoring_mode=COST_MODE, output_dir=scratch).read_text(encoding='utf-8')
        tables = Tables()
        tables.feed(html)
        headers, rows = tables.provider
        assert len(rows) == result.metadata.matching_row_count
        assert [r[headers.index('service_id')] for r in rows] == result.provider_details.service_id.tolist()
        assert 'not assessed for this standalone snapshot' not in html
        if code == 'NPL' and amount == 200:
            assert len(rows) == 31 and '100.33' in html and '200.66' in html
        if code == 'NPL' and amount == 500:
            assert 'Historical quoted cost exceeds' not in html
        if code == 'CUB':
            assert len(rows) == 4 and 'Cuba: 4 eligible cost quotes' in html and 'Cuba: 2025 Q3 (4)' in html
        if code == 'MEX':
            assert len(recent_provider_rows(result, 'MoneyGram 2025 Q3')) == 3
            assert len(rows) == 46 and '2 of 46 selected historical quotes' in html and '-2.44%' in html
        for name in SCHEMAS:
            pd.testing.assert_frame_equal(frozen[name], getattr(result, name))
        output['cases'].append(dict(country=code, quarter=period, basket=amount,
            rows=len(rows), exceeds_count=counts[0], identical_profile_rows=counts[1], residual_count=counts[2],
            negative_warnings=pricing_caveats(result), caution_tables=tables.cautions,
            provider_membership_order_exact=True, all_six_frames_unchanged=True,
            html_sha256=hashlib.sha256(html.encode()).hexdigest()))
    (Path(__file__).resolve().parent / 'repairs-saved-cases.json').write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')
    print('7 saved/HTML cases passed; all six frames and complete provider membership/order unchanged.')


if __name__ == '__main__':
    main()
