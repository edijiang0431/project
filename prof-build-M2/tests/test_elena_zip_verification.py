"""Elena's prepared-data command must work in a submission without Git."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import zipfile

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path('cases/elena/verification/verify_elena_trends.py')
DATA = Path('prof-build-M2/data/rpw_usa_clean.csv.gz')
RECORD = Path('cases/elena/verification/elena-verification-output.txt')
FINGERPRINT = 'fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910'


@pytest.fixture
def submission(tmp_path):
    """Archive the actual distributed script/input/record, then extract once."""
    archive = tmp_path / 'case-submission.zip'
    with zipfile.ZipFile(archive, 'w') as bundle:
        for relative in (SCRIPT, DATA, RECORD):
            bundle.write(ROOT / relative, relative.as_posix())
    extracted = tmp_path / 'extracted'
    with zipfile.ZipFile(archive) as bundle:
        assert not any('.git' in Path(name).parts for name in bundle.namelist())
        bundle.extractall(extracted)
    return extracted


def run_script(submission, cwd):
    # Absolute interpreter plus isolated mode: no Git executable, app modules,
    # Python path injection or working-repository lookup can rescue the command.
    environment = dict(os.environ, PATH='', PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
    return subprocess.run([sys.executable, '-I', '-B', str(submission / SCRIPT)],
                          cwd=cwd, env=environment, capture_output=True,
                          text=True, encoding='utf-8', timeout=30)


@pytest.mark.parametrize('working_directory', ['application', 'elsewhere'])
def test_elena_runs_without_git_and_preserves_case_output(submission, tmp_path, working_directory):
    assert not list(submission.rglob('.git'))
    assert hashlib.sha256((submission / DATA).read_bytes()).hexdigest() == FINGERPRINT
    cwd = submission / 'prof-build-M2' if working_directory == 'application' else tmp_path / 'unrelated'
    cwd.mkdir(exist_ok=True)
    result = run_script(submission, cwd)
    assert result.returncode == 0, result.stderr
    assert result.stderr == ''
    lines = result.stdout.splitlines()
    recorded = (submission / RECORD).read_text(encoding='utf-8').splitlines()
    assert lines[0] == recorded[0]
    assert lines[1] == 'Prepared input (relative to submission root): ' + DATA.as_posix()
    assert lines[2] == 'Historical case baseline (provenance only): ' + recorded[1].removeprefix('Commit: ')
    # Compare every data, profile, history, sensitivity and caution line exactly.
    assert lines[3:] == recorded[2:]


@pytest.mark.parametrize('problem', ['missing', 'mismatched'])
def test_elena_rejects_wrong_submission_input_before_calculation(submission, tmp_path, problem):
    path = submission / DATA
    if problem == 'missing':
        path.unlink()
    else:
        path.write_bytes(b'wrong input; must be rejected before gzip parsing')
    result = run_script(submission, tmp_path)
    assert result.returncode != 0
    assert result.stdout == ''  # Never print plausible results from unverified input.
    assert str(path) in result.stderr
    if problem == 'missing':
        assert 'Cannot read required prepared input' in result.stderr
        assert 'Extract the complete submission ZIP' in result.stderr
    else:
        assert 'Prepared input fingerprint mismatch' in result.stderr
        assert 'Expected SHA-256: ' + FINGERPRINT in result.stderr
        assert 'observed SHA-256: ' + hashlib.sha256(path.read_bytes()).hexdigest() in result.stderr
        assert 'Restore the matching prepared file' in result.stderr
