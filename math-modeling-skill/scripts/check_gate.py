#!/usr/bin/env python3
"""Inspect G1-G6 gate status for a contest workspace."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


GATES = ("G1", "G2", "G3", "G4", "G5", "G6")


def q_dirs(base: Path) -> list[Path]:
    return sorted([p for p in base.glob("Q*") if p.is_dir()])


def count_review_items(text: str) -> int:
    return len(re.findall(r"(\bPASS\b|\[x\]|通过|检查)", text, flags=re.IGNORECASE))


def poc_ok(path: Path) -> bool:
    text = path.read_text(encoding="utf-8", errors="replace")
    code_lines = [
        line for line in text.splitlines()
        if line.strip() and not line.strip().startswith(("#", "%"))
    ]
    has_output = any(token in text for token in ("print(", "disp(", "fprintf(", "result", "verdict"))
    return 0 < len(code_lines) <= 30 and has_output


def check_g1(ws: Path) -> tuple[bool, list[str]]:
    missing = []
    for rel in ("planning/problem_parse.json", "planning/problem_classification.json"):
        if not (ws / rel).exists():
            missing.append(rel)
    return not missing, missing


def check_g2(ws: Path) -> tuple[bool, list[str]]:
    issues = []
    methods = ws / "methods"
    qs = q_dirs(methods)
    if not qs:
        return False, ["methods/Qx directories"]
    for q in qs:
        qid = q.name
        cand = q / f"{qid.lower()}_method_candidates.md"
        if not cand.exists():
            issues.append(str(cand.relative_to(ws)))
        pocs = sorted((q / "poc").glob("*.*")) if (q / "poc").exists() else []
        if not pocs:
            issues.append(f"methods/{qid}/poc/*")
        for poc in pocs:
            if poc.suffix in (".py", ".m") and not poc_ok(poc):
                issues.append(f"{poc.relative_to(ws)} exceeds PoC rule or lacks output")
    return not issues, issues


def check_g3(ws: Path) -> tuple[bool, list[str]]:
    issues = []
    qs = q_dirs(ws / "code")
    if not qs:
        return False, ["code/Qx directories"]
    for q in qs:
        qid = q.name
        reviews = sorted((q / "reviews").glob("*.md")) if (q / "reviews").exists() else []
        if not reviews:
            issues.append(f"code/{qid}/reviews/*.md")
        else:
            if max(count_review_items(p.read_text(encoding="utf-8", errors="replace")) for p in reviews) < 5:
                issues.append(f"code/{qid}/reviews needs >=5 check items")
        summaries = sorted((ws / "results" / qid / "experiments").glob("round*/run_summary.json"))
        if not summaries:
            issues.append(f"results/{qid}/experiments/roundN/run_summary.json")
    return not issues, issues


def check_g4(ws: Path) -> tuple[bool, list[str]]:
    issues = []
    qs = q_dirs(ws / "results")
    if not qs:
        return False, ["results/Qx directories"]
    for q in qs:
        qid = q.name
        for rel in (
            f"results/{qid}/reports/{qid.lower()}_final_result_analysis.md",
            f"results/{qid}/reports/{qid.lower()}_solution_package_for_writer.md",
            f"results/{qid}/reports/frozen_numbers.json",
        ):
            if not (ws / rel).exists():
                issues.append(rel)
    return not issues, issues


def check_g5(ws: Path) -> tuple[bool, list[str]]:
    issues = []
    if not (ws / "paper/main.tex").exists() and not list((ws / "paper/sections").glob("*.tex")):
        issues.append("paper/main.tex or paper/sections/*.tex")
    for tex in [ws / "paper/main.tex", *sorted((ws / "paper/sections").glob("*.tex"))]:
        if not tex.exists():
            continue
        text = tex.read_text(encoding="utf-8", errors="replace")
        for fig in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", text):
            if not (ws / fig).exists() and not (tex.parent / fig).exists():
                issues.append(f"missing figure: {fig}")
    return not issues, issues


def check_g6(ws: Path) -> tuple[bool, list[str]]:
    issues = []
    for name in ("consistency_audit.md", "completeness_audit.md", "quality_audit.md"):
        path = ws / "audits" / name
        if not path.exists():
            issues.append(f"audits/{name}")
        else:
            first = path.read_text(encoding="utf-8", errors="replace").strip().splitlines()
            if not first or "PASSED" not in first[0] or "FAILED" in first[0]:
                issues.append(f"audits/{name} must start with PASSED")
    return not issues, issues


CHECKS = {
    "G1": check_g1,
    "G2": check_g2,
    "G3": check_g3,
    "G4": check_g4,
    "G5": check_g5,
    "G6": check_g6,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--gate", choices=[*GATES, "all"], default="all")
    args = parser.parse_args()
    ws = Path(args.workspace).resolve()
    selected = GATES if args.gate == "all" else (args.gate,)
    report = {}
    all_passed = True
    for gate in selected:
        passed, issues = CHECKS[gate](ws)
        report[gate] = {"passed": passed, "issues": issues}
        all_passed = all_passed and passed
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
