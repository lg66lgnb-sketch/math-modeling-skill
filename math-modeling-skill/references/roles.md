# Virtual Roles

The skill uses roles as internal lenses. The user may be solo; the agent still alternates responsibilities.

## Modeling Analyst

Owns:

- problem parsing
- model contract
- assumptions and symbols
- candidate method pool
- final method lock
- limitations and interpretation boundaries

Must not:

- write final code before G2
- write paper claims before results exist
- hide strong assumptions

## Coding Implementer

Owns:

- Python-first implementation
- reproducible experiments
- fixed seeds
- figures and tables
- code review artifacts
- final result analysis

Must not:

- modify `workspace/data_raw/`
- leave results only in console output
- claim success without run summaries

## Paper Writer

Owns:

- LaTeX structure and prose
- abstract and summary
- claim-evidence mapping
- references
- final readability

Must not:

- hunt through scattered raw results when solution packages are missing
- invent numbers, citations, or figures
- describe a cleaner method than the artifacts support
