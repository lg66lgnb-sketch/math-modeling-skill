# Numbered Question Protocol

The user should only need to answer numbered questions or short free-text prompts.

## Standard Format

```text
【需要你选择: <decision title>】

1) <option A> - <impact>
2) <option B> - <impact>
3) <option C> - <impact>

回复数字，或直接告诉我你的偏好。
```

Use this for competition choice, problem choice, method route, gate exceptions, model fallback, paper revision scope, and final submission readiness.

## Kickoff Questions

Ask these once at stage 1:

1. Competition:
   - `1) 国赛 CUMCM`
   - `2) 美赛 MCM/ICM`
   - `3) 尚未确定，先做通用准备`
2. Problem letter:
   - CUMCM: A-E or "未公布"
   - MCM/ICM: A-F or "not released"
3. Team:
   - solo + agents
   - team members and strengths
4. Deadline:
   - ISO timestamp, contest end time, or "距现在 X 小时"
5. Problem files:
   - PDF/Word/text path and attachment directory, or "未公布"

Write answers into `state/decision_log.json`. Do not ask the user to edit JSON.

## Decision Rules

- Ask one decision at a time during modeling unless kickoff explicitly benefits from batching.
- Offer "尚未确定" only when generic preparation is genuinely useful.
- If a gate fails, ask the smallest decision that resolves the blocker.
- Do not ask questions answerable from files, data, or existing state.

## State Fields

Record user answers under:

- `competition`
- `problem_meta`
- `team`
- `deadline`
- `inputs`
- `events`
- `current_stage`

Append every major user decision to `events`.
