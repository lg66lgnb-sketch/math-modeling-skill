# AGENTS.md - math-modeling-skill

This is the Codex project-level companion for `SKILL.md`. Treat `SKILL.md` as the source of truth and use this file only for Codex-specific operating conventions.

## Start Protocol

When the user asks to start a modeling contest workflow:

1. Read `SKILL.md`.
2. Ask numbered kickoff questions from `references/questioning-protocol.md`.
3. Initialize workspace state with `scripts/init_workspace.py` or equivalent file operations.
4. Load `competitions/cumcm/` only after the user chooses CUMCM, or `competitions/mcm/` only after the user chooses MCM/ICM.

Never assume CUMCM or MCM/ICM by default.

## Codex Interaction Style

Use this format for decisions:

```text
【需要你选择: <title>】

1) <option> - <effect>
2) <option> - <effect>
3) 尚未确定 - 先做通用准备

回复数字或直接说明你的偏好。
```

After a decision, write it to `state/decision_log.json` and proceed. Do not ask for confirmation unless the choice would invalidate prior work.

## Paths

- Skill files live under the skill installation directory.
- User contest artifacts live under the current working directory.
- State lives at `state/decision_log.json`, unless `MATH_MODELING_STATE_DIR` is set.
- Final paper authority is `paper/main.tex` plus `paper/sections/*.tex`.
- Markdown is allowed for `results/Qx/reports/*solution_package*.md` and audits.

## Guardrails

- No paper numbers before `frozen_numbers.json`.
- No code before candidate method PoCs exist.
- No final assembly before all three audits pass.
- Raw data under `workspace/data_raw/` is read-only by convention.
