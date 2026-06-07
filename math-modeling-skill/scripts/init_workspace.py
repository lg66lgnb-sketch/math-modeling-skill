#!/usr/bin/env python3
"""Initialize a math modeling contest workspace."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_DIRS = [
    "state",
    "planning",
    "methods",
    "code",
    "results",
    "robustness",
    "paper/sections",
    "figures",
    "tables",
    "audits",
    "workspace/problem",
    "workspace/data_raw",
    "workspace/data_clean",
    "workspace/archived",
    "scratch",
]


def skill_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_template() -> dict:
    path = skill_root() / "templates" / "state" / "decision_log.json"
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", default=".", help="Contest workspace to initialize")
    parser.add_argument("--competition", choices=["cumcm", "mcm", "undecided"], default=None)
    parser.add_argument("--letter", default=None)
    parser.add_argument("--deadline", default=None)
    parser.add_argument("--team-mode", default="solo_plus_agents")
    parser.add_argument("--force", action="store_true", help="Overwrite decision_log.json")
    args = parser.parse_args()

    ws = Path(args.workspace).resolve()
    ws.mkdir(parents=True, exist_ok=True)
    for rel in DEFAULT_DIRS:
        (ws / rel).mkdir(parents=True, exist_ok=True)

    log_path = ws / "state" / "decision_log.json"
    if log_path.exists() and not args.force:
        log = json.loads(log_path.read_text(encoding="utf-8"))
        status = "existing"
    else:
        log = load_template()
        status = "created"

    if args.competition:
        log["competition"] = None if args.competition == "undecided" else args.competition
    if args.letter:
        log["problem_meta"]["letter"] = args.letter
    if args.deadline:
        log["problem_meta"]["deadline"] = args.deadline
    log["team"]["mode"] = args.team_mode
    log.setdefault("events", []).append({
        "ts": datetime.now(timezone.utc).isoformat(),
        "type": "workspace_init",
        "status": status,
        "workspace": str(ws),
    })
    log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps({
        "workspace": str(ws),
        "decision_log": str(log_path),
        "status": status,
        "created_dirs": DEFAULT_DIRS,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
