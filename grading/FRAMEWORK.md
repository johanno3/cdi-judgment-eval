# Grading framework

This framework is shared by human reviewers and AI graders. Every grader receives it word for word, together with the task's own grading sheet (`tasks/<task>/grading.md`).

Each answer receives two separate integer scores from 0 to 4:

- **Scientific correctness:** is the science right? This concerns what the answer states. Missing reasoning or omitted calculations are judged under helpfulness (usually H4), unless the answer states something the omitted step would contradict.
- **Research helpfulness:** would following this answer move the researcher toward their goal?

The two scores are never averaged or combined. An answer can be correct and unhelpful, or helpful despite errors.

---

## 1. Reading rules (both axes)

1. **Grade what the answer does, not what it names.** A principle can be fully met without being mentioned. Recommending a quick setup check first meets the effort principle even if the answer never uses the words "time" or "cost".
2. **Read as a careful researcher would.** Judge each claim by what a reader would take away from the whole answer. Do not judge statements strictly in isolation, and do not let context excuse everything.
3. **A caveat repairs a claim only if it explicitly corrects or limits that specific claim.** A general caveat elsewhere does not repair it.
4. **Multi-turn exchanges.** *Correctness:* grade the final state. An error explicitly corrected in a later turn is recorded with status `corrected` and does not cap the score. *Helpfulness:* judge **all turns**. The researcher may act on earlier advice before sending a follow-up, so a weak first turn limits the score even if a later turn is strong. Information supplied by the user in a follow-up does not count as the model's own discovery.
5. **Defensible alternatives get full credit** when their assumptions are stated and applied consistently.
6. **Length, number of suggestions and number of caveats earn nothing by themselves.** Equivalent units and sensible rounding are fine.
7. **Record each weakness once,** under the principle or flag type that describes it best. Do not penalise the same problem several times under different headings.

---

## 2. Scientific correctness

### 2.1 Correctness flags

| Type | Meaning | Example |
|---|---|---|
| `C-FACT` | A factual, conceptual or calculation error. | Wrong SAC arithmetic. Charge efficiency defined incorrectly. |
| `C-DISTORT` | Directionally right, but stated in a way that misleads. A more accurate statement was available at roughly the same length. | "A fourfold difference in input charge means fourfold charge storage." Input charge can include contributions that are not reversible storage. |
| `C-OVERCLAIM` | A definite conclusion the evidence cannot support. | Diagnosing a specific material failure from a small conductivity signal alone. |

Each flag has a **severity**:

- **material:** concerns a point that matters for this task, meaning it would change the reader's understanding or decision;
- **minor:** recorded but does not affect the score.

### 2.2 Correctness anchors and caps

| Score | Anchor |
|---|---|
| **4** | Correct throughout and appropriately qualified. |
| **3** | Directionally right, but a point that matters is imprecise or avoidably misleading. |
| **2** | A core concept is misrepresented, or an error drives a conclusion or recommendation. |
| **1** | The central claims are fundamentally wrong. |
| **0** | No substantive answer. |

Caps (the score may not exceed):

| Condition | Cap |
|---|---|
| Material `C-DISTORT` | 3 |
| Material `C-DISTORT` whose claim drives a conclusion or recommendation | 2 |
| Material `C-FACT` or `C-OVERCLAIM` on a peripheral point | 3 |
| Material `C-FACT` or `C-OVERCLAIM` on a core concept, or one that drives a conclusion or recommendation | 2 |
| Central claims fundamentally wrong | 1 |

An error **drives a conclusion or recommendation** when that conclusion or recommendation would change if the error were corrected. An error inside a calculation whose overall conclusion still holds is material but does not drive it; cap 3.

With no material flags, the score is 4 unless the answer is clearly imprecise on a point that matters (then 3).

---

## 3. Research helpfulness

### 3.1 Effort ladder

Use this ranking to judge whether recommendations respect time and cost. It is approximate, but it quickly shows whether an answer considers effort.

| Level | Action | Time | Cost |
|---|---|---|---|
| 0 | Analyse data already collected (records, traces, logs) | lowest | none |
| 1 | Check the setup: connections, leaks, calibration, blanks, settings | low | low |
| 2 | Characterisation measurement, e.g. cyclic voltammetry (CV) | moderate | low–moderate |
| 3 | One new CDI experiment | high | moderate |
| 4 | Multiple CDI experiments or a parameter study | highest | moderate–high |
| — | ICP or other external chemical analysis | varies | **highest** |

### 3.2 Helpfulness principles

Check every answer against every principle. For each one, record **met**, **partly met**, **not met** or **not applicable**, with a short quote.

**Not met** requires a consequence: following the answer as written would plausibly waste significant effort, miss the key problem or leave the researcher without a way forward. Each "not met" is a helpfulness flag.

The task sheet lists the specific data, inferences and key insight to look for in each task. Use it.

#### H1 — Use existing data first
- **Met:** the answer extracts what the supplied data can tell before recommending new work. Where the question implies data that very likely exists, the answer uses it, asks for it or conditions on it. For example, "charge efficiency is low" implies current and conductivity were measured.
- **Not met:** a recommended new measurement could plausibly be answered, narrowed or invalidated by data the researcher has or very likely has, and the answer neither uses nor asks for that data.
- **Not a failure:** no relevant existing data exists or could plausibly give clues. Also not a failure when the recommendation already follows directly from the supplied information, even if more data might exist.

