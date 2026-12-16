# {{名称}} · Engineering Package

> Generated from the CPS Theory template on {{日期}} for {{场景}}. Read this constitution first at the start of each task, followed by `preferences.md` and `decisions.md`.

## Language

Use English filenames for all new files, including multilingual deliverables. Keep extensions and required IDs intact. Use the current filenames in commands and links.

Write engineering instructions, preferences, findings, workflows, code, comments, and new internal names in English. Preserve exact paths, commands, external identifiers, quotations, and source material. Communicate in the user's language and produce deliverables in the languages requested for each audience.

## Deliverables
{{产出}}

## Working Locations

- **Engineering package**. Keep only documentation and scripts in this Git directory.
- **Output package**. Store inputs under `素材/` in `~/Desktop/cps_输出包/{{名称}}/`. Create a `<YYYYMMDD_任务名>/` directory per task with `python3 tools/paths.py <任务名>`. Keep it out of Git and leave it on the original computer.
- **Publication package**. Immediately place final items requiring user action in `~/Desktop/cps_发布包/{{名称}}/`. Use `python3 tools/paths.py --发布 <发布名>` to create one flat folder per publication containing only the finished asset and `copy.txt`. Leave intermediate files in the task directory.
- Output packages are temporary. Store state needed to resume work in the engineering package.
- Use `tools/paths.py` as the path authority.

## CPS Principles

- **C · Core AI Agent**. The agent coordinates, directs creative work, and checks quality. Any capability, including the agent, may execute tasks.
- **P · Plus for Agent**. All packages share the capability library in `../cps-theory/armory/`. Check `CPS_HOME` if the parent package is elsewhere. Read each capability card before use.
- **S · Split for Purpose**. Keep the engineering package lightweight and focused on workflows and preferences.

## Nonnegotiable Rules

1. Never store plaintext keys or tokens in packages, scripts, logs, or Git. Read them through `_common/keys.py` in the shared capability library.
2. The agent must never delete anything in the output package.
3. Exclude unsourced factual claims from deliverables.
4. Never present generated imagery as real footage or proof of condition, details, or performance.
5. Ask the user before publishing, sending externally, or incurring charges.
6. Keep source assets, finished work, and intermediate files in the output package and out of the engineering package.

## Work Cycle

Intake → Plan → Delegate → Self-check → Deliver → Record lessons

- **Intake**. Read the constitution, preferences, and findings. Restate the goal in one or two sentences. Ask only questions that would change the approach.
- **Plan**. Follow the scenario workflow and create a task directory in the output package.
- **Delegate**. Use shared capabilities and keep intermediate files in the task directory.
- **Self-check**. Meet each step's acceptance criteria before proceeding.
- **Deliver**. Place items requiring user action in the publication package. Leave other finished work in the task directory. Tell the user where to find it.
- **Record lessons**. Add new preferences and pitfalls to `preferences.md` and new findings with sources to `decisions.md`. Run `python3 tools/record_changes.py "<学到了什么>" <本次任务目录>`.
- **Long tasks**. For work expected to exceed 30 minutes, report progress, remaining work, and pending decisions every 30 minutes.

## File Rules

- Keep only the latest version. Use Git history instead of copies such as `_v2`, `_旧版`, or `_备份`.
- Retain only research findings and source links here. Keep intermediate work and raw data in the output package.
- Record each preference with the action, rationale, and date. Replace superseded entries directly.
- Prioritize what the user likes and keep prohibitions to a minimum.
- Use an allowlist in `.gitignore` for text such as Markdown, scripts, and JSON. Exclude images, audio, and video by default.
- Create directories only as needed and leave no empty folders.

## Capabilities Used

None yet.

## Scenario Workflow ({{场景}})
{{工作流}}
