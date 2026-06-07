# Audit Protocol

Final approval requires three independent audits.

## Consistency Audit

Checks:

- paper numbers match `frozen_numbers.json`
- figure paths exist
- symbols match `planning/symbol_table.md`
- method descriptions match final method explanations

Output: `audits/consistency_audit.md`

## Completeness Audit

Checks:

- every Qx has method candidates, PoCs, code review, final result analysis, robustness report, solution package, and frozen numbers
- every required paper section exists
- references and appendices are present when required

Output: `audits/completeness_audit.md`

## Quality/Judge Audit

Checks:

- answers all original subquestions
- baseline and robustness support superiority claims
- writing is clear and not inflated
- limitations are visible
- final paper would be understandable to a contest judge

Output: `audits/quality_audit.md`

## Verdict Format

Each audit file must start with one of:

- `PASSED`
- `FAILED`
- `PASSED_WITH_WARNINGS`

G6 accepts only `PASSED` for all three audits unless the user explicitly chooses a risky submission override.
