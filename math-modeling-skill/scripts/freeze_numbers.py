#!/usr/bin/env python3
"""Freeze numerical claims from CSV/JSON result files."""
from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path


def iso_mtime(path: Path) -> str:
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat()


def numbers_from_csv(path: Path) -> list[dict]:
    claims = []
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row_idx, row in enumerate(reader, start=1):
            for col, raw in row.items():
                try:
                    value = float(str(raw).strip())
                except (TypeError, ValueError):
                    continue
                claims.append({
                    "label": f"{path.name}:{col}:row{row_idx}",
                    "value": value,
                    "source_file": str(path),
                    "source_locator": f"row={row_idx}, column={col}",
                })
    return claims


def walk_json(obj, prefix: str, path: Path) -> list[dict]:
    claims = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            claims.extend(walk_json(value, f"{prefix}.{key}" if prefix else key, path))
    elif isinstance(obj, list):
        for idx, value in enumerate(obj):
            claims.extend(walk_json(value, f"{prefix}[{idx}]", path))
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        claims.append({
            "label": f"{path.name}:{prefix}",
            "value": obj,
            "source_file": str(path),
            "source_locator": prefix,
        })
    return claims


def numbers_from_json(path: Path) -> list[dict]:
    return walk_json(json.loads(path.read_text(encoding="utf-8")), "", path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--subquestion", required=True, help="Q1, Q2, ...")
    parser.add_argument("--source", action="append", required=True, help="CSV or JSON result file; repeatable")
    parser.add_argument("--method", default=None)
    args = parser.parse_args()

    ws = Path(args.workspace).resolve()
    qid = args.subquestion.upper()
    claims = []
    source_paths = []
    for item in args.source:
        path = Path(item)
        if not path.is_absolute():
            path = ws / path
        if not path.exists():
            raise FileNotFoundError(path)
        source_paths.append(path)
        if path.suffix.lower() == ".csv":
            claims.extend(numbers_from_csv(path))
        elif path.suffix.lower() == ".json":
            claims.extend(numbers_from_json(path))
        else:
            raise ValueError(f"unsupported source type: {path}")

    for idx, claim in enumerate(claims, start=1):
        claim["id"] = f"{qid.lower()}_claim_{idx:03d}"
        claim["precision_for_paper"] = 4

    code_sources = []
    code_dir = ws / "code" / qid
    if code_dir.exists():
        for path in sorted(code_dir.rglob("*")):
            if path.is_file() and path.suffix in {".py", ".m"}:
                code_sources.append({"path": str(path.relative_to(ws)), "mtime": iso_mtime(path)})

    out_dir = ws / "results" / qid / "reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    output = {
        "subquestion": qid,
        "frozen_at": datetime.now(timezone.utc).isoformat(),
        "frozen_by_skill": "math-modeling-skill/freeze_numbers.py",
        "source_method": args.method,
        "source_files": [{"path": str(p.relative_to(ws)), "mtime": iso_mtime(p)} for p in source_paths],
        "code_source_files": code_sources,
        "claims": claims,
    }
    out_path = out_dir / "frozen_numbers.json"
    out_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"output": str(out_path), "claims": len(claims)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
