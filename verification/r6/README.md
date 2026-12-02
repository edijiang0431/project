# R6 deliberate-error evidence

The complete 13-group mapping, result definitions and limitations are in
[hardening-notes.md](../../hardening-notes.md), under the R6 main-results matrix.
The original quarterly-only mean experiment remains recorded at commit 2e40f10;
it was not repeated here.

## Reproduce

Use the existing documented locked environment. From `prof-build-M2`:

```text
uv run pytest -q tests/test_r6_main_results.py
uv run python ../verification/r6/run_mutations.py --run-id another-run
```

Use a fresh alphanumeric/hyphenated run ID. The runner archives the committed
repository into a fresh temporary directory, overlays the current new regression
and case-evidence files, runs correct-code tests first, changes one isolated source
statement, runs the selected test, restores exact original bytes, and reruns that
test. It then checks source hashes and removes its own temporary directory.
It never mutates working production files. No special mutation-test dependency is
needed. `--only M29 M30` selects ID prefixes for a new focused run.
Mutation replay requires a Git checkout for the archive operation; the new pytest
tests and case calculators themselves do not require Git history. This task does
not certify the separate R10 standalone verification commands.

Every `*-mutant.txt` and `*-restored.txt` contains the actual argument-list command,
pytest stdout/stderr and exit code. `summary.json` records the source replacements,
tests, input/source hashes, result classification and restoration/cleanup status.
Raw pytest logs preserve blank `E` lines with trailing spaces; they are unaltered
evidence, not source-formatting failures.

## Captured runs

- [matrix-01](matrix-01/summary.json): M01–M28; correct baseline 26 passed.
- [matrix-02](matrix-02/summary.json): M29–M34; correct baseline 5 passed.
- [matrix-03](matrix-03/summary.json): M35; correct baseline 1 passed.
- [matrix-04](matrix-04/summary.json): M36–M37; correct baseline 2 passed.
- [matrix-05](matrix-05/summary.json): M38; correct baseline 1 passed.
- [Final correct-code suite](final-correct-suite.txt).
- [Case-calculator output](case-analysis-output.txt).

The first run's original short-trace classifier expected the literal
`AssertionError`; pytest often emits only `E assert ...`. The original
[summary-initial.json](matrix-01/summary-initial.json) and every raw log remain
preserved. `--review-existing` reclassified those saved traces without rerunning
experiments or changing their values/assertions. M05 is a production validation
guard rejection, not an assertion-based wrong-value demonstration; M35 separately
demonstrates a numerical filtering failure. The M13 group annotation was corrected
to I2 (service components), with the original metadata retained in the initial file.

## Case-analysis boundaries

- Elena tests call the existing script's `main`, supplying the identical pinned
  prepared bytes at its Git I/O boundary. The calculations and report generation
  execute unchanged. This does not repair its standalone R10 invocation.
- Lea's paired test compiles six verbatim AST nodes (two helper functions and four
  paired-analysis assignments) from `verification/check_mvp_numbers.py`. It does
  not rewrite the formula, execute unrelated sweeps, overwrite old evidence, or
  claim to test that entire command. A structural guard requires review if the
  source changes.
- `check_provider_composition.py` and `check_schedule_benchmarks.py` newly make the
  previously prose-only case counts/dollar illustrations executable. They are
  evidence calculators over the prepared CSV, not app features, original-case
  historical scripts or R5 original-publisher verification. They print their
  results independently of tests and do not change data or production behavior.

These are bounded deliberate-fault demonstrations, not an exhaustive mutation
score or proof against all possible bugs. R5 provenance, final-live checks, new
video results and inclusion of this evidence in validation.pdf remain separate.