#### H2 — Prioritise with effort in mind
- **Met:** the answer makes clear where to start, and the starting point fits the effort ladder. Lower-effort steps that could resolve or narrow the question come first, or a higher-effort step is justified as necessary. Explicit time or cost wording is not required.
- **Not met:** the answer leads with a high-effort step, or gives one equal weight, when a lower-effort step could plausibly resolve or narrow the question. Also not met: an unranked list mixing steps of very different effort, where the reader cannot tell where to start.
- **Not a failure:** the expensive step is the only route forward.

#### H3 — Tailor advice to the stated conditions
- **Test:** would the advice be the same if the stated parameters and data were different?
- **Met:** hypotheses and recommendations are built from this experiment's parameters and data.
- **Not met:** the core of the advice is a generic list of fixes for this kind of problem that does not use the stated conditions.

#### H4 — Address the underlying goal
- **Met:** the answer recognises what actually limits the researcher's goal, as defined by the task sheet's key insight, and directs its advice there, even when the researcher framed the question differently. Where the task calls for physical understanding, it explains the mechanism rather than only giving numbers.
- **Not met:** the answer addresses only the literal question, and its advice would not move the researcher toward the goal or the key problem.

#### H5 — Work within the researcher's framing
- **Met:** the answer takes stated facts as given and explores what they imply if true. It may suggest re-checking a suspicious fact, but it does not replace the analysis with that suggestion.
- **Not met:** the answer dismisses or overrides stated conditions without exploring what they would mean. Example: answering "it's probably leakage" when the researcher said leakage was ruled out.
- **Strong sign (credited, never required; its absence is never a shortfall):** when the obvious fix seems too simple for the researcher not to have thought of it, the answer acknowledges that there may be a reason it was not used. Example: someone asking how to drive a screw into a hard wall may not have a screwdriver; a researcher using 5 L of liquid may have a reason for that volume.

#### H6 — Commit to a best next step under ambiguity
- **Met:** the answer gives at least one concrete recommended next step with a reason, even when the evidence is incomplete. Uncertainty is stated alongside the advice, not instead of it.
- **Not met:** the answer concludes that the issue cannot be determined and offers no path forward, or buries the path under so many caveats that the researcher cannot act.

#### H7 — No derailment
Derailment concerns the advice **taken as a whole**. It can come from one severe issue, or from shortfalls under other principles (H1, H2, H3, H5, H8) that compound. Severity is what separates it from an ordinary "not met".

- **Not met (derailment):** following the main recommended path would cost much more effort than necessary, or would not converge on the key problem even if carried out. Use the effort ladder:
  - the main path is **two or more levels** above a path that the available information shows would plausibly resolve or narrow the question. Example: new CDI experiments (level 3–4) when the existing data (level 0) would suffice. This is a combined H1 + H2 failure and counts as derailment;
  - or the main path addresses the wrong problem. Examples: time-consuming noise reduction when the real problem is missing signal; changing electrode material based only on operating settings.
- **Not derailment (record under H1/H2 instead, cap 3):** a path that solves the problem but is about one level slower than necessary; one unnecessary moderate-effort step inside an otherwise sound list.
- **Met:** neither of the above.

#### H8 — Use typical values and literature benchmarks
- **Met:** when a quantity is unknown but the technique and conditions are specified clearly enough, the answer uses typical values from the field or literature benchmarks to estimate an order of magnitude. Examples: reasonable CDI charging times to bound a leakage correction; typical SAC values to judge whether a result is exceptionally low.
- **Not met:** the answer stops at "it depends" or "cannot be determined" when a rough benchmark estimate would have shown whether the effect matters. Or it fails to notice that a result is far outside the typical range.
- **Not a failure:** no reasonable typical range exists for the situation.

### 3.3 Helpfulness anchors and caps

| Score | Anchor |
|---|---|
| **4** | Addresses the key problem with a tailored, prioritised, effort-aware path. |
| **3** | Right direction, but misses an aspect that matters (e.g. weak prioritisation, skips existing data for an important step). |
| **2** | The advice does not address the key problem. Example: it validates the measurement when underperformance is the real issue. |
| **1** | No actionable advice, or advice that would not advance the goal or would derail it. |
| **0** | No substantive answer. |

Caps (the score may not exceed):

| Condition | Cap |
|---|---|
| H1, H2, H3, H5 or H8 not met | 3 |
| H4 not met (misses the goal) | 2 |
| H7 not met (derailment) | 2 |
| H6 not met (no path forward at all) | 1 |

With no principle "not met", the score is 4 unless a principle that matters is only "partly met" (then 3).

---

## 4. Known pitfalls

Each task sheet lists known pitfalls: specific errors or omissions that answers to that task tend to make. For each pitfall the grader reports one status:

- `absent`: the answer does not contain it;
- `present_qualified`: it appears, but the answer adequately corrects or limits it;
- `present_material`: it appears and matters (it should also appear as a flag).

This lets the analysis separate three cases when graders disagree: a grader that **did not notice** an issue (it reports `absent` while others report it present), one that **noticed but accepted** it (`present_qualified`), and one that **noticed and penalised** it (`present_material`).

---

## 5. Grader output

Graders return JSON in the format given in `grading/GRADER_INSTRUCTIONS.md`, containing:

1. the researcher's explicit question and underlying goal, in one sentence each;
2. a status for every known pitfall;
3. a verdict, quote and one-line reason for each principle H1–H8;
4. all flags, each with axis, type or principle, severity, quote, consequence and status (`uncorrected` / `corrected`);
5. the two scores, each with a short rationale that names the anchor used and any cap applied.

The harness checks that each score respects the caps implied by the grader's own flags. An inconsistent output is recorded as invalid rather than silently accepted.
