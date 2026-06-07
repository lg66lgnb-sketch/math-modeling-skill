# Workflow

This workflow has ten stages and six hard gates. The stages describe what to do; the gates decide whether it is safe to advance.

## Stage 1: Kickoff

Goal: initialize competition choice, team context, deadline, files, and workspace.

Outputs:

- `state/decision_log.json`
- workspace folders
- initial progress summary

Use `scripts/init_workspace.py`.

## Stage 2: Problem Selection

Goal: compare problem options within the selected competition.

For each option, score:

- data availability and cleaning risk
- model fit
- implementation time
- writing clarity
- innovation space
- team fit

Output:

- `planning/problem_selection.md`
- selected or deferred problem decision in state

## Stage 3: Problem Analysis

Goal: convert the problem statement into subquestions, inputs, outputs, constraints, data needs, and dependencies.

Output:

- `planning/problem_parse.json`
- `planning/problem_classification.json`
- `planning/question_dependency.md`

Do not select final models in this stage.

## Stage 4: Method Selection

Goal: produce 2-4 candidate methods per subquestion.

Every subquestion needs:

- a simple baseline
- one or more main candidates
- rejected tempting methods with reasons
- a runnable small PoC for every candidate
- one feasibility number or verdict per PoC

Output:

- `methods/Qx/qx_method_candidates.md`
- `methods/Qx/poc/*`

## Stage 5: Foundation

Goal: create assumptions, symbol table, terminology, and model contract.

Output:

- `planning/model_contract.md`
- `planning/model_assumptions.md`
- `planning/symbol_table.md`

## Stage 6: Subproblem Loop

Goal: for each Qx, implement the chosen method, run experiments, review code, and analyze results.

Output:

- `code/Qx/`
- `code/Qx/reviews/qx_python_review.md`
- `results/Qx/experiments/roundN/run_summary.json`
- `results/Qx/reports/qx_final_result_analysis.md`
- figures and tables

## Stage 7: Robustness

Goal: test sensitivity, uncertainty, baseline comparison, and failure boundaries.

Output:

- `robustness/Qx/qx_robustness_report.md`

## Stage 8: Solution Package

Goal: build a writer-facing package and freeze every paper number.

Output:

- `results/Qx/reports/qx_solution_package_for_writer.md`
- `results/Qx/reports/frozen_numbers.json`

Use `scripts/freeze_numbers.py`.

## Stage 9: LaTeX Writing

Goal: write the final paper directly in LaTeX.

Authoritative files:

- `paper/main.tex`
- `paper/sections/*.tex`

Markdown may exist only as package/audit material.

## Stage 10: Final Review

Goal: compile, audit, and decide submission readiness.

Output:

- `paper/compile_report.json`
- `audits/consistency_audit.md`
- `audits/completeness_audit.md`
- `audits/quality_audit.md`

Use `scripts/render_latex.py`, `scripts/audit_traceability.py`, and `scripts/check_gate.py`.
