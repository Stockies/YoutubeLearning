"""
Baseline runner: query a vanilla LLM agent with the Strider eval set
and record raw responses before any augmentation.

Run this BEFORE adding any YouTube/web knowledge to the agent.
Run it again AFTER augmentation to measure improvement.

Usage:
    python evals/run_baseline.py --model gpt-4o --output evals/results/baseline_gpt4o.json
"""

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a knowledgeable assistant. Answer the following question as completely 
and accurately as you can. If you are uncertain about specific details, say so explicitly rather 
than guessing. Be as technically specific as possible."""


def run_eval(questions: list[dict], model: str, client: OpenAI) -> list[dict]:
    results = []

    for i, q in enumerate(questions, 1):
        print(f"[{i}/{len(questions)}] {q['id']}: {q['question'][:60]}...")

        start = time.time()
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": q["question"]},
            ],
            temperature=0,  # deterministic for reproducibility
        )
        elapsed = time.time() - start

        answer = response.choices[0].message.content

        results.append({
            "id": q["id"],
            "category": q["category"],
            "difficulty": q["difficulty"],
            "question": q["question"],
            "answer": answer,
            "model": model,
            "tokens_used": response.usage.total_tokens,
            "latency_s": round(elapsed, 2),
            "augmented": False,
        })

        print(f"  ✓ {response.usage.total_tokens} tokens, {elapsed:.1f}s\n")

    return results


def main():
    parser = argparse.ArgumentParser(description="Run Strider eval baseline")
    parser.add_argument("--model", default="gpt-4o", help="OpenAI model to use")
    parser.add_argument(
        "--questions",
        default="evals/questions/strider_eval_set.json",
        help="Path to eval question set",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path (defaults to evals/results/baseline_<model>_<timestamp>.json)",
    )
    args = parser.parse_args()

    questions_path = Path(args.questions)
    questions = json.loads(questions_path.read_text())

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_path = Path(
        args.output or f"evals/results/baseline_{args.model.replace('/', '-')}_{timestamp}.json"
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)

    client = OpenAI()

    print(f"Model:     {args.model}")
    print(f"Questions: {len(questions)}")
    print(f"Output:    {output_path}\n")

    results = run_eval(questions, args.model, client)

    run_metadata = {
        "run_type": "baseline",
        "model": args.model,
        "timestamp": timestamp,
        "question_count": len(questions),
        "results": results,
    }

    output_path.write_text(json.dumps(run_metadata, indent=2))
    print(f"\n✅ Saved {len(results)} results to {output_path}")


if __name__ == "__main__":
    main()
