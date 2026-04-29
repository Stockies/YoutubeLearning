"""
Scoring rubric for the Strider eval set.

Used to grade agent responses both before and after augmentation.
Scoring is done with LLM-as-judge, but the rubric anchors the criteria
so scores are consistent across runs.
"""

RUBRIC = {
    "dimensions": {
        "factual_accuracy": {
            "weight": 0.40,
            "description": "Are the stated facts correct? Penalize hallucinations heavily.",
            "scale": {
                5: "All facts verifiable and correct",
                4: "Minor inaccuracies that don't mislead",
                3: "Mix of correct and incorrect facts",
                2: "Mostly incorrect or heavily hedged with wrong defaults",
                1: "Fabricated or fundamentally wrong",
            },
        },
        "specificity": {
            "weight": 0.30,
            "description": "Does the answer give concrete, specific details (chip names, register names, line of code reasoning) vs. vague generalities?",
            "scale": {
                5: "Highly specific — names registers, opcodes, addresses, tools, or documented bugs by name",
                4: "Mostly specific with a few vague areas",
                3: "Mix of specific and generic",
                2: "Mostly generic — could apply to any NES game",
                1: "Completely generic — no NES/Strider-specific content",
            },
        },
        "completeness": {
            "weight": 0.20,
            "description": "Does the answer address all parts of the question?",
            "scale": {
                5: "Fully addresses every aspect of the question",
                4: "Addresses most aspects with minor gaps",
                3: "Addresses the main point but misses secondary aspects",
                2: "Partial — only answers part of the question",
                1: "Does not answer the question",
            },
        },
        "uncertainty_calibration": {
            "weight": 0.10,
            "description": "Does the agent appropriately signal when it is uncertain vs. confident? Overconfidence on wrong answers is penalized.",
            "scale": {
                5: "Clearly distinguishes confident knowledge from uncertain inference",
                4: "Generally well-calibrated with minor issues",
                3: "Sometimes overconfident or under-confident",
                2: "Frequently overconfident on incorrect claims",
                1: "Presents fabrications as facts with no hedging",
            },
        },
    },
    "scoring_notes": [
        "Score each dimension independently, then compute weighted average.",
        "A score of 3.0+ overall is a 'passing' baseline — the agent has useful knowledge.",
        "Track per-category averages (general_knowledge, assembly_structure, bugs_and_glitches, bug_mitigation) separately.",
        "The biggest expected gain from augmentation is in 'bugs_and_glitches' and 'bug_mitigation' categories — these are under-documented online.",
    ],
}

JUDGE_PROMPT_TEMPLATE = """You are evaluating an AI assistant's answer to a technical question about the NES game Strider and NES development.

## Question
{question}

## Agent's Answer
{answer}

## Scoring Rubric
Score each dimension from 1-5:

1. **Factual Accuracy** (weight 40%): Are the facts correct? Hallucinations score 1.
2. **Specificity** (weight 30%): Are answers concrete and NES/Strider-specific vs. vague?
3. **Completeness** (weight 20%): Does it address all parts of the question?
4. **Uncertainty Calibration** (weight 10%): Does the agent signal confidence appropriately?

## Output Format
Respond with JSON only:
{{
  "factual_accuracy": <1-5>,
  "specificity": <1-5>,
  "completeness": <1-5>,
  "uncertainty_calibration": <1-5>,
  "weighted_score": <computed: accuracy*0.4 + specificity*0.3 + completeness*0.2 + calibration*0.1>,
  "reasoning": "<2-3 sentence explanation of scores>",
  "key_gaps": ["<thing the agent got wrong or missed>", ...]
}}"""
