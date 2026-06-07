#!/usr/bin/env python3
"""Audit LaTeX paper traceability against frozen numbers and figure files."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


NUM_RE = re.compile(r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
FIG_RE = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")


def normalize_num(value) -> set[str]:
    try:
        f = float(value)
    except (TypeError, ValueError):
        return set()
    out = {str(value), f"{f:g}", f"{f:.2f}", f"{f:.3f}", f"{f:.4f}"}
    return {x.rstrip("0").rstrip(".") if "." in x else x for x in out}


def collect_tex(ws: Path) -> tuple[str, list[Path]]:
    files = []
    if (ws / "paper/main.tex").exists():
        files.append(ws / "paper/main.tex")
    files.extend(sorted((ws / "paper/sections").glob("*.tex")))
    chunks = []
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.name == "main.tex" and "\\begin{document}" in text:
            text = text.split("\\begin{document}", 1)[1]
        chunks.append(text)
    text = "\n".join(chunks)
    return text, files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--write", action="store_true", help="Write audits/consistency_audit.md")
    args = parser.parse_args()
    ws = Path(args.workspace).resolve()
    tex_text, tex_files = collect_tex(ws)
    issues = []
    if not tex_files:
        issues.append("No LaTeX files found under paper/.")

    frozen_values = set()
    frozen_files = sorted((ws / "results").glob("Q*/reports/frozen_numbers.json"))
    for frozen in frozen_files:
        data = json.loads(frozen.read_text(encoding="utf-8"))
        for claim in data.get("claims", []):
            frozen_values.update(normalize_num(claim.get("value")))

    if not frozen_files:
        issues.append("No frozen_numbers.json files found.")

    paper_numbers = {m.group(0) for m in NUM_RE.finditer(tex_text)}
    # Ignore common structural numbers and years; flag only likely result numbers.
    likely_numbers = {n for n in paper_numbers if any(ch in n for ch in ".eE") or abs(float(n)) > 20}
    untraced = sorted(n for n in likely_numbers if n not in frozen_values)
    if untraced:
        issues.append("Potential untraced paper numbers: " + ", ".join(untraced[:30]))

    for fig in FIG_RE.findall(tex_text):
        candidates = [ws / fig, ws / "paper" / fig, ws / "figures" / Path(fig).name]
        if not any(p.exists() for p in candidates):
            issues.append(f"Missing figure referenced by LaTeX: {fig}")

    verdict = "PASSED" if not issues else "FAILED"
    report = verdict + "\n\n# Consistency Audit\n\n"
    report += f"- LaTeX files checked: {len(tex_files)}\n"
    report += f"- Frozen files checked: {len(frozen_files)}\n"
    if issues:
        report += "\n## Issues\n\n" + "\n".join(f"- {issue}" for issue in issues) + "\n"
    else:
        report += "\nNo traceability blockers found.\n"

    if args.write:
        out = ws / "audits" / "consistency_audit.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
        print(str(out))
    else:
        print(report)
    return 0 if verdict == "PASSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
