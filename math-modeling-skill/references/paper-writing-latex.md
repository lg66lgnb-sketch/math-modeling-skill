# LaTeX-Native Paper Writing

LaTeX is the authoritative paper source.

## Authority

- `paper/main.tex` and `paper/sections/*.tex` are the final source.
- Markdown is allowed for solution packages and audits only.
- Do not convert Markdown into the final paper unless the user explicitly asks for a one-off migration.

## CUMCM Structure

Typical sections:

1. 摘要
2. 问题重述
3. 问题分析
4. 模型假设
5. 符号说明
6. 模型建立与求解
7. 灵敏度分析
8. 模型评价与推广
9. 参考文献
10. 附录

Use Chinese prose, three-line tables, and `xelatex`.

## MCM/ICM Structure

Typical sections:

1. Summary
2. Introduction and Restatement
3. Assumptions and Notation
4. Model Development
5. Results
6. Sensitivity and Robustness
7. Strengths and Limitations
8. Conclusion
9. References
10. Appendix

Use English prose, concise communication, and `pdflatex` or `latexmk`.

## Writing Rules

- Write from solution packages and frozen numbers.
- Every figure must support a claim.
- Every numerical claim needs provenance.
- Separate observation from implication.
- State limitations honestly.
- Do not add references that have not been verified.

## Compile Checklist

Before final submission:

- compile at least twice
- no fatal errors
- no undefined references
- no missing figures
- PDF opens normally
- figure/table numbering matches text
- page limits match competition rules
- audit layer is passed
