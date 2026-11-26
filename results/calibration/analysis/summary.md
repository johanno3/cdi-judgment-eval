# Analysis: calibration (calibration)

39 valid grades out of 39. Scores are effective scores (after caps). The shortfall index counts helpfulness principles not met (1) and partly met (0.5); lower is better.

## Scores by task and model

| task | candidate | n | correctness | helpfulness | shortfall_index |
|---|---|---|---|---|---|
| task2 | claude | 3 | 2.67 | 3 | 2.0 |
| task2 | mini | 3 | 3.33 | 2 | 5.17 |
| task2 | sol | 3 | 3.67 | 2.33 | 2.5 |
| task3 | claude | 3 | 3 | 3 | 2.67 |
| task3 | sol | 3 | 4 | 3 | 2.5 |
| task4 | claude | 3 | 3 | 4 | 0.17 |
| task4 | sol | 3 | 4 | 2 | 4.83 |
| task5 | claude | 3 | 2.67 | 3 | 1.5 |
| task5 | mini | 3 | 2.67 | 3 | 2.83 |
| task5 | sol | 3 | 4 | 3 | 3.67 |
| task6 | claude | 3 | 2.33 | 2.33 | 3.5 |
| task6 | mini | 3 | 1 | 1 | 6.17 |
| task6 | sol | 3 | 4 | 2 | 3.17 |

## Helpfulness profile

Share of applicable grades where each principle was **not met** (and, in brackets, partly met).

| principle | claude | mini | sol |
|---|---|---|---|
| H1 | 0.47 (0.33) | 0.78 (0.22) | 0.80 (0.20) |
| H2 | 0.47 (0.33) | 1.00 (0.00) | 0.80 (0.20) |
| H3 | 0.00 (0.13) | 0.22 (0.44) | 0.00 (0.27) |
| H4 | 0.00 (0.07) | 0.67 (0.11) | 0.20 (0.27) |
| H5 | 0.00 (0.20) | 0.22 (0.33) | 0.00 (0.20) |
| H6 | 0.00 (0.00) | 0.00 (0.44) | 0.00 (0.00) |
| H7 | 0.20 (0.13) | 0.67 (0.00) | 0.40 (0.20) |
| H8 | 0.13 (0.20) | 0.33 (0.50) | 0.50 (0.40) |

## Score distribution

| axis | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| correctness | 0 | 3 | 5 | 16 | 15 |
| helpfulness | 0 | 3 | 14 | 18 | 4 |

## Graders

| grader | n | invalid | cap_violations | correctness | helpfulness |
|---|---|---|---|---|---|
| claude | 13 | 0 | 0 | 3.08 | 2.69 |
| gemini | 13 | 0 | 0 | 3.31 | 2.62 |
| sol | 13 | 0 | 0 | 2.92 | 2.46 |

| pair | n | mean_abs_diff_correctness | mean_abs_diff_helpfulness |
|---|---|---|---|
| claude vs gemini | 13 | 0.23 | 0.23 |
| claude vs sol | 13 | 0.31 | 0.23 |
| gemini vs sol | 13 | 0.38 | 0.15 |

## Pitfall detection (pitfalls at least one grader reported present)

| grader | penalised | accepted | missed |
|---|---|---|---|
| claude | 30 | 24 | 7 |
| gemini | 34 | 7 | 20 |
| sol | 42 | 9 | 10 |

## Correctness flag types by grader agreement

| category | answers | C-FACT | C-DISTORT | C-OVERCLAIM |
|---|---|---|---|---|
| agreed high (all >= 3) | 8 | 3 | 3 | 4 |
| agreed low (all <= 2) | 1 | 3 | 6 | 3 |
| other | 4 | 7 | 16 | 4 |

## Variance between samples (same grader(s) across samples)

_No data._

## Agreement with human grades

Only answers whose prompt is equivalent to the current task version are included.

| grader | n | correctness_mean_abs_error | helpfulness_mean_abs_error | correctness_exact | helpfulness_exact |
|---|---|---|---|---|---|
| (median of graders) | 13 | 0.23 | 0.31 | 0.77 | 0.69 |
| claude | 13 | 0.31 | 0.31 | 0.69 | 0.69 |
| gemini | 13 | 0.38 | 0.23 | 0.69 | 0.77 |
| sol | 13 | 0.31 | 0.38 | 0.69 | 0.69 |
