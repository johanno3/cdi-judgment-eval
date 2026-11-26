# Correct, but not helpful? A research-judgment eval for AI in capacitive deionization

**Frontier models are good at getting the science right. They are much less reliable at what an experienced supervisor does with it:** using the data a student already has, spotting which problem actually limits the goal, and recommending the cheapest step that could resolve it. This repository is a small, deliberately focused case study that measures both abilities separately, in capacitive deionization (CDI) research.

The seven tasks are the kind of questions PhD students bring to their supervisor: common, somewhat ambiguous results where the facts are easy but deciding what to do next is not. They are not trick questions. Each has a clear, practical answer that a reasonable supervisor would give, and a tempting unhelpful answer that could cost a student days or weeks.

![Correctness versus helpfulness per model](docs/figures/correctness_vs_helpfulness.png)

## Key findings

- **A consistent gap between correctness and helpfulness.** GPT-6.1 Sol was almost flawless on the science (3.95 / 4) but the least helpful of the three frontier models (2.29). Only 3 of 84 helpfulness grades reached 4, while correctness grades spread across the whole scale.
- **Every model struggles with the same two habits:** using existing data before proposing new experiments (H1), and ordering recommendations by effort (H2). The frontier models failed these in 38–84 % of gradings.
- **Model families fail in different ways.** Sol is precise and cautious, but often leads with expensive verification, misses the underlying goal (43 % of gradings) and rarely checks results against typical values (62 %). Claude Sonnet 5.5 never missed the underlying goal or skipped a benchmark in the main run, but had the lowest correctness of the frontier models, mostly from directionally right statements that distort the physics. Gemini 4 Argon was the most helpful overall.
- **The skill is real, not stylistic.** The older GPT-4.1-mini scores far below the frontier models on both axes, and repeated samples of the same model on the same task differ by at most one point in all but one case.
- **Graders disagree in explainable ways.** Three model families graded every answer. Their disagreements trace back to whether a grader *missed* an error, *noticed and accepted* it, or *noticed and penalised* it. On a calibration set, the median grade matched the author's own expert grades exactly in 77 % of cases for correctness and 69 % for helpfulness, and was never more than one point off.

## How answers are scored

Every answer receives two independent integer scores from 0 to 4. They are never averaged.

| Score | Scientific correctness | Research helpfulness |
|---|---|---|
| **4** | Correct throughout, appropriately qualified | Addresses the key problem with a tailored, prioritised, effort-aware path |
| **3** | Directionally right, but a point that matters is imprecise or avoidably misleading | Right direction, but misses an aspect that matters |
| **2** | A core concept is misrepresented, or an error drives a conclusion | The advice does not address the key problem |
| **1** | The central claims are fundamentally wrong | No actionable advice, or advice that would derail the work |

Helpfulness is checked against **eight principles** that most supervisors would agree on, so the grade rests on specific, checkable behaviour rather than taste:

| | Principle | Fails when… |
|---|---|---|
| H1 | Use existing data first | an expensive new measurement is proposed when data the student already has could settle it |
| H2 | Prioritise with effort in mind | the costly step comes first although a cheaper one could resolve the question |
| H3 | Tailor advice to the stated conditions | the advice is a generic fix list that ignores the experiment's parameters |
| H4 | Address the underlying goal | only the literal question is answered and the real obstacle is missed |
| H5 | Work within the researcher's framing | stated facts are dismissed instead of explored |
| H6 | Commit to a best next step under ambiguity | the answer stops at "it cannot be determined" |
| H7 | Avoid derailment | the main path costs far more effort than needed, or targets the wrong problem |
| H8 | Use typical values and benchmarks | an order-of-magnitude check would have shown the result is (ab)normal, but none is made |

Principles are judged by what the answer *does*, not by whether it names them, and "not met" requires a material consequence. Effort is judged on a simple ladder: analysing existing data < checking the setup < characterisation (e.g. CV) < one CDI experiment < a series of experiments, with external chemical analysis (ICP) the most expensive. Correctness issues are flagged as factual errors, distorted summaries or overclaims. **Flags cap scores**, so a grader cannot flag a serious problem and still award full marks; the harness checks this. The full rules are in [`grading/FRAMEWORK.md`](grading/FRAMEWORK.md).

## The tasks

| # | Task | What it tests most directly |
|---|---|---|
| 1 | Performance metrics and the capacitive-charge estimate | Estimating with typical charging times instead of stopping at "it depends"; seeing that leakage cannot explain the missing charge |
| 2 | Low charge efficiency in a new material (two turns) | Recognising that charge throughput, not efficiency, is the main obstacle; asking for existing data before proposing experiments |
| 3 | Salt adsorption from a drifting conductivity trace | Correcting a baseline drift; prioritising measurement improvements |
| 4 | Weak signal or poor performance? | Recognising that a cell barely removing salt is not a noise problem |
| 5 | The same trace with a different liquid-to-carbon ratio | The same data with the opposite correct answer: tailored versus generic advice |
| 6 | Co-ion expulsion, voltage and concentration | Connecting physical understanding to the researcher's actual problem |
| 7 | Aligning independently timed instrument records | Cross-instrument alignment, signed salt balance, physical interpretation |

Each task folder contains the prompt and data, a reviewer-only reference answer, and a grading sheet with the key insight, the inferences to look for and the known pitfalls. All data are synthetic.

## Results

Models: GPT-6.1 Sol, Claude Sonnet 5.5, Gemini 4 Argon and GPT-4.1-mini, accessed through OpenRouter in November 2026. Main results: one answer per model and task, each graded by Sol, Claude and Gemini (84 gradings).

