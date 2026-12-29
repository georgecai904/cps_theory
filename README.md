<p align="center">
  <img src="images/hero.gif" alt="CPS：Core AI Agent · Plus for Agent · Split for Purpose" width="100%">
</p>

<h1 align="center">CPS Theory</h1>

<p align="center">
  <b>一种使用 AI 的方式，把 AI Agent 的价值发挥到最大</b><br>
  大模型让 AI 会思考，Harness 让 AI 会做事，CPS 让 AI 做过的事情成为可以复用的能力。
</p>

<p align="center">
  <a href="PROMPT.md"><img src="https://img.shields.io/badge/一段提示词-开始搭建-ff6b3d?style=for-the-badge" alt="开始搭建"></a>
  <a href="https://www.cpstheory.com"><img src="https://img.shields.io/badge/介绍网站-cpstheory.com-7b83ff?style=for-the-badge" alt="介绍网站"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-36d399?style=for-the-badge" alt="MIT"></a>
</p>

<p align="center">Claude Code · Codex · Cursor · 任何能读写文件、能跑命令的 Agent</p>

---

## 为什么不直接聊

做网页时，模型可以判断中文乱码可能是编码问题。接入浏览器工具后，Claude Code 能打开页面、检查编码、修改文件，再刷新验证。把这项检查写进工程包，下次做网页就能沿用。

| 层次 | 解决的问题 |
|---|---|
| 智能 · Model | AI 能不能想明白？ |
| 行动 · Harness | AI 能不能做出来，做错后改回来？ |
| 积累 · CPS | 今天验证过的方法，下次能不能直接用？ |

**Harness 把这一步的结果带回下一次判断，CPS 把这一次的经验带到下一次工作。**

## [CPS 法则](00_cps_laws.md) · 理解 v2.5

- **C · Core AI Agent**：我们以 Claude Code 为核心，看重它的 Harness（智能体运行机制）。模型判断下一步，Harness 加载宪法、调用工具和技能、把子任务交给子 Agent，再带回结果，模型据此修正或交付
- **P · Plus for Agent**：只给 Agent 做加法，三方接口、命令行工具集中放进武器库，所有项目共用
- **S · Split for Purpose**：按用途拆开，工程包只记「菜是怎么做的」，做出来的菜放输出包，端上桌的放发布包

## 一段提示词，搭起你的 CPS

新建一个空文件夹，在里面打开 Claude Code，粘贴：

```markdown
# 搭建 CPS

在当前文件夹帮我搭建 CPS：让做过的事，变成下次能直接用的能力。

## 结构
- `母包/`：共用规则 `AGENTS.md` 和 `武器库/`
- `母包/武器库/<武器包>/`：一个工具加一张用法卡，所有工程包共用
- `<工程包>/`：和母包同级，一件常做的事建一个。`AGENTS.md` 第一行写 `先读 @../母包/AGENTS.md`，下面只记步骤、标准和偏好
- 每个 `AGENTS.md` 旁边放一个 `CLAUDE.md`，只写一行 `@AGENTS.md`，给 Claude Code 读
- `桌面/输出包/<工程包>/`：素材和成品都放这里

## 规则（写进母包）
1. 边做边验证，没验证的直接说
2. 做完写回经验：做法写进工程包，工具的坑写进用法卡
3. 密码和 API key 不写进任何文件

## 开始
每次只问我一个问题，并附上你的推荐：
1. 我最常重复做什么？据此建第一个工程包
2. 哪一步缺工具？你来提议，我同意后建第一个武器包

最后用一个真实任务跑通，再告诉我以后怎么用（做事时打开对应的工程包文件夹）。
```

- 第一次选一件不需要账号的小事，比如整理周报
- 不知道怎么答，就说「用你推荐的」
- 密码和 API key 也不要发到对话里

想要带模板、场景库和审核员的完整骨架，clone 这个仓库：

<p align="center"><img src="images/demo.jpg" alt="clone 母包、创建工程包" width="100%"></p>

```bash
git clone https://github.com/georgecai904/cps_theory.git ~/CPS/cps-theory
cd ~/CPS/cps-theory && python3 tools/create_package.py coffee-video --产出 "每周 3 条咖啡探店短视频" --场景 content_production
```

然后在 `~/CPS/coffee-video/` 里打开你的 Agent，说「按宪法把场景工作流补全」。

## 三个包，同一个名字

<p align="center"><img src="images/packages.jpg" alt="工程包、输出包、发布包" width="100%"></p>

工程包只放文档和脚本，进 git，越用越准；输出包放素材和过程，用过即弃；发布包放等你动手处理的最终交付。

## 从哪个包打开

| | 文档包 | 工程包 | 程序包 |
|---|---|---|---|
| 装什么 | 想法、调研、决策 | 稳定的流程（SOP） | 数据和页面 |
| 什么时候建 | 开始探索时 | 基础流程跑通后 | 需要存数据、有页面可看时 |
| 什么时候打开 | 调研、调整系统、设计工作流 | 平时稳定执行 | 看数据；Agent 通过 MCP 调用 |

