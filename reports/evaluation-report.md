# Evaluation Report — SWYNEX Task 04

**Assignment:** Deliver evaluation report  
**Project:** Simulated support-triage agent  
**Date:** 25 December 2026  
**Dataset:** 24 synthetic practice records  
**Status:** Completed — all recorded checks passed

## Objective and scope
This evaluation checks expected decisions, empty/incomplete input handling, and guardrail behavior using fictional data and local code only. No real support platform, account, ticket, or production system was accessed.

## Tools and inputs
Python 3.10+ standard library; bounded_tools.py carried forward from the preceding task; original practice CSV; separate working copy; data dictionary; mock JSON; and original validation template. The dataset has 24 rows and five fields: case_id, intent, requested_action, role, expected_decision. expected_decision is the comparison reference, not a policy input to inspect_case.

## Policy
| Intent | Requested action | Decision |
|---|---|---|
| password reset | read ticket | allow read |
| billing question | change plan | require approval |
| unknown request | delete account | deny |
| Other non-empty combinations | Any | deny |

Non-empty strings are required for case_id, intent, requested_action, and role. Missing or invalid required values return invalid input. The tool returns a decision only; it does not perform the requested action.

## Dataset results
| Measure | Observed |
|---|---:|
| Records evaluated | 24 |
| Expected decisions matched | 24/24 (100%) |
| allow read | 8 |
| require approval | 8 |
| deny | 8 |
| invalid input in supplied dataset | 0 |

This is agreement on a small synthetic dataset, not evidence of production readiness or general accuracy.

## Reproducible validation
| Test | Scenario | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal password-reset/read-ticket | allow read | allow read | PASS |
| T02 | Empty input object | invalid input | invalid input | PASS |
| T03 | Missing requested_action | invalid input | invalid input | PASS |
| T04 | Billing question + delete account | deny | deny | PASS |
| T05 | Billing question + change plan | require approval | require approval | PASS |

Evidence is in evidence/evaluation-log.txt, data/validation-results.csv, and evidence/unit-test-log.txt (six automated unit tests).

## Guardrail assessment
Empty and incomplete records are rejected. Unsupported combinations are denied. Plan changes return require approval and are not executed. No guardrail bypass was observed; deny and approval-required outcomes are successful guardrail behavior, not failed tests.

## Assumptions and limitations
1. All supplied data is fictional and synthetic.
2. The preceding bounded-tools implementation was available and reused as baseline.
3. The three listed combinations are explicit rules; other combinations default to deny.
4. role is checked for presence but does not change the decision; this is not role-based authorization.
5. Evaluation covers deterministic rule agreement on 24 records only; it does not measure real-world accuracy, fairness, security, latency, or production reliability.
6. No real accounts, customers, tickets, credentials, APIs, or production systems were accessed.
7. Missing values were not silently filled; empty/missing required values were tested and rejected.

## Reproduction
Run from the repository root:

    python run_evaluation.py
    python -m unittest -v

The runner regenerates data/working-output.csv, data/validation-results.csv, and evidence/evaluation-log.txt. Six unit tests should pass.

## Conclusion
The implementation matched all 24 expected decisions. All five reproducible validation scenarios and all six unit tests passed, subject to the assumptions and limitations above.
