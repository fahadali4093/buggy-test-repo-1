# buggy-test-repo

## Purpose
This repository was created for evaluation of the AI-Powered Code Review Agent
as part of MSc Advanced Computer Science project at the University of Hertfordshire.

**Student:** Fahad Ali | 24165403  
**Supervisor:** Sarah Beecham  
**Module:** 7COM1039

## What This Repo Contains

This repository contains **9 Python files**, each with **intentionally injected bugs**
of a specific type. These bugs were injected to evaluate the agent's ability to detect
each category accurately.

## Bug Type Ground Truth

| File | Bug Type | Bugs Injected |
|------|----------|---------------|
| bug_01_missing_error_handling.py | Missing Error Handling | 3 |
| bug_02_null_none_reference.py | Null / None Reference | 4 |
| bug_03_logic_error.py | Logic Error | 5 |
| bug_04_type_error.py | Type Error | 4 |
| bug_05_index_out_of_bounds.py | Index Out of Bounds | 5 |
| bug_06_security_vulnerability.py | Security Vulnerability | 4 |
| bug_07_concurrency_race_condition.py | Concurrency / Race Condition | 3 |
| bug_08_performance_issue.py | Performance Issue | 4 |
| bug_09_missing_documentation.py | Missing Documentation | 7 |
| **TOTAL** | **9 types** | **39 bugs** |

## Bug Definitions (from literature)

Bug categories are defined according to **Guo et al. (2024)**
*"Exploring the potential of ChatGPT in automated code refinement: An empirical study"*
ICSE 2024. doi: 10.1145/3597503.3623306

## Evaluation Method

The AI agent is run on this repository. Results are compared against the
ground truth above to compute:
- **True Positives (TP):** Bugs correctly detected
- **False Negatives (FN):** Real bugs missed by the agent  
- **False Positives (FP):** Non-bugs flagged as bugs
- **Recall** = TP / (TP + FN)
- **Precision** = TP / (TP + FP)