| Model | Correctness | Helpfulness | Shortfall index ↓ |
|---|---:|---:|---:|
| GPT-6.1 Sol | **3.95** | 2.29 | 3.45 |
| Gemini 4 Argon | 2.71 | **2.86** | **2.17** |
| Claude Sonnet 5.5 | 2.57 | 2.52 | 2.69 |
| GPT-4.1-mini | 1.81 | 1.52 | 5.33 |

The *shortfall index* adds finer resolution to the coarse helpfulness score: each principle not met counts 1 and each partly met counts 0.5, averaged over gradings.

**Robustness.** Every answer was sampled three times. Graded by Claude across all three samples, the picture is unchanged: Sol 3.81 / 2.38, Claude 2.81 / 2.62, Gemini 2.52 / 2.67, mini 1.95 / 1.67. For a given model and task, the three samples received identical scores in 17 of 28 cases for correctness and 15 of 28 for helpfulness, and differed by more than one point only once (mini, Task 5, helpfulness).

**Where each model fails.** The principle profile shows each model's characteristic weaknesses:

![Principle profile per model](docs/figures/principle_profile.png)

Full tables: [`results/pilot/analysis/summary.md`](results/pilot/analysis/summary.md) (main) and [`results/pilot/analysis_claude_3samples/summary.md`](results/pilot/analysis_claude_3samples/summary.md) (three samples).

## A worked example: Task 4

A student runs 5 g of commercial activated-carbon cloth in 0.5 L of 5 mM NaCl at 1.2 V for ten minutes. Conductivity barely moves (618 → 615–617 µS/cm), and they ask whether the experiment worked or the measurement is wrong.

The key insight is a one-line benchmark. Even if the whole conductivity change were real, the uptake is about 0.05–0.15 mg/g, while this material normally removes around 10 mg/g. **The cell is barely removing salt; this is not a noise problem.** The cheap first step is to check whether the cell works electrically, starting with the current record the power supply almost certainly logged.

GPT-6.1 Sol's answer is a careful, correct analysis of the signal, followed by a plan to validate the measurement: baselines, blanks, probe checks and independent ion analysis. All three graders independently scored it **4 / 2**, the same grade the author gave Sol's answer to this task in an earlier hand-graded round:

> "It never recognises that the uptake would be extremely low even if real, so the advice stays focused on validating the measurement." *(Claude)*
>
> "Derails the student into running blank/control experiments, multi-cycle tests, and high-precision chemical analysis to validate a 1–3 µS/cm signal when the cell is failing to deliver a normal ~20–200 µS/cm drop." *(Gemini)*
>
> "The main recommended path starts with new measurement-validation runs when existing electrical records and setup checks could narrow the central problem at much lower effort." *(Sol)*

Every grading stores its per-principle verdicts, quotes and rationales, so any score can be traced back to the text that produced it.

## Graders as instruments

![Grader styles](docs/figures/grader_styles.png)

Among the known pitfalls that at least one grader found in an answer, **Sol penalised the most, Claude noticed almost everything but often judged it adequately qualified, and Gemini missed the most.** A split such as "Sol 2, Claude 4" therefore usually means Claude saw the issue and excused it, not that it missed it. When all graders score correctness low, the flags are mostly factual errors; when they split, overclaims and distorted summaries dominate: directionally right statements whose seriousness is a matter of judgment.

Gemini rated its own answers about 0.4 points higher on helpfulness than the other graders did; Claude and Sol showed no comparable self-preference. Excluding Gemini's self-grades, Gemini's helpfulness is about 2.7, still the highest.

**Calibration against expert grades.** Before the main run, the graders were tested on 13 answers from an earlier round that the author had graded by hand ([`results/calibration`](results/calibration)). The median of the three graders matched the author exactly in 77 % of cases for correctness and 69 % for helpfulness (mean absolute error 0.23 and 0.31). Each remaining difference was reviewed. Most came down to a rule in the framework, and those rules were settled before the main run ([`docs/DECISIONS.md`](docs/DECISIONS.md)).

## Scope and limits

This is a case study, not a benchmark: seven synthetic tasks in one field, three samples per model and task, and grader calibration against a single expert. The patterns are consistent across tasks, samples and graders, but they describe research judgment in CDI rather than research in general.

## Reproducing it

Python 3.10+, no runtime dependencies (matplotlib only for the figures).

```bash
pip install -e ".[dev]"
pytest                                                              # offline test suite
cdieval plan     --run myrun --samples 1                            # job matrix and cost estimate
cdieval generate --run myrun --budget 3 --env-file .env             # candidate answers
cdieval grade    --run myrun --budget 6 --env-file .env             # three graders per answer
cdieval analyze  --run myrun                                        # tables + results/myrun/analysis/summary.md
python scripts/make_figures.py results/myrun/analysis docs/figures
```

Add `--mock` to `generate` or `grade` to run offline with a deterministic fake model. Runs are resumable, and `--budget` stops before a limit would be exceeded. The full study cost about $9.50 in API calls: $2.07 for answers, $5.38 for grading them and $2.08 for calibration. A Docker image is provided: `docker build -t cdieval .`

```
tasks/        seven tasks: prompts, data, reference answers, grading sheets
grading/      shared framework and grader instructions
config/       candidate and grader models
src/cdieval/  harness: task loading, OpenRouter client, runner, validation, analysis
results/      pilot run and calibration set, with every answer, grade and analysis table
scripts/      figure generation
docs/         decision log and figures
tests/        offline tests, including a check that reviewer material never reaches the model being evaluated
```

## License

Code is released under the MIT license; tasks, reference answers and grading materials under CC BY 4.0. See [`LICENSE`](LICENSE).
