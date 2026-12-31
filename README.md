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
# 搭建 CPS 母包

在当前文件夹帮我搭好 CPS 母包。CPS 让做过的事，变成下次能直接用的能力：
- **心**：你是总控，理解目标、安排步骤、检查结果
- **器**：能复用的能力封装成武器卡，所有事共用
- **术**：做法留在工程包，结果放到输出包

## 怎么搭
直接做，不用问我。
1. 当前文件夹就是 CPS 根目录。里面已经有 `母包/` 的话，先告诉我要改哪些地方，我同意再改；已有的工程包和武器卡不动
2. 查出我电脑系统桌面的真实路径，在那里建 `输出包/`。Windows 用 PowerShell 运行 `[Environment]::GetFolderPath('Desktop')`（桌面可能在 OneDrive 或别的盘），Mac 是 `~/Desktop`。不要在 CPS 根目录里新建「桌面」文件夹
3. 建下面 5 个文件。`AGENTS.md` 和 `清单.md` 照原文写，不增删、不改写，只把 `<输出包路径>` 换成上一步的完整路径
   - `AGENTS.md`：见「原文一」
   - `母包/AGENTS.md`：见「原文二」
   - `母包/武器库/清单.md`：见「原文三」
   - `CLAUDE.md` 和 `母包/CLAUDE.md`：都只写一行 `@AGENTS.md`，给 Claude Code 读
4. 只建这些，现在不建工程包和武器卡
5. 重新读一遍建好的文件，确认内容和原文一致、输出包真的在系统桌面上。然后告诉我母包和输出包在哪，以及下一步：打开 `母包/`，说「新建工程包：<常做的事>」

===== 原文一：AGENTS.md =====
# CPS

先读 `母包/AGENTS.md`，再读要做的那件事的 `<工程包>/AGENTS.md`。
===== 原文一结束 =====

===== 原文二：母包/AGENTS.md =====
# CPS 母包

所有工程包共用的规则。做法留在工程包，能力封装成武器卡，结果放到输出包。

## 东西放在哪
- `母包/`：本文件和 `武器库/`
- `母包/武器库/<武器卡>/`：一项能力一个文件夹，放 `武器卡.md` 和它的脚本，所有工程包共用
- `<工程包>/`：和母包同级，一件常做的事一个。只放 `AGENTS.md`、`CLAUDE.md`，需要时加 `配置.json` 和 `脚本/`
- `<输出包路径>/<工程包>/<日期_任务名>/`：这一次的全部东西，包括素材、原始数据、截图、日志、试探用的脚本和成品

除非我要求，不建别的文件夹。`母包/` 和 `<工程包>/` 里不放成品、备份、日志和缓存。

## 每次做事
1. 读工程包的 `AGENTS.md`，用到哪张武器卡就先读哪张
2. 在输出包建这一次的任务文件夹，过程文件从一开始就放进去
3. 按步骤做。每一步先看结果对不对，再做下一步
4. 对照「标准」逐条自查，再交付。告诉我成品在哪，哪些没做到、没验证
5. 收尾

## 收尾
1. 做法有变，改工程包里对应的那一步；工具有新坑，改对应的武器卡。只写下次还用得上的，去掉这一次的日期、数字和文件名
2. 要留下的脚本放进工程包的 `脚本/`，先过这四条，过不了就改，改不好就留在输出包并告诉我：
   - 换一天、换一批数据，不改代码也能跑：日期、端口、输出位置都由参数传入或运行时算出
   - 店铺、账号编号、收件人这类固定信息只写在 `配置.json`
   - 代码里没有这一次的数据和结论，它们从数据文件读，或当次重新判断
   - 用到的文件都在这个工程包或武器卡里，不依赖别的文件夹里的脚本和数据；要用外部数据，把位置写进 `配置.json`
3. 用新的参数把留下的脚本再跑一次，跑通才算能用；跑不了就标「未验证」
4. 检查母包和工程包，不该在里面的移到这一次的任务文件夹
5. 告诉我改了哪些文件、为什么

## 新建工程包
我说「新建工程包：<常做的事>」时：
1. 只问会改变做法的问题，一次问完，每个附上你的推荐
2. 在母包同级建 `<工程包>/`。`CLAUDE.md` 只写一行 `@AGENTS.md`；`AGENTS.md` 第一行写 `先读 @../母包/AGENTS.md`，下面只有四节：
   - 目标：做成什么样算完成
   - 步骤：按顺序写，每一步写清做什么、用哪张武器卡或哪个脚本、怎么算做对
   - 标准：交付前逐条检查的要求
   - 武器卡：用到哪几张，在哪一步用
3. 没跑过的步骤标「未验证」。用一个真实任务跑通以后，按实际做法改定
4. 告诉我以后怎么用：打开哪个文件夹，说哪一句话

我的偏好直接写进对应的步骤和标准。母包已有的规则不抄进工程包。

## 新建武器卡
要用外部工具，或者一项能力不止一件事会用到，就做成武器卡。先看 `武器库/清单.md`，有了就不重复建；没有就先提议，我同意再做。
- `武器卡.md` 写清四件事：能做什么、什么时候用、怎么调用、有什么坑。最后写怎么确认它能用
- 几件事都会用到的脚本放在武器卡的文件夹里，工程包直接调用，不复制
- 只写实际跑通的调用方法，没跑过的标「未验证」
- 软件装在哪，写怎么找到它，不写死某台电脑的路径
- 建好或改了卡，同步改 `清单.md`

## 规则
1. 边做边验证，没验证的直接说。取不到的数据写「未取到」和原因，不用 0、旧数据或估计值代替
2. 我提了意见，就改对应的那一步，不在后面追加；前后矛盾的只留新的
3. 一条规则只写在一个地方
4. 密码、API key、cookie 和登录令牌不写进任何文件
5. 花钱、发送、删除之前，先问我
6. 没有权限读写某个文件夹，就停下告诉我怎么授权，不改系统权限，也不换个地方存
===== 原文二结束 =====

===== 原文三：母包/武器库/清单.md =====
# 武器库清单

| 武器卡 | 能做什么 | 什么时候用 |
|---|---|---|
===== 原文三结束 =====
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
