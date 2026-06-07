# Quality Gates

Gates are hard checkpoints. A stage may have artifacts, but downstream work is dirty until its gate passes.

## G1: Problem Parsed

Pass criteria:

- `planning/problem_parse.json` exists.
- `planning/problem_classification.json` exists.
- Every subquestion has input, output, constraints, expected deliverable, and dependencies.

Fail fallback: return to problem analysis.

## G2: Method Validated

Pass criteria:

- `methods/Qx/qx_method_candidates.md` exists for every active Qx.
- Each Qx has 2-4 candidate methods.
- Each Qx has a baseline.
- Every candidate has a PoC under `methods/Qx/poc/`.
- Every PoC is small, runnable, and records a feasibility number or failure verdict.

Fail fallback: return to method selection. Do not generate main code.

## G3: Code Reviewed

Pass criteria:

- Code exists under `code/Qx/`.
- `code/Qx/reviews/qx_python_review.md` exists.
- The review contains at least five concrete checks.
- Experiments produced `results/Qx/experiments/roundN/run_summary.json`.

Fail fallback: review or repair code before result claims.

## G4: Results Frozen

Pass criteria:

- `results/Qx/reports/qx_final_result_analysis.md` exists.
- `results/Qx/reports/qx_solution_package_for_writer.md` exists.
- `results/Qx/reports/frozen_numbers.json` exists.
- Frozen numbers are newer than referenced code/result sources.

Fail fallback: thaw, repair source, rerun, and refreeze. Never edit `frozen_numbers.json` by hand.

## G5: Paper Section Ready

Pass criteria:

- `paper/main.tex` or `paper/sections/*.tex` exists.
- Numerical claims in LaTeX are present in `frozen_numbers.json` or explicitly marked as non-result numbers.
- Figures referenced by `\includegraphics` exist.
- Every table/figure supports a stated claim.

Fail fallback: return to solution package, figure generation, or LaTeX writing.

## G6: Audit Layer Passed

Pass criteria:

- `audits/consistency_audit.md` contains `PASSED`.
- `audits/completeness_audit.md` contains `PASSED`.
- `audits/quality_audit.md` contains `PASSED`.

Fail fallback: fix the failed auditor's blockers. Passing one audit never implies the others pass.
