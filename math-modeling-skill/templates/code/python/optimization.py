#!/usr/bin/env python3
"""Optimization starter for a contest subquestion."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

SEED = 2026
np.random.seed(SEED)


def main():
    out = Path("results/Q1/experiments/round1")
    (out / "metrics").mkdir(parents=True, exist_ok=True)
    (out / "tables").mkdir(parents=True, exist_ok=True)
    values = pd.DataFrame({"item": ["baseline", "model"], "objective": [0.0, 0.0]})
    values.to_csv(out / "tables" / "optimization_results.csv", index=False)
    summary = {"question": "Q1", "seed": SEED, "status": "template", "outputs": [str(out / "tables" / "optimization_results.csv")]}
    (out / "run_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
