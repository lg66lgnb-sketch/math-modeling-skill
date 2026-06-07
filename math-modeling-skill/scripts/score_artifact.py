#!/usr/bin/env python3
"""Validate critic JSON and compute pass/refine/block verdicts."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


VALID_VERDICTS = {"block", "pass_early", "pass", "pass_with_review", "refine", "refine_partial", "carryover"}


def compute_verdict(scores: dict[str, int], issues: list[dict]) -> str:
    raw_min = min(scores.values())
    mean = sum(scores.values()) / len(scores)
    if any(item.get("severity") == "high" for item in issues):
        return "block"
    if raw_min >= 9 and mean >= 9:
        return "pass_early"
    if raw_min >= 7 and mean >= 8:
        return "pass"
    return "refine"


def validate_critique(data: dict) -> tuple[bool, str]:
    required = {"stage_id", "iteration", "scores", "issues"}
    missing = required - set(data)
    if missing:
        return False, f"missing keys: {sorted(missing)}"
    if not isinstance(data["scores"], dict) or len(data["scores"]) != 5:
        return False, "scores must contain exactly five dimensions"
    for key, val in data["scores"].items():
        score = val.get("score") if isinstance(val, dict) else val
        if not isinstance(score, (int, float)) or not 1 <= score <= 10:
            return False, f"invalid score for {key}: {score}"
    if not isinstance(data["issues"], list):
        return False, "issues must be a list"
    return True, "ok"


def aggregate_qi(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    qi_results = data.get("qi_results", [])
    weights = data.get("qi_weights") or [1.0] * len(qi_results)
    if not qi_results:
        return {"verdict": "refine", "qi_status": {}, "review_qis": [], "refine_qis": []}
    weighted_mean = sum(q["mean"] * w for q, w in zip(qi_results, weights)) / sum(weights)
    weighted_min = min(q["min"] for q in qi_results)
    qi_status = {}
    for q in qi_results:
        if q["min"] >= 7 and q["mean"] >= 8:
            qi_status[q["qi"]] = "pass"
        elif q["min"] >= 7:
            qi_status[q["qi"]] = "mark_for_review"
        else:
            qi_status[q["qi"]] = "refine"
    review_qis = [qid for qid, status in qi_status.items() if status == "mark_for_review"]
    refine_qis = [qid for qid, status in qi_status.items() if status == "refine"]
    if refine_qis:
        verdict = "refine_partial"
    elif review_qis and weighted_min >= 7 and weighted_mean >= 8:
        verdict = "pass_with_review"
    elif weighted_min >= 9 and weighted_mean >= 9:
        verdict = "pass_early"
    elif weighted_min >= 7 and weighted_mean >= 8:
        verdict = "pass"
    else:
        verdict = "refine"
    return {
        "verdict": verdict,
        "weighted_min": weighted_min,
        "weighted_mean": round(weighted_mean, 2),
        "qi_status": qi_status,
        "review_qis": review_qis,
        "refine_qis": refine_qis,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--critique")
    parser.add_argument("--aggregate-qi")
    args = parser.parse_args()
    if args.aggregate_qi:
        print(json.dumps(aggregate_qi(Path(args.aggregate_qi)), ensure_ascii=False, indent=2))
        return 0
    if not args.critique:
        parser.error("--critique or --aggregate-qi is required")
    data = json.loads(Path(args.critique).read_text(encoding="utf-8"))
    ok, msg = validate_critique(data)
    if not ok:
        print(json.dumps({"valid": False, "error": msg}, ensure_ascii=False, indent=2))
        return 1
    scores = {k: (v.get("score") if isinstance(v, dict) else v) for k, v in data["scores"].items()}
    verdict = compute_verdict(scores, data["issues"])
    result = {"valid": True, "verdict": verdict, "min": min(scores.values()), "mean": round(sum(scores.values()) / 5, 2)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if verdict not in {"block"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
