<h1 align="center">CPS Theory</h1>

<p align="center">
  <b>一个让你在 AI 时代持续沉淀的顶级思维</b><br>
  借万物之智，用天下之器，成自己之术。<br>
  CPS 是一种使用 AI 的方式，是思维，不是模板，也不是 skill。
</p>

<p align="center">
  <a href="PROMPT.md"><img src="https://img.shields.io/badge/一段提示词-开始搭建-ff6b3d?style=for-the-badge" alt="开始搭建"></a>
  <a href="https://www.cpstheory.com"><img src="https://img.shields.io/badge/介绍网站-cpstheory.com-7b83ff?style=for-the-badge" alt="介绍网站"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-36d399?style=for-the-badge" alt="MIT"></a>
</p>

<p align="center">Claude Code · Codex · Cursor · 任何能读写文件、能跑命令的 Agent</p>

---

最聪明的模型，人人能用；好用的工具，人人能装。只有术出自你做过的事，别人拿不走。AI 会越来越强，CPS 要让你跟着它一起变强。

## 心、器、术
| | 是什么 | 动作 | 追求 | 缺了它 |
|---|---|---|---|---|
| **C · Core · 心** | 让最好的大模型和最好的 Harness 做总控、总调度 | 合 | 强 | 有器无主，工具越多越乱 |
| **P · Plus · 器** | 封装一切可以复用的能力为武器卡，供总控使用 | 加 | 多 | 有心无力，想得到做不到 |
| **S · Split · 术** | 把 SOP 抽象拆出来，把结果拆出去 | 拆 | 精 | 事过无痕，永远从头开始 |

### C · Core · 心：最强的能力，放在影响全局的位置
- **常见做法**：同时用好几个 AI，自己在中间复制粘贴、传话、挑结果。总控其实是你自己，AI 再强也只管得到一小段。
- **换成 CPS**：选最好的大模型和最好的 Harness，把全局交给它。大模型是总控，管判断：理解目标，决定怎么做，检查结果。Harness 是总调度，管行动：用什么工具，派给哪个 AI，把结果收回来。
- 其他 AI 照样用，由它来调度。最好的会更替，位置不变；今天我们选 Claude Code。

### P · Plus · 器：封装一切可以复用的能力
- **常见做法**：结果不满意，就把提示词越写越长，把每一步都规定死。它最多做到你想得到的程度。
- **换成 CPS**：少给限制，给总控做加法。凡是能复用的能力，工具也好，做成的方法也好，都封装成武器卡，供总控使用。
- 一张武器卡写清四件事：能做什么、什么时候用、怎么调用、有什么坑。封装以后，总控看得懂、调得动、用得稳。加一张，所有的事都能用。

### S · Split · 术：留下做法，放走结果
- **常见做法**：成品拿走，对话关掉，做法也跟着没了，下次从头再来。
- **换成 CPS**：做完一件事，拆两次。
  - **把 SOP 抽象出来**，留给下一次。去掉只属于这一次的，剩下的才是 SOP：「这周先写销售涨了 12%」抽象成「先写最重要的结果，再写原因」。
  - **把结果拆出去**，另外存放。结果不混在里面，SOP 才又小又清楚。
- 每次做完问两句：哪些下次还用得上？哪些到此为止？用一次，改一次，越用越精。

## 合起来，是道
> **心御器，器成事，事生术，术归心。**

- 心不靠术，每次都要重新摸索；术不靠心，会变成死规矩；器不靠心和术，只是一堆工具。
- 心会更替，器会增加，术会精进，道不变。三者这样转下去的规律，就是 CPS。

比如写周报。你只说「写这周的周报」，总控判断这周该突出什么，调度查数据、做图表、发邮件的武器卡，检查后交付。「先讲结果、只写三件事、不要客套话」是 SOP，留下；这周那份周报是结果，发出去，归档。下周还是同一句话，写得更好。再加一张配音卡，就能多一段语音播报。

完整的法则见 [00_cps_laws.md](00_cps_laws.md)，理解 v3.0。

## 从搭好母包开始

新建一个空文件夹，在里面打开 Claude Code，粘贴。这只是一种做法，可以按自己的方式改。

```markdown
# 搭建 CPS

在当前文件夹帮我建好 CPS 母包：让做过的事，变成下次能直接用的能力。

## 结构
- `母包/`：共用规则 `AGENTS.md` 和 `武器库/`
- `母包/武器库/<武器卡>/`：一项能力一张武器卡，写清能做什么、什么时候用、怎么调用、有什么坑，所有工程包共用；用到才加
- `<工程包>/`：和母包同级，一件常做的事建一个。`AGENTS.md` 第一行写 `先读 @../母包/AGENTS.md`，下面只记这件事的 SOP：步骤、标准、用哪些武器卡；我的偏好直接写进对应的步骤和标准
- 每个 `AGENTS.md` 旁边放一个 `CLAUDE.md`，只写一行 `@AGENTS.md`，给 Claude Code 读
- `输出包/<工程包>/`：素材和成品都放这里，不混进工程包。`输出包/` 建在我电脑的系统桌面上（Windows、Mac 都是打开电脑看到的那个桌面），不要在当前文件夹或工程包里新建「桌面」文件夹。先查出桌面的真实路径（Windows 的桌面可能在 OneDrive 里），把完整路径写进 `母包/AGENTS.md`，以后都用它

## 规则（写进母包）
1. 边做边验证，没验证的直接说
2. 做完写回经验：做法写进工程包，工具的坑写进武器卡。只写下次还用得上的，去掉这一次的日期、数字和文件名
3. 我提了意见，就改对应的那一步，不在后面追加；前后矛盾的只留新的
4. 密码和 API key 不写进任何文件
5. 花钱、发送、删除之前，先问我

## 开始
直接建好母包，不用问我。把上面的结构和规则都写进 `母包/AGENTS.md`，以后照着它建工程包和武器卡；现在先不建。

建好后告诉我母包在哪，以及下一步：打开 `母包/`，说「新建工程包：<常做的事>」。
```

