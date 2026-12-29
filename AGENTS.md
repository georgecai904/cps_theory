# CPS Parent Package

Read this file first on every task. Keep the parent lean. Use `00_glossary.md` for terminology, `00_cps_laws.md` for theory and `00_user_guide.md` for procedures. Write engineering guidance, preferences, findings and code in English. Use the user's language in conversation and the requested language for deliverables. Preserve literal commands, identifiers, quotations and data contracts.

## Directory Guide

- `00_cps_laws.md` defines the principles.
- `00_glossary.md` defines canonical terms. Register new terms before using them.
- `00_user_guide.md` covers creation, daily work, lessons, capabilities, reviewers and upgrades.
- `PROMPT.md` is the starter prompt: paste it into Claude Code in an empty folder to set up CPS as mind, instruments and craft.
- `PROMPT_ADDON.md` adds a document package or a program package to an existing CPS.
- `templates/` provides the constitution, `preferences.md`, `decisions.md`, gitignore and the helpers `tools/paths.py` and `tools/record_changes.py`.
- `scenarios/` holds one `scenario.md` workflow per scenario.
- `reviewer_library/` holds review cards. Omit reviewers until the workflow and preferences stabilize. See `00_add_reviewers.md`.
- `armory/` holds shared APIs and CLIs. Start with `00_index.md`, use `_card_template.md` for new capabilities and retrieve keys through `_common/keys.py`.
- `tools/create_package.py` generates packages from the template.

## Locations

- Parent at `~/CPS/cps-theory/`. Set CPS_HOME to the parent if installed elsewhere.
- Engineering packages alongside it at `~/CPS/<名称>/`.
- Outputs outside Git at `~/Desktop/cps_输出包/<名称>/`. Override with CPS_OUTPUT_ROOT.
- Completed user action items at `~/Desktop/cps_发布包/<名称>/`. Override with CPS_PUBLISH_ROOT. The user removes items after processing.

## Requests

- **创建工程包：X**. Follow 创建工程包 in `00_user_guide.md`. Ask for missing name, output and current process together. Do not repeat questions. Skip reviewers by default. Neither ask about nor preload capabilities. Record only those used.
- **加武器：X / 接入 X**. Follow 加一件武器 in `00_user_guide.md`.
- **加文档包 / 加程序包**. Follow `PROMPT_ADDON.md`.
- **加审核员** inside a package. Follow `reviewer_library/00_add_reviewers.md`.
- **提升**. Copy improved workflows, role cards or templates back to the parent only with the user's approval.

## Maintenance

- Keep only the latest files. Use Git for history. Exclude research intermediates.
- Explicitly mark each capability verified (已验证), awaiting testing (待实测), awaiting integration (待接入) or paused (暂不使用).
- Never store plaintext keys or tokens in the parent, engineering packages, logs or Git.
- After edits commit with `git add -A && git commit -m "<改了什么>"`.
- Update `00_user_guide.md` whenever procedures or usage change.
