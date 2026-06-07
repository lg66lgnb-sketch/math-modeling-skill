#!/usr/bin/env python3
"""Simulation starter for a contest subquestion."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

SEED = 2026
np.random.seed(SEED)


def main():
    out = Path("results/Q1/experiments/round1")
    (out / "metrics").mkdir(parents=True, exist_ok=True)
    samples = np.zeros(10)
    result = {"mean": float(samples.mean()), "std": float(samples.std())}
    pd.DataFrame([result]).to_csv(out / "metrics" / "simulation_metrics.csv", index=False)
    summary = {"question": "Q1", "seed": SEED, "status": "template", "metrics": result}
    (out / "run_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
