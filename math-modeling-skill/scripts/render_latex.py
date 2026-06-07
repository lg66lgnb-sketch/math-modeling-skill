#!/usr/bin/env python3
"""Compile a CUMCM or MCM/ICM LaTeX paper."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def skill_root() -> Path:
    return Path(__file__).resolve().parents[1]


def default_engine(competition: str) -> str:
    return "xelatex" if competition == "cumcm" else "pdflatex"


def ensure_main_tex(ws: Path, competition: str) -> Path:
    paper = ws / "paper"
    sections = paper / "sections"
    sections.mkdir(parents=True, exist_ok=True)
    main = paper / "main.tex"
    if not main.exists():
        template = skill_root() / "templates" / "latex" / competition / "main.tex"
        main.write_text(template.read_text(encoding="utf-8"), encoding="utf-8")
    for name in ["problem_restatement", "problem_analysis", "foundation", "models", "robustness", "evaluation", "references", "appendix", "introduction", "results"]:
        path = sections / f"{name}.tex"
        if not path.exists():
            path.write_text("% TODO: fill this section from solution packages and frozen numbers.\n", encoding="utf-8")
    return main


def run(cmd: list[str], cwd: Path) -> dict:
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return {"cmd": cmd, "returncode": proc.returncode, "stdout_tail": proc.stdout[-2000:], "stderr_tail": proc.stderr[-2000:]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--competition", choices=["cumcm", "mcm"], required=True)
    parser.add_argument("--engine", default=None)
    parser.add_argument("--no-compile", action="store_true")
    args = parser.parse_args()

    ws = Path(args.workspace).resolve()
    main_tex = ensure_main_tex(ws, args.competition)
    engine = args.engine or default_engine(args.competition)
    report = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "competition": args.competition,
        "main_tex": str(main_tex),
        "engine": engine,
        "commands": [],
    }
    if args.no_compile:
        report["status"] = "prepared_no_compile"
    else:
        latexmk = shutil.which("latexmk")
        if latexmk:
            cmd = [latexmk, "-pdf", "-interaction=nonstopmode", main_tex.name]
            if engine == "xelatex":
                cmd = [latexmk, "-xelatex", "-interaction=nonstopmode", main_tex.name]
            report["commands"].append(run(cmd, main_tex.parent))
        else:
            exe = shutil.which(engine)
            if not exe:
                report["status"] = "engine_missing"
                report["error"] = f"{engine} not found in PATH"
            else:
                for _ in range(2):
                    report["commands"].append(run([exe, "-interaction=nonstopmode", main_tex.name], main_tex.parent))
        if "status" not in report:
            report["status"] = "passed" if report["commands"] and all(c["returncode"] == 0 for c in report["commands"]) else "failed"

    out = ws / "paper" / "compile_report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report.get("status") in {"passed", "prepared_no_compile"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
