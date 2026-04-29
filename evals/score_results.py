"""
Score a baseline (or augmented) run using LLM-as-judge.

Usage:
    python evals/score_results.py --input evals/results/baseline_gpt4o_<timestamp>.json
"""

import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

from openai import OpenAI
from dotenv import load_dotenv
from evals.rubric import JUDGE_PROMPT_TEMPLATE

load_dotenv()

JUDGE_MODEL = "gpt-4o"


def score_result(result: dict, client: OpenAI) -> dict:
    prompt = JUDGE_PROMPT_TEMPLATE.format(
        question=result["question"],
        answer=result["answer"],
    )

    response = client.chat.completions.create(
        model=JUDGE_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format={"type": "json_object"},
    )

    scores = json.loads(response.choices[0].message.content)
    return {**result, "scores": scores}


def print_summary(scored: list[dict]):
    categories = {}
    overall_scores = []

    for r in scored:
        s = r["scores"].get("weighted_score", 0)
        overall_scores.append(s)
        cat = r["category"]
        categories.setdefault(cat, []).append(s)

    print("\n📊 RESULTS SUMMARY")
    print("=" * 50)
    print(f"Overall average:  {sum(overall_scores)/len(overall_scores):.2f} / 5.00")
    print()
    print("By category:")
    for cat, scores in sorted(categories.items()):
        avg = sum(scores) / len(scores)
        bar = "█" * int(avg) + "░" * (5 - int(avg))
        print(f"  {cat:<25} {bar}  {avg:.2f}")
    print()
    print("Per question:")
    for r in scored:
        s = r["scores"].get("weighted_score", 0)
        flag = "✅" if s >= 3.5 else ("⚠️ " if s >= 2.5 else "❌")
        print(f"  {flag} [{r['id']}] {s:.2f}  {r['question'][:55]}...")


def main():
    parser = argparse.ArgumentParser(description="Score eval results with LLM-as-judge")
    parser.add_argument("--input", required=True, help="Path to a baseline or augmented results JSON")
    parser.add_argument("--output", default=None, help="Path to save scored results")
    args = parser.parse_args()

    input_path = Path(args.input)
    run_data = json.loads(input_path.read_text())

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_path = Path(
        args.output or str(input_path).replace(".json", f"_scored_{timestamp}.json")
    )

    client = OpenAI()
    results = run_data["results"]

    print(f"Scoring {len(results)} results with {JUDGE_MODEL}...")
    scored = []
    for i, r in enumerate(results, 1):
        print(f"  [{i}/{len(results)}] {r['id']}...")
        scored.append(score_result(r, client))

    run_data["results"] = scored
    run_data["scored_at"] = timestamp
    run_data["judge_model"] = JUDGE_MODEL

    output_path.write_text(json.dumps(run_data, indent=2))
    print(f"\n✅ Scored results saved to {output_path}")

    print_summary(scored)


if __name__ == "__main__":
    main()