三个包都围着一个 SOP 转，以做自媒体为例：

| 内容发布 SOP | 在哪个包 | 做什么 |
|---|---|---|
| **执行 SOP**：每次更新都照着做 | 工程包 | 选题、写稿、做封面、排版、发布，每次步骤和标准一样 |
| **想清楚 SOP 怎么做** | 文档包 | 调研读者关心什么、同行怎么做，定下账号定位、选题标准和文风，再写进工程包 |
| **承载 SOP 的数据并汇报** | 程序包 | 存下每篇内容的选题、发布时间和数据；看板汇报更新进度、哪类选题受欢迎、哪篇涨粉多 |
| **改进 SOP** | 回到文档包 | 看板显示某类选题没人看，就回来查原因、调整方向，再改工程包 |

数据平台按大场景切分，不混成一个大系统。同一篇内容，内容平台看多少人读、涨了多少粉，财务平台看制作花了多少、带来多少收入；问「哪类选题值得多做」，AI 通过 MCP 从两边取数，算完给建议，人来拍板。

这个仓库带工程包的模板，文档包和程序包按你的需要自己建。

## 一个循环

<p align="center"><img src="images/loop.jpg" alt="接单 → 规划 → 派工 → 自查 → 交付 → 回流" width="100%"></p>

每次交付后**回流**：只把新偏好、新结论、新坑写回工程包，提交 git。跑稳的步骤做成脚本，还需要判断的做成技能（skill）；绝不能碰的红线交给钩子（hook）自动检查。Claude Code 的自动记忆只留在一台电脑上，写进工程包的经验才会跟着 git 走到每台设备。下一次开工，Agent 就带着这些经验。

## 长大以后

<p align="center"><img src="images/kitchen.jpg" alt="共用的后厨" width="100%"></p>

这个仓库只给满足法则的最小骨架。用久了，母包会长出自己的后厨：场景库、角色库、武器库，还有你自己的共享库，所有工程包共用。**武器不预装，用到才加。**

## 仓库里有什么

```
cps-theory/                 ← clone 下来就是你的母包
├─ AGENTS.md / CLAUDE.md    母包宪法（Agent 每次开工自动读）
├─ PROMPT.md                一段提示词：在空文件夹里贴给 Claude Code
├─ 00_cps_laws.md            理论
├─ 00_glossary.md             标准说法
├─ 00_user_guide.md           创建、日常、回流、加武器、加审核、升级
├─ templates/               CPS Theory 模板：每个工程包都从这里复制
│  ├─ constitution.md  preferences.md  decisions.md  gitignore
│  └─ tools/  paths.py（输出包 / 发布包路径）  record_changes.py（学到的东西写回并提交）
├─ scenarios/                  工作流起点：通用、调研报告、内容生产
├─ reviewer_library/                  审核员（工程包稳定后才加）
├─ armory/                  三方接口和 CLI：清单、能力卡模板、keys.py
└─ tools/create_package.py        从模板生成工程包
```

全部只用 Python 标准库，macOS、Linux、Windows 都能跑。

## 跟着更新

点右上角 **Star** 收藏，**Watch → Custom → Releases** 订阅新版本，**Fork** 一份改成你自己的母包。更新：

```bash
cd ~/CPS/cps-theory && git pull
```

你自己改过的文件 git 会帮你合并；已经生成的工程包不会被自动改动，想用新模板就让 Agent 对照着升级。

## English

The model reasons. The harness turns decisions into actions and brings back feedback. CPS saves verified methods so the next project can reuse them.

CPS Theory is a way of working with AI agents to get the most value from them. It is not a template or a skill. It has three parts: **C**ore AI Agent (we use Claude Code because its harness lets the model act, inspect results and correct mistakes), **P**lus for Agent (tools and APIs live in one shared armory), **S**plit for Purpose (projects keep only workflows and preferences; outputs live elsewhere). Claude Code supplies the mechanisms for remembering (CLAUDE.md, auto memory, skills and hooks). CPS decides what is worth keeping, where it lives and how it travels across devices through Git. Ideas and research start in a document package, stable workflows run from a project package, and data and dashboards live in program packages, one per major business area, which the agent reaches through MCP. All three revolve around one SOP. Take a content creator: the project package runs the publishing SOP the same way every time (pick a topic, write, design the cover, lay out, publish). The document package is where you research your readers and peers and settle positioning, topic criteria and voice. The program package stores the data each piece produces and reports it on a dashboard: what is scheduled, which topics land, which posts bring followers. When the dashboard shows a type of topic falling flat, you go back to the document package, rethink it, then update the project package. To start, open Claude Code in an empty folder and paste [PROMPT.md](PROMPT.md), a short structured prompt. Docs are in Chinese.

## 许可

[MIT](LICENSE)
