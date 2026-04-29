# Evaluation Framework

How to establish and track the agent's knowledge over time using the Strider eval set.

---

## Why a Baseline Matters

Before adding any YouTube videos or web content to the agent's context, you need to know:
- What does a vanilla LLM already know about this topic?
- Which specific areas are weakest (and therefore most improvable)?
- How will you objectively prove that augmentation helped?

Without a baseline, "improvement" is subjective.

---

## The Eval Set

**File:** `evals/questions/strider_eval_set.json`

15 questions across 4 categories and 4 difficulty levels:

| Category | # Questions | Tests |
|---|---|---|
| `general_knowledge` | 2 | Basic facts about the NES port — developer, year, differences from arcade |
| `assembly_structure` | 4 | NES hardware architecture — 6502 banking, OAM, PPU, VBlank discipline |
| `bugs_and_glitches` | 4 | Sprite flickering causes, palette corruption, hitbox bugs, Strider-specific bugs |
| `bug_mitigation` | 4 | Assembly-level fixes, ROM patching, reverse engineering tooling |

**Difficulty scale:**
- `1` — Factual recall, findable on Wikipedia
- `2` — Requires NES hardware knowledge
- `3` — Requires combining hardware + game-specific knowledge
- `4` — Requires reverse engineering / ROM hacking expertise

---

## Running the Baseline

```bash
# Activate your environment
source .venv/bin/activate

# Run the vanilla agent against all 15 questions
python evals/run_baseline.py --model gpt-4o

# Score the output with LLM-as-judge
python evals/score_results.py --input evals/results/baseline_gpt4o_<timestamp>.json

# Visually explore results
jupyter notebook notebooks/02_baseline_eval_review.ipynb
```

---

## Scoring Dimensions

Each answer is scored 1–5 on four weighted dimensions:

| Dimension | Weight | What it measures |
|---|---|---|
| Factual Accuracy | 40% | Are the facts correct? Hallucinations → score 1 |
| Specificity | 30% | NES/Strider-specific details vs. vague generalities |
| Completeness | 20% | Does it address all parts of the question? |
| Uncertainty Calibration | 10% | Does the agent flag uncertainty honestly? |

**Threshold:** 3.0+ weighted score = useful answer.

---

## After Augmentation

Run the same eval set again with the same model after adding augmented context:

```bash
python evals/run_baseline.py --model gpt-4o --output evals/results/augmented_run1_<timestamp>.json
python evals/score_results.py --input evals/results/augmented_run1_<timestamp>.json
```

Load both scored JSONs in `notebooks/02_baseline_eval_review.ipynb` and compare.

---

## Tracking Results Over Time

| Run | Type | Date | Overall Score | Biggest Gap |
|---|---|---|---|---|
| `baseline_gpt4o_...` | baseline | — | TBD | TBD |
| *(next run after augmentation)* | augmented | — | TBD | TBD |

Update this table as you run evaluations.
