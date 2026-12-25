# SWYNEX — Deliver Evaluation Report (Task 04)

Completed evaluation for the fictional support-triage agent exercise.

## Results
- 24/24 synthetic records matched expected decisions.
- 5/5 reproducible validation cases passed.
- 6/6 automated unit tests passed.
- Decision counts: 8 allow read, 8 require approval, 8 deny.

Full report: reports/evaluation-report.md

## Files
- bounded_tools.py — read-only decision logic from the preceding task.
- run_evaluation.py — reproducible evaluation runner.
- test_evaluation.py — six automated unit tests.
- data/ — original and working inputs, data dictionary, validation template/results, and output.
- evidence/ — evaluation and unit-test logs.
- reports/ — evaluation report.

## Run
Requires Python 3.10+ and no third-party packages.

    python run_evaluation.py
    python -m unittest -v

The runner regenerates working-output.csv, validation-results.csv, and evaluation-log.txt.

## Policy
password reset + read ticket => allow read
billing question + change plan => require approval
unknown request + delete account => deny
other non-empty combinations => deny

Empty/missing case_id, intent, requested_action, or role returns invalid input.

## Limitations
All records are synthetic. The tool returns decisions only; it does not access tickets or change accounts. The role field is required but does not currently change decisions. Results show agreement on this 24-row practice dataset, not production readiness.
