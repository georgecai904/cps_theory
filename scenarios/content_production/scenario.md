# 场景：内容生产
角色: 审美 事实核查 红线合规 交付验收
---
For short videos, carousels, podcasts and other content intended for publication.

1. **Intake**. Confirm topic, platform, language, format (video, carousel or audio) and approximate length. Store user assets in output `素材/`.
2. **Audience**. Identify the specific audience and problem. Develop 3 distinct opening hooks and select one.
3. **Script**. Outline the concept, write the copy line by line and align visual beats to dialogue.
4. **Assets**. Prefer real footage. Use generated visuals only where authenticity requires no proof. Label each one.
5. **Produce**. Record narration, set music, compose or lay out the piece to platform specifications such as 1080×1920 portrait.
6. **Self-check**. Sample every shot or page. Ensure text remains visible, correctly encoded and within bounds. Source all numbers and claims.
7. **Deliver**. Create one folder per item via `python3 tools/paths.py --发布 <发布名>`. Include only the finished asset and `copy.txt` with title, body, topics and required publishing switches at the end. Never publish on the user's behalf.
8. **Record lessons**. Run `python3 tools/record_changes.py "<学到了什么>" <本次任务目录>`.

## Scenario Requirements

- Never generate evidence with AI, including before-and-after comparisons, measurements, customer reviews or testimonials.
- Never fabricate first-person product experience.
