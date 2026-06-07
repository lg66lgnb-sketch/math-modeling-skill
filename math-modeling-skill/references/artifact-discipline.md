# Artifact Discipline

The workflow is artifact-driven. Verbal completion does not count.

## Workspace Layout

```text
project/
├── state/
├── planning/
├── methods/Qx/poc/
├── code/Qx/reviews/
├── results/Qx/experiments/roundN/
├── results/Qx/reports/
├── robustness/Qx/
├── paper/sections/
├── figures/
├── tables/
├── audits/
├── workspace/data_raw/
├── workspace/data_clean/
└── workspace/archived/
```

## Frozen Numbers

Numbers flow:

```text
code/results -> final result analysis -> solution package -> frozen_numbers.json -> LaTeX paper
```

Rules:

- The paper writer reads numbers from `frozen_numbers.json`, not raw scattered files.
- Do not edit `frozen_numbers.json` by hand.
- If code or source results change after freeze, append a reason to `freeze_change_log.md`, rerun the source, and refreeze.

## Required Qx Chain

For each subquestion:

1. method candidates and PoCs
2. implementation code
3. code review
4. experiment outputs and run summary
5. final result analysis
6. robustness report
7. solution package
8. frozen numbers
9. LaTeX section
10. audit pass

## Change Propagation

After changing code, methods, frozen results, or LaTeX:

- search for the changed identifier or value across `methods/`, `code/`, `results/`, `paper/`, and `planning/`
- update dependent files or mark them stale
- rerun the relevant gate check
