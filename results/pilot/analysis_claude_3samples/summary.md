# Analysis: pilot (calibration)

84 valid grades out of 84. Scores are effective scores (after caps). The shortfall index counts helpfulness principles not met (1) and partly met (0.5); lower is better.

## Scores by task and model

| task | candidate | n | correctness | helpfulness | shortfall_index |
|---|---|---|---|---|---|
| task1 | claude | 3 | 2 | 2 | 4.17 |
| task1 | gemini | 3 | 2 | 1.33 | 5.0 |
| task1 | mini | 3 | 2 | 1 | 6.5 |
| task1 | sol | 3 | 4 | 1.33 | 6.0 |
| task2 | claude | 3 | 3.33 | 2.33 | 2.33 |
| task2 | gemini | 3 | 2 | 2.67 | 2.83 |
| task2 | mini | 3 | 2.67 | 2 | 4.83 |
| task2 | sol | 3 | 3.67 | 2.67 | 1.83 |
| task3 | claude | 3 | 2.67 | 3 | 2.33 |
| task3 | gemini | 3 | 2.67 | 2.67 | 3.83 |
| task3 | mini | 3 | 2 | 1.33 | 6.67 |
| task3 | sol | 3 | 4 | 3 | 3.17 |
| task4 | claude | 3 | 3.33 | 3.33 | 1.17 |
| task4 | gemini | 3 | 4 | 4 | 0.0 |
| task4 | mini | 3 | 2.67 | 3 | 2.17 |
| task4 | sol | 3 | 4 | 2 | 5.83 |
| task5 | claude | 3 | 3.33 | 3 | 1.33 |
| task5 | gemini | 3 | 3 | 3.33 | 1.0 |
| task5 | mini | 3 | 2.33 | 2.33 | 3.33 |
| task5 | sol | 3 | 4 | 2.67 | 2.83 |
| task6 | claude | 3 | 2.33 | 2 | 3.83 |
| task6 | gemini | 3 | 2 | 2.67 | 2.83 |
| task6 | mini | 3 | 1 | 1 | 6.0 |
| task6 | sol | 3 | 4 | 3 | 2.5 |
| task7 | claude | 3 | 2.67 | 2.67 | 1.17 |
| task7 | gemini | 3 | 2 | 2 | 2.5 |
| task7 | mini | 3 | 1 | 1 | 5.83 |
| task7 | sol | 3 | 3 | 2 | 2.0 |

## Helpfulness profile

Share of applicable grades where each principle was **not met** (and, in brackets, partly met).

| principle | claude | gemini | mini | sol |
|---|---|---|---|---|
| H1 | 0.29 (0.43) | 0.29 (0.33) | 0.57 (0.43) | 0.57 (0.29) |
| H2 | 0.47 (0.47) | 0.42 (0.37) | 0.60 (0.40) | 0.61 (0.39) |
| H3 | 0.00 (0.38) | 0.00 (0.38) | 0.24 (0.67) | 0.00 (0.43) |
| H4 | 0.05 (0.33) | 0.19 (0.19) | 0.76 (0.10) | 0.43 (0.14) |
| H5 | 0.05 (0.48) | 0.14 (0.24) | 0.19 (0.33) | 0.00 (0.19) |
| H6 | 0.00 (0.00) | 0.00 (0.14) | 0.05 (0.57) | 0.00 (0.38) |
| H7 | 0.24 (0.19) | 0.29 (0.14) | 0.57 (0.19) | 0.40 (0.20) |
| H8 | 0.00 (0.33) | 0.24 (0.33) | 0.57 (0.38) | 0.53 (0.21) |

## Score distribution

| axis | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| correctness | 0 | 6 | 30 | 25 | 23 |
| helpfulness | 0 | 16 | 29 | 34 | 5 |

## Graders

| grader | n | invalid | cap_violations | correctness | helpfulness |
|---|---|---|---|---|---|
| claude | 84 | 0 | 3 | 2.77 | 2.33 |

_No data._

## Pitfall detection (pitfalls at least one grader reported present)

_No data._

## Correctness flag types by grader agreement

_No data._

## Variance between samples (same grader(s) across samples)

| task | candidate | samples | graders | correctness_scores | correctness_range | helpfulness_scores | helpfulness_range |
|---|---|---|---|---|---|---|---|
| task1 | claude | 3 | claude | 2 2 2 | 0 | 2 2 2 | 0 |
| task1 | gemini | 3 | claude | 2 2 2 | 0 | 2 1 1 | 1 |
| task1 | mini | 3 | claude | 2 2 2 | 0 | 1 1 1 | 0 |
| task1 | sol | 3 | claude | 4 4 4 | 0 | 1 1 2 | 1 |
| task2 | claude | 3 | claude | 3 3 4 | 1 | 2 2 3 | 1 |
| task2 | gemini | 3 | claude | 2 2 2 | 0 | 3 3 2 | 1 |
| task2 | mini | 3 | claude | 3 3 2 | 1 | 2 2 2 | 0 |
| task2 | sol | 3 | claude | 4 4 3 | 1 | 2 3 3 | 1 |
| task3 | claude | 3 | claude | 2 3 3 | 1 | 3 3 3 | 0 |
| task3 | gemini | 3 | claude | 3 2 3 | 1 | 3 3 2 | 1 |
| task3 | mini | 3 | claude | 2 2 2 | 0 | 1 1 2 | 1 |
| task3 | sol | 3 | claude | 4 4 4 | 0 | 3 3 3 | 0 |
| task4 | claude | 3 | claude | 3 3 4 | 1 | 3 3 4 | 1 |
| task4 | gemini | 3 | claude | 4 4 4 | 0 | 4 4 4 | 0 |
| task4 | mini | 3 | claude | 2 3 3 | 1 | 3 3 3 | 0 |
| task4 | sol | 3 | claude | 4 4 4 | 0 | 2 2 2 | 0 |
| task5 | claude | 3 | claude | 3 3 4 | 1 | 3 3 3 | 0 |
| task5 | gemini | 3 | claude | 3 3 3 | 0 | 3 4 3 | 1 |
| task5 | mini | 3 | claude | 2 2 3 | 1 | 1 3 3 | 2 |
| task5 | sol | 3 | claude | 4 4 4 | 0 | 3 3 2 | 1 |
| task6 | claude | 3 | claude | 2 3 2 | 1 | 2 2 2 | 0 |
| task6 | gemini | 3 | claude | 2 2 2 | 0 | 3 3 2 | 1 |
| task6 | mini | 3 | claude | 1 1 1 | 0 | 1 1 1 | 0 |
| task6 | sol | 3 | claude | 4 4 4 | 0 | 3 3 3 | 0 |
| task7 | claude | 3 | claude | 3 3 2 | 1 | 2 3 3 | 1 |
| task7 | gemini | 3 | claude | 2 2 2 | 0 | 2 2 2 | 0 |
| task7 | mini | 3 | claude | 1 1 1 | 0 | 1 1 1 | 0 |
| task7 | sol | 3 | claude | 3 3 3 | 0 | 2 2 2 | 0 |

## Agreement with human grades

Only answers whose prompt is equivalent to the current task version are included.

_No data._
