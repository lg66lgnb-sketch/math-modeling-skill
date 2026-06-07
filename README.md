# Math Modeling Skill

面向 **CUMCM 国赛** 与 **MCM/ICM 美赛** 的 Codex skill：全程编号问答式，Python-first 求解，LaTeX-native 论文写作，并用 PoC、baseline、frozen numbers 与三层审计减少建模竞赛里的流程漂移。

## What It Does

- 国赛和美赛同等优先，启动时必须选择竞赛或进入通用准备。
- 默认支持 solo 用户 + agents，也可以服务三人队伍。
- 内部保留虚拟三角色：建模手、编程手、论文手。
- 用 G1-G6 硬门控约束流程：题目解析、方法 PoC、代码审查、结果冻结、LaTeX 章节、三层终审。
- 最终论文权威源是 LaTeX，Markdown 只用于材料包、审计记录和 diff-friendly notes。

## Install

Clone this repository, then copy the skill folder into your Codex skills directory:

```bash
git clone https://github.com/lg66lgnb-sketch/math-modeling-skill.git
mkdir -p ~/.codex/skills
cp -R math-modeling-skill/math-modeling-skill ~/.codex/skills/math-modeling-skill
```

Restart Codex if needed. Then say:

```text
Use $math-modeling-skill to start a CUMCM or MCM/ICM modeling contest workflow.
```

## Repository Layout

```text
math-modeling-skill/
├── SKILL.md
├── AGENTS.md
├── agents/openai.yaml
├── references/
├── competitions/
├── templates/
└── scripts/
```

The top-level repo files (`README.md`, `LICENSE`, `NOTICE.md`) are for open-source distribution. The actual installable skill is the `math-modeling-skill/` directory.

## Core Workflow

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

Quality gates:

- G1: problem parsed and classified
- G2: every candidate method has a small PoC and feasibility number
- G3: code reviewed with concrete checks
- G4: numerical claims frozen into `frozen_numbers.json`
- G5: LaTeX sections trace to frozen results and existing figures
- G6: consistency, completeness, and quality audits all pass

## Helper Scripts

Run scripts with `python3`:

```bash
python3 math-modeling-skill/scripts/init_workspace.py --workspace ./contest
python3 math-modeling-skill/scripts/check_gate.py --workspace ./contest --gate all
python3 math-modeling-skill/scripts/freeze_numbers.py --workspace ./contest --subquestion Q1 --source results/Q1/experiments/round1/metrics/result.csv
python3 math-modeling-skill/scripts/render_latex.py --workspace ./contest --competition cumcm --no-compile
python3 math-modeling-skill/scripts/audit_traceability.py --workspace ./contest --write
```

## Source-Backed Rewrite

This project is a rewritten fusion of four public math-modeling skill repositories, not a direct folder merge. See `math-modeling-skill/references/source-map.md` and `NOTICE.md` for provenance.

## License

MIT License. See `LICENSE`.
