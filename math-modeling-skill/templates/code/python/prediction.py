#!/usr/bin/env python3
"""Prediction starter for a contest subquestion."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

SEED = 2026
np.random.seed(SEED)


def main():
    out = Path("results/Q1/experiments/round1")
    (out / "metrics").mkdir(parents=True, exist_ok=True)
    y_true = np.array([0.0])
    y_pred = np.array([0.0])
    mae = float(np.mean(np.abs(y_true - y_pred)))
    pd.DataFrame([{"metric": "MAE", "value": mae}]).to_csv(out / "metrics" / "prediction_metrics.csv", index=False)
    summary = {"question": "Q1", "seed": SEED, "status": "template", "metrics": {"MAE": mae}}
    (out / "run_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
