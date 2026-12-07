# CPS Theory

**一套让 AI Agent 稳定干活的工作框架。** 一个好大厨，配上足够的工具，再用一套自己喜欢的菜谱，就能稳定做出想要的菜。

- **C · Core AI Agent**：用能拿到的最好的大模型来当核心，统筹、审美、把关都归它
- **P · Plus for Agent**：只给 Agent 做加法：三方接口、命令行工具集中放进武器库，所有项目共用
- **S · Split for Purpose**：按用途拆开：工程包只记「菜是怎么做的」，做出来的菜放输出包，端上桌的放发布包

完整法则见 [00_CPS法则.md](00_CPS法则.md)。介绍网站：<https://cps.page.sh.cn>

## 开始

适用于 Claude Code、Codex、Cursor 等任何能读写本机文件、能跑命令的 Agent。

**方式一：让 Agent 自己搭（推荐）**

把 [PROMPT.md](PROMPT.md) 全文贴给你的 Agent。它会把这个仓库 clone 成你的**母包**，问你三个问题，再生成你的第一个**工程包**。

**方式二：手动**

```bash
git clone https://github.com/georgecai904/cps_theory.git ~/CPS/cps-theory
cd ~/CPS/cps-theory
python3 工具/创建工程包.py coffee-video --产出 "每周 3 条咖啡探店短视频"
```

然后在 `~/CPS/coffee-video/` 里打开你的 Agent，对它说「按宪法把场景工作流补全」。

## 仓库里有什么

```
cps-theory/                 ← clone 下来就是你的母包
├─ AGENTS.md / CLAUDE.md    母包宪法（Agent 每次开工自动读）
├─ PROMPT.md                框架提示词：贴给 Agent 一键搭建
├─ 00_CPS法则.md            理论
├─ 00_术语表.md             标准说法
├─ 00_使用说明.md           创建、日常、回流、加武器、加审核、升级
├─ 模板/                    CPS Theory 模板：每个工程包都从这里复制
│  ├─ 宪法.md  偏好.md  结论.md  gitignore
│  └─ 工具/  paths.py（输出包 / 发布包路径）  回流.py（学到的东西写回并提交）
├─ 场景库/                  工作流起点：通用、调研报告、内容生产
├─ 角色库/                  审核员（工程包稳定后才加）
├─ 武器库/                  三方接口和 CLI：清单、能力卡模板、keys.py
└─ 工具/创建工程包.py        从模板生成工程包
```

生成的东西放在哪：

| 包 | 位置 | 放什么 | 进 git |
|---|---|---|---|
| 母包 | `~/CPS/cps-theory/` | 法则、模板、武器库 | 进 |
| 工程包 | `~/CPS/<名称>/` | 宪法、偏好、结论、脚本 | 进 |
| 输出包 | `~/Desktop/cps_输出包/<名称>/` | 素材、过程文件、成品 | 不进 |
| 发布包 | `~/Desktop/cps_发布包/<名称>/` | 等你动手处理的最终交付 | 不进 |

## 跟着更新

点右上角 **Watch → Custom → Releases** 订阅新版本。更新母包：

```bash
cd ~/CPS/cps-theory && git pull
```

你自己改过的文件 git 会帮你合并；已经生成的工程包不会被自动改动，想用新模板就让 Agent 对照着升级。

## English

CPS Theory is a working framework for AI agents: **C**ore AI Agent (the best model you can get orchestrates and judges), **P**lus for Agent (tools and APIs live in one shared armory), **S**plit for Purpose (projects keep only workflows and preferences; outputs live elsewhere). Paste [PROMPT.md](PROMPT.md) into Claude Code, Codex or any coding agent to bootstrap. Docs are in Chinese.

## 许可

[MIT](LICENSE)
