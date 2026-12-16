# Add Reviewers After the Package Stabilizes

New packages omit reviewers because early workflows and preferences provide no stable standards. Once both stabilize and the user requests 加审核员, follow these steps.

1. Read the constitution, `preferences.md`, `decisions.md` and recent deliveries. Recommend only essential roles from the parent's `reviewer_library/` based on actual failure patterns. Explain why each is needed. The user chooses. Each role adds one independent agent per delivery.
2. Create `reviewers/` and copy `00_review_protocol.md` and the selected cards.
3. In the constitution replace Self-check with Review following `reviewers/00_review_protocol.md` in the selected order. Insert Review before delivery in Scenario Workflow, specifying reviewers and whether to read the full text or sample frames.
4. Tailor each checklist and its acceptance criteria to this package using `preferences.md`, `decisions.md` and previous user rejections. Remove irrelevant checks and make every criterion objectively testable.
5. Run `python3 tools/record_changes.py "加审核员：<角色>"`. Tell the user which roles were added and approximately how many additional agents each delivery requires.
