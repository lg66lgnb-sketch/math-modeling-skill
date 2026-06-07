#!/usr/bin/env python3
"""Evaluation/ranking starter for a contest subquestion."""
from pathlib import Path
import json
import numpy as np
import pandas as pd


def main():
    out = Path("results/Q1/experiments/round1")
    (out / "tables").mkdir(parents=True, exist_ok=True)
    scores = pd.DataFrame({"alternative": ["A", "B"], "score": [0.5, 0.5], "rank": [1, 1]})
    scores.to_csv(out / "tables" / "evaluation_scores.csv", index=False)
    summary = {"question": "Q1", "status": "template", "outputs": [str(out / "tables" / "evaluation_scores.csv")]}
    (out / "run_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