- 母包搭好后，打开 `母包/`，说「新建工程包：周报」，就有了第一个工程包
- 密码和 API key 也不要发到对话里

## 我们的一种做法

上面是思维，放到什么事上都成立。下面是我们在工程上的做法，你可以照搬，也可以只取一部分。

想要带模板、场景库和审核员的完整骨架，clone 这个仓库：

<p align="center"><img src="images/demo.jpg" alt="clone 母包、创建工程包" width="100%"></p>

```bash
git clone https://github.com/georgecai904/cps_theory.git ~/CPS/cps-theory
cd ~/CPS/cps-theory && python3 tools/create_package.py coffee-video --产出 "每周 3 条咖啡探店短视频" --场景 content_production
```

然后在 `~/CPS/coffee-video/` 里打开你的 Agent，说「按宪法把场景工作流补全」。

### 三个包，同一个名字

<p align="center"><img src="images/packages.jpg" alt="工程包、输出包、发布包" width="100%"></p>

工程包只放文档和脚本，进 git，越用越准；输出包放素材和过程，用过即弃；发布包放等你动手处理的最终交付。

### 从哪个包打开

| | 文档包 | 工程包 | 程序包 |
|---|---|---|---|
| 装什么 | 想法、调研、决策 | 稳定的流程（SOP） | 数据和页面 |
| 什么时候建 | 开始探索时 | 基础流程跑通后 | 需要存数据、有页面可看时 |
| 什么时候打开 | 调研、调整系统、设计工作流 | 平时稳定执行 | 看数据；Agent 通过 MCP 调用 |

三个包围着同一件事转：在文档包里想清楚怎么做，写进工程包照着做，做完的数据存进程序包；看出问题，再回文档包改做法。

换一件事，还是这三个包：

| 比如 | 文档包：想清楚 | 工程包：照着做 | 程序包：看结果 |
|---|---|---|---|
| **做自媒体** | 读者爱看什么，选题怎么定 | 选题、写稿、排版、发布 | 每篇的阅读和涨粉 |
| **招人** | 要什么样的人，怎么判断 | 筛简历、约面试、写评价 | 每个岗位进行到哪一步 |
| **办活动** | 办给谁，花多少，怎么算成功 | 邀请、布置、签到、回访 | 来了多少人，花了多少钱 |

数据平台按大场景切分，不混成一个大系统：内容、客户、财务各管各的。问「A 和 B，哪个值得多做」，AI 通过 MCP 去几边取数，算完给建议，人来拍板。

这个仓库带工程包的模板；文档包和程序包用[补充提示词](PROMPT_ADDON.md)加，需要哪个加哪个。

### 一个循环

<p align="center"><img src="images/loop.jpg" alt="接单 → 规划 → 派工 → 自查 → 交付 → 回流" width="100%"></p>

每次交付后**回流**：只把新偏好、新结论、新坑写回工程包，提交 git。跑稳的步骤做成脚本，还需要判断的做成技能（skill）；绝不能碰的红线交给钩子（hook）自动检查。Claude Code 的自动记忆只留在一台电脑上，写进工程包的经验才会跟着 git 走到每台设备。下一次开工，Agent 就带着这些经验。

这个仓库只给最小骨架。用久了，母包会长出场景库、角色库、武器库，还有你自己的共享库，所有工程包共用。**武器不预装，用到才加。**

## 仓库里有什么

```
cps-theory/                 ← clone 下来就是你的母包
├─ AGENTS.md / CLAUDE.md    母包宪法（Agent 每次开工自动读）
├─ PROMPT.md                一段提示词：在空文件夹里贴给 Claude Code，直接搭好母包
├─ PROMPT_ADDON.md          补充提示词：给已有的 CPS 加文档包、程序包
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

**Borrow wisdom from all things, use the best instruments, and build a craft of your own.**

CPS is a way of working with AI. It is a way of thinking, not a template or a skill.

- **C, Core: the mind.** Put the best model and the best harness in charge of the whole: the model judges, the harness dispatches tools and other AIs. We use Claude Code today; the best will change, the position will not.
- **P, Plus: the instruments.** Package every reusable capability as a weapon card for the mind to use. Each card says what it does, when to use it, how to call it and what to watch out for.
- **S, Split: the craft.** After each job, split twice: abstract the SOP and keep it, move the result out and let it go. The craft gets sharper with every use.

The mind directs the instruments, the instruments get things done, the work yields craft, and the craft returns to the mind. That cycle is CPS.

To start, open Claude Code in an empty folder and paste [PROMPT.md](PROMPT.md). The packages, templates and scripts in this repository are one engineering approach; change them freely. Already using this structure? [PROMPT_ADDON.md](PROMPT_ADDON.md) adds a document package or a program package. Docs are in Chinese.

## 许可

[MIT](LICENSE)
