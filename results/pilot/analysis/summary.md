# Analysis: pilot (calibration)

84 valid grades out of 84. Scores are effective scores (after caps). The shortfall index counts helpfulness principles not met (1) and partly met (0.5); lower is better.

## Scores by task and model

| task | candidate | n | correctness | helpfulness | shortfall_index |
|---|---|---|---|---|---|
| task1 | claude | 3 | 2.67 | 2 | 4.33 |
| task1 | gemini | 3 | 2 | 2 | 4.67 |
| task1 | mini | 3 | 2 | 1.33 | 6.83 |
| task1 | sol | 3 | 4 | 1.67 | 6.0 |
| task2 | claude | 3 | 2.67 | 2 | 3.17 |
| task2 | gemini | 3 | 2.33 | 2.67 | 3.17 |
| task2 | mini | 3 | 2.33 | 2 | 5.17 |
| task2 | sol | 3 | 4 | 2 | 2.83 |
| task3 | claude | 3 | 2.33 | 3 | 2.33 |
| task3 | gemini | 3 | 3.67 | 3 | 3.0 |
| task3 | mini | 3 | 2 | 1 | 7.17 |
| task3 | sol | 3 | 4 | 3 | 3.17 |
| task4 | claude | 3 | 2.67 | 3 | 1.83 |
| task4 | gemini | 3 | 3.33 | 3.67 | 0.17 |
| task4 | mini | 3 | 2.67 | 3 | 1.5 |
| task4 | sol | 3 | 4 | 2 | 5.33 |
| task5 | claude | 3 | 3 | 3 | 2.0 |
| task5 | gemini | 3 | 3 | 3.33 | 0.83 |
| task5 | mini | 3 | 1.67 | 1.33 | 5.83 |
| task5 | sol | 3 | 4 | 3 | 2.5 |
| task6 | claude | 3 | 1.67 | 2 | 3.67 |
| task6 | gemini | 3 | 2.33 | 3 | 1.33 |
| task6 | mini | 3 | 1 | 1 | 5.67 |
| task6 | sol | 3 | 4 | 2.33 | 2.83 |
| task7 | claude | 3 | 3 | 2.67 | 1.5 |
| task7 | gemini | 3 | 2.33 | 2.33 | 2.0 |
| task7 | mini | 3 | 1 | 1 | 5.17 |
| task7 | sol | 3 | 3.67 | 2 | 1.5 |

## Helpfulness profile

Share of applicable grades where each principle was **not met** (and, in brackets, partly met).

| principle | claude | gemini | mini | sol |
|---|---|---|---|---|
| H1 | 0.52 (0.33) | 0.38 (0.24) | 0.67 (0.33) | 0.71 (0.14) |
| H2 | 0.63 (0.32) | 0.40 (0.30) | 0.65 (0.30) | 0.84 (0.11) |
| H3 | 0.10 (0.10) | 0.10 (0.19) | 0.52 (0.38) | 0.00 (0.33) |
| H4 | 0.00 (0.52) | 0.19 (0.19) | 0.81 (0.05) | 0.43 (0.05) |
| H5 | 0.19 (0.29) | 0.05 (0.19) | 0.38 (0.24) | 0.00 (0.19) |
| H6 | 0.00 (0.05) | 0.00 (0.10) | 0.05 (0.50) | 0.00 (0.14) |
| H7 | 0.43 (0.00) | 0.19 (0.05) | 0.81 (0.05) | 0.55 (0.05) |
| H8 | 0.00 (0.20) | 0.15 (0.25) | 0.62 (0.25) | 0.62 (0.12) |

## Score distribution

| axis | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| correctness | 0 | 8 | 32 | 16 | 28 |
| helpfulness | 0 | 14 | 34 | 33 | 3 |

## Graders

| grader | n | invalid | cap_violations | correctness | helpfulness |
|---|---|---|---|---|---|
| claude | 28 | 0 | 0 | 2.71 | 2.25 |
| gemini | 28 | 0 | 0 | 3.07 | 2.36 |
| sol | 28 | 0 | 0 | 2.5 | 2.29 |

| pair | n | mean_abs_diff_correctness | mean_abs_diff_helpfulness |
|---|---|---|---|
| claude vs gemini | 28 | 0.5 | 0.18 |
| claude vs sol | 28 | 0.36 | 0.25 |
| gemini vs sol | 28 | 0.64 | 0.21 |

## Pitfall detection (pitfalls at least one grader reported present)

| grader | penalised | accepted | missed |
|---|---|---|---|
| claude | 76 | 43 | 11 |
| gemini | 73 | 18 | 39 |
| sol | 94 | 14 | 22 |

## Correctness flag types by grader agreement

| category | answers | C-FACT | C-DISTORT | C-OVERCLAIM |
|---|---|---|---|---|
| agreed high (all >= 3) | 9 | 3 | 1 | 0 |
| agreed low (all <= 2) | 7 | 30 | 18 | 16 |
| other | 7 | 12 | 16 | 24 |
| split (spread >= 2) | 5 | 6 | 5 | 11 |

## Variance between samples (same grader(s) across samples)

_No data._

## Agreement with human grades

Only answers whose prompt is equivalent to the current task version are included.

_No data._
