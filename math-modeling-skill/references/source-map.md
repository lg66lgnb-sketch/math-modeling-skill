# Source Map

This skill is a source-backed rewrite. It borrows proven mechanisms from four reference repositories while avoiding direct folder-level merging.

## Reference Repositories

| Source | Local path | Commit inspected | License status observed |
|---|---|---:|---|
| https://github.com/XiaoMaColtAI/math-modeling-skill | optional local research clone: `source-repos/XiaoMaColtAI-math-modeling-skill` | `89ff86680da0f2262fc67d21a4c98cb3aa218767` | README says MIT |
| https://github.com/xuec699-sudo/math-modeling-skills | optional local research clone: `source-repos/xuec699-sudo-math-modeling-skills` | `ae7da69a9619c7f64cab3f910982636b244460e7` | README says MIT |
| https://github.com/zhnnky329/MathModeling-skills | optional local research clone: `source-repos/zhnnky329-MathModeling-skills` | `1762e5ba85c94b41e3b4cd664ccf6dac4f6e218c` | MIT LICENSE present |
| https://github.com/handsomeZR-netizen/mathmodel-skill | optional local research clone: `source-repos/handsomeZR-netizen-mathmodel-skill` | `b1584e6aa3f05141abf0143575e02005f14bd2ef` | README says MIT |

## What Was Absorbed

| Area | Primary source influence | Decision |
|---|---|---|
| Virtual roles | XiaoMaColtAI | Rewritten as one internal three-role protocol, not three separate subskills. |
| Algorithm library | XiaoMaColtAI and xuec699-sudo | Kept as a lightweight routing index. Do not load encyclopedia text by default. |
| G1-G6 gates | xuec699-sudo and zhnnky329 | Rewritten into `qa-gates.md` with portable paths. |
| PoC hard gate | zhnnky329 | Kept. Every candidate needs a small real-data PoC and feasibility number. |
| Frozen numbers | zhnnky329 | Kept as `frozen_numbers.json` and script support. |
| Three-auditor final gate | zhnnky329 | Kept as consistency, completeness, and quality/judge audits. |
| Numbered Q&A | handsomeZR | Kept as the default user interaction protocol. |
| 10-stage workflow | handsomeZR | Kept, but aligned to G1-G6 and LaTeX-native output. |
| Competition packs | handsomeZR | Kept as `competitions/cumcm` and `competitions/mcm`, with no default competition. |

## What Was Not Copied Directly

- No direct merge of all reference files.
- No hard-coded `CUMCM_Workspace` paths.
- No garbled or duplicated historical sections from long `SKILL.md` files.
- No one-button paper generator promise.
- No default CUMCM or MCM/ICM bias.
- No Markdown-to-paper authority path; LaTeX is authoritative.

## Maintenance Rule

When adding a workflow rule from a reference repo, update this file with:

1. source repo and source file,
2. whether the content was copied, adapted, or rewritten,
3. why it belongs in this skill,
4. any license or attribution requirement.
