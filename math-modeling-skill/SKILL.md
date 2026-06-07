---
name: math-modeling-skill
description: Source-backed mathematical modeling contest workflow for CUMCM and MCM/ICM. Use when Codex helps with 数学建模, 数模竞赛, CUMCM 国赛, MCM/ICM 美赛, contest problem selection, problem parsing, model selection, Python solving, robustness analysis, LaTeX paper writing, frozen result traceability, or final contest-paper audit.
---

# Math Modeling Skill

This skill guides an agent and a human through a CUMCM or MCM/ICM modeling contest with numbered questions, virtual roles, hard quality gates, Python-first solving, and LaTeX-native final papers.

## Operating Principles

- Treat CUMCM and MCM/ICM as equal first-class competitions. At kickoff, ask the user to choose: `1) CUMCM`, `2) MCM/ICM`, or `3) undecided/general preparation`. Do not assume a default competition.
- Use numbered questions for every user decision. The user should not edit JSON, run scripts, or choose file paths unless they want to.
- Work as three virtual roles even for a solo user: modeling analyst, coding implementer, and paper writer. See `references/roles.md`.
- Use LaTeX as the authoritative paper source. Markdown is allowed for solution packages, audits, and diff-friendly notes, not as the final paper authority.
- Never write numerical paper claims before results are frozen into `frozen_numbers.json`.
- Never claim model superiority without a baseline and robustness or sensitivity evidence.

## Source-Backed Rewrite

This skill is a rewritten fusion of four reference skills, not a direct folder merge. Before changing inherited workflow behavior, read `references/source-map.md` to see what was absorbed, rewritten, or intentionally omitted.

## Quick Start

When a user says "开始建模", "做国赛", "do MCM", or asks for a contest solution:

1. Read `references/questioning-protocol.md`.
2. Ask the kickoff questions in numbered form:
   - competition: CUMCM / MCM-ICM / undecided
   - problem letter or "not released"
   - solo/team roles
   - deadline
   - problem and attachment paths
3. Run or mirror `scripts/init_workspace.py` to create the workspace skeleton and `state/decision_log.json`.
4. Load only the chosen competition pack under `competitions/<competition>/`. If the user chose undecided, load no competition-specific rules yet.
5. Follow `references/workflow.md` and enforce `references/qa-gates.md`.

## Workflow Index

Use the 10-stage workflow in `references/workflow.md`:

1. Kickoff
2. Problem Selection
3. Problem Analysis
4. Method Selection
5. Foundation
6. Subproblem Loop
7. Robustness
8. Solution Package
9. LaTeX Writing
10. Final Review

The hard gates in `references/qa-gates.md` override stage momentum. A later artifact does not prove earlier gates passed.

## Resource Loading

- Read `references/questioning-protocol.md` whenever a user decision is needed.
- Read `references/method-selection.md` before proposing candidate methods.
- Read `references/artifact-discipline.md` before code generation, result freezing, or paper handoff.
- Read `references/paper-writing-latex.md` before writing or editing paper `.tex` files.
- Read `references/audit-protocol.md` before final review.
- Load `references/algorithm-library/README.md` first, then only the relevant algorithm note if one exists.

## Script Use

Scripts are helpers, not substitutes for reasoning:

- `scripts/init_workspace.py`: initialize contest workspace and state.
- `scripts/check_gate.py`: inspect G1-G6 status and report blockers.
- `scripts/score_artifact.py`: validate structured critic JSON and compute verdicts.
- `scripts/freeze_numbers.py`: create `frozen_numbers.json` from result files.
- `scripts/audit_traceability.py`: check paper numbers and figures against frozen/result artifacts.
- `scripts/render_latex.py`: compile CUMCM or MCM/ICM LaTeX papers and write a compile report.

Use `python3` to run scripts in environments where `python` is unavailable.
