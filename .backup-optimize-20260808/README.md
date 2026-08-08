# OpenGod v12.0 🧠 — AI 智能体增强引擎 · 自进化 · 0-1-2-4-6-8-9-64

> **哪怕是最垃圾的大模型，配上这个技能也能成为最强的大脑。**

[![OpenGod v12.0](https://img.shields.io/badge/OpenGod-v12.0-7c3aed)](https://github.com/381487190/opengod)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Modules](https://img.shields.io/badge/Modules-43-blue)](modules/)
[![Fusion](https://img.shields.io/badge/Fusion-17_%F0%9F%9F%A2-brightgreen)]()
[![Fission](https://img.shields.io/badge/Fission-0--1--2--4--6--8--9--64-orange)]()
[![Self-Evolution](https://img.shields.io/badge/Self--Evolution-7_Layers-success)]()

---

## ✨ 一句话

**OpenGod 是一个 AI 智能体增强引擎（Agent Enhancement Framework）：给任何大模型立即装上"任务调度 + 智商增强"系统。** 不用装环境、不用配置、不用训练，加载即用。v12.0 引入 0-1-2-4-6-8-9-64 递归任务分解架构，复杂任务自动裂变为微型子副本并行执行。

---

## 🚀 30 秒快速开始

### 方式 1：直接加载（0 安装）

```bash
# 1. 下载
git clone https://github.com/381487190/opengod.git

# 2. 把 SKILL.md 加载到你的 AI 里
# — WorkBuddy:  /opengod
# — Claude Code: cp SKILL.md .claude/skills/
# — Cursor:     添加到 Cursor Rules
# — Codex:      添加到 Skills 目录
# — 任何 AI:    把 SKILL.md 内容复制到系统提示词
```

### 方式 2：WorkBuddy（推荐）

```bash
# WorkBuddy 用户直接在对话中输入 /opengod
# 技能自动加载，无需手动操作
```

---

## 🔥 0-1-2-4-6-8-9-64 裂变架构

```
用户输入
  │
  ▼
┌──────────────────────────────────────────────────────────────────┐
│ 0 克制层    ponytail — "值不值得做？"                              │
│ L0闲聊 L1简单查询 L2单步 L3多步 L4复杂 L5超大规模 L6拒绝           │
└──────────────────────────────┬───────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────┐
│ 1 意图引擎    意图识别 + 领域分类 + 历史匹配                        │
└──────────────────────────────┬───────────────────────────────────┘
                               │
            ┌──────────────────┴──────────────────┐
            ▼                                     ▼
┌───────────────────────┐           ┌───────────────────────┐
│ 2-轨1: 模块路由        │           │ 2-轨2: 人格+技能加载     │
│ 43模块→按意图排名选TOP3 │           │ 248 Agent + 41 技能    │
└───────────┬───────────┘           └───────────────────────┘
            │
            ▼
┌──────────────────────────────────────────────────────────────────┐
│ 4 四域裂变    按复杂度拆解，每个副本=微型 OpenGod                   │
│ 单域直行 / 双域并行 / 三域裂变 / 四域全开                         │
│ 裂变深度: min(子系统数/2, 难度/2, 3)，≥3阶段+1深度               │
└──────────────────────────────┬───────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────┐
│ 6 六步执行链    每域内部的标准化执行流程                             │
│ ①态势感知 → ②目标拆解 → ③方案生成 → ④并行执行 → ⑤审查 → ⑥自愈    │
└──────────────────────────────┬───────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────┐
│ 8 八维并行    搜·析·产·码·防·记·绘·交 + 模块+技能+人格+子代理      │
└──────────────────────────────┬───────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────┐
│ 9 质量裁判    6维检查 + 百分制 + 回退 + 自动修复                    │
│ 需求覆盖·质量基准·一致性·安全合规·用户体验·风险预案                │
└──────────────────────────────┬───────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────┐
│ 64 最终聚合    汇聚→去重→交叉验证→仲裁→评分→包装→格式→记忆          │
│ + 进化引擎: 7层自进化·越用越聪明                                   │
└──────────────────────────────────────────────────────────────────┘
```

---

## 🧩 42 模块全景

```
┌─ 认知层（6个）──────────────────────────┐
│ Deep Thinking · Claude Code Brain       │
│ Hermes 自进化 · Agent Loop · Workflow   │
│ Self-Healing 自愈引擎                   │
├─ 感知层（5个）──────────────────────────┤
│ Agent-Reach · Intelligence 情报 · RAG   │
│ Document Intelligence · Memory Fusion   │
├─ 行动层（24个）─────────────────────────┤
│ 工程: Subagent Dev · Token Economy      │
│ 站长: SEO/GEO · DevOps · MCP Builder   │
│ 金融: Stock Analysis · Finance          │
│ 内容: Content Factory · Industry Adapter│
│       Video(v3.0) · Seedance Directing  │
│       Voice · Academic · Novel Writing  │
│       Prompt Reverser                   │
│ 设计: Website Cloner · Penpot · UI/UX   │
│ 开发: Code Intel · Security · Game · Ponytail│
│ 数据: Data Science · Browser Automation │
├─ 保障层（2个🆕）────────────────────────┤
│ Evolution Engine 自进化 · Quality Judge │
├─ 辅助层（4个🆕）───────────────────────┤
│ OpenHuman · Portability                │
│ Agency Agents (248人格)                  │
│ Real Engineering (41技能)                │
│ Knowledge Distillation                  │
└─────────────────────────────────────────┘
```

---

## 🤖 真集成项目（16个 🟢）

| 项目 | 作用 | 模块 | 类型 |
|------|------|------|:--:|
| **obra/superpowers** ★198K | 子代理驱动开发 | subagent-dev | 🟢 |
| **caveman** ★61K | Token 压缩 | token-economy | 🟢 |
| **TrendRadar** ★57K | 舆情监控 | intelligence | 🟢 |
| **BettaFish** ★40K | 多Agent辩论 | hermes-agent | 🟢 |
| **chrome-devtools-mcp** ★40K | 浏览器调试 | browser-automation | 🟢 |
| **playwright-mcp** ★32K | 跨浏览器自动化 | browser-automation | 🟢 |
| **Scrapling** ★30K | 自适应爬虫 | agent-reach | 🟢 |
| **last30days-skill** ★26K | 社交媒体调研 | intelligence | 🟢 |
| **dexter** ★25K | 金融深度研究 | stock-analysis | 🟢 |
| **kali-pentest** | Kali 渗透测试 | security-audit | 🟢 |
| **pydantic-ai** | 结构化Agent | agent-loop | 🟢 |
| **vibe-novel** | 小说创作引擎 | novel-writing (6脚本) | 🟢 |
| **Seedance 2.0** | AI视频导演 | seedance-directing (28技能) | 🟢 |
| **Agency Agents** | 248专业人格 | agency-agents | 🟢 |
| **Real Engineering** | 41实战技能 | real-engineering | 🟢 |
| **Microsoft SkillOpt** | 技能自训练 | hermes-agent | 🟢 |

---

## 📊 压力测试结果

| 测试 | 类型 | 副本 | 评分 | 结论 |
|------|------|:--:|:--:|------|
| 搭建AI漫剧平台 | 工程实战 | 5 | 97/110 | 架构完整 |
| P vs NP | 理论深度 | 5+1深裂变 | 113/115 | **P≠NP** |
| Collatz 猜想 | 数学猜想 | 5 | 112/115 | **82%为真** |

---

## 🎯 一句话学完

| 你想做什么 | 说这句 |
|-----------|--------|
| 🛰️ 搜东西 | "搜/查一下/分析一下 [话题]" |
| 📝 写文章 | "写一篇关于[主题]的文章" |
| 🎬 做视频 | "做视频/漫剧 [剧本]" |
| 📖 写小说 | "写小说/网文 [题材]" |
| 💻 审查代码 | "审查/检查代码 [路径]" |
| 🔒 安全审计 | "安全审计/扫描 [项目]" |
| 🎨 设计UI | "设计/优化 [页面]" |
| 🧪 深度测试 | "跑个分/压力测试" |
| 📈 进化状态 | "学了什么/状态" |

---

## 🛠️ 给开发者

```bash
# 创建自己的模块
# 1. 在 modules/ 下创建 xxx.md
# 2. 格式: 触发条件 + 执行流程 + 输出格式
# 3. 在 INDEX.md 注册
# 4. 在 SKILL.md 触发词表添加触发词

# 进化数据
evolution-data/
├── routing-rules.json    # 自动优化的路由规则
├── skill-combos.json     # 最优技能组合
├── personality-map.json  # 人格-任务匹配表
├── error-patterns.json   # 错误模式库
├── performance.json      # 各模块性能数据
└── evolution-log.md      # 进化日志
```

---

## 📄 License

MIT — 自由使用、修改、商用。Credits:
- [Emily2040/seedance-2.0](https://github.com/Emily2040/seedance-2.0) — Seedance 2.0 Skill OS
- [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) — Agency Agents
- [mattpocock/skills](https://github.com/mattpocock/skills) — Real Engineering Skills

---

*OpenGod v12.0 — 43 模块 · 17 真集成(16🟢+1🟡) · 30+ 行业 · 7 次版本迭代 · 术语现代化，AI 智能体增强引擎*