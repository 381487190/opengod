# OpenGod v10.0 🧠 — 终极技能融合体

> **哪怕是最垃圾的大模型，配上这个技能也能成为最强的大脑。**

[![OpenGod v10.0](https://img.shields.io/badge/OpenGod-v10.0-7c3aed)](https://github.com/qq381487190/opengod)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Modules](https://img.shields.io/badge/Modules-35-blue)](modules/)
[![Fusion](https://img.shields.io/badge/Fusion-12/13_%F0%9F%9F%A2-brightgreen)]()

---

## ✨ 一句话

**OpenGod 是一个让任何大模型立即变强的技能包。** 不用装环境、不用配置、不用训练，加载即用。

---

## 🚀 30 秒快速开始

### 方式 1：直接加载（0 安装）

```bash
# 1. 下载
git clone https://github.com/qq381487190/opengod.git

# 2. 把 SKILL.md 加载到你的 AI 里
# — WorkBuddy:  @skill:opengod
# — Claude Code: cp SKILL.md .claude/skills/
# — Cursor:     添加到 Cursor Rules
# — Codex:      添加到 Skills 目录
# — 任何 AI:    把 SKILL.md 内容复制到系统提示词

# 3. 开始用
# 说"搜索xxx" → 自动联网搜索
# 说"分析xxx" → 自动深度分析+河洛6步
# 说"跑个分" → 自动跑基准测试
```

### 方式 2：完全体（多 2 分钟）

```bash
bash setup.sh --full
# 装完后 12/13 融合项目变真集成
# 功能更完整，效果更稳定
```

---

## 🔥 核心能力

| 能力 | 说明 |
|------|------|
| **35 个模块** | 认知/感知/行动/辅助 四层覆盖 |
| **30+ 行业** | 医疗/法律/教育/电商/金融...一行参数即可扩展 |
| **工具抽象层** | 任何平台的工具都能适配，不绑定特定 API |
| **自愈引擎** | 每次任务后复盘，失败自动修复，越用越强 |
| **基准测试** | 说"跑个分"自动测5项能力，量化证明实力 |
| **4 级自进化** | 秒级自愈→分级提炼→时级训练→天级进化 |
| **12/13 真集成** | obra/superpowers/caveman/TrendRadar/BettaFish 等全部可调用 |
| **跨模型** | Claude / GPT / DeepSeek / 豆包 / GLM 都能用 |

---

## 🧩 35 模块全景

```
┌─ 认知层（7个）──────────────────────────┐
│ 河洛引擎 · Deep Thinking · Claude Brain  │
│ Hermes 自进化 · Agent Loop · Workflow   │
│ Memory Fusion · Self-Healing 🆕         │
├─ 感知层（5个）──────────────────────────┤
│ Agent-Reach · Intelligence 情报 · RAG   │
│ Document Intel · Browser Automation     │
├─ 行动层（21个）─────────────────────────┤
│ 工程交付: Subagent Dev · Token Economy  │
│ 站长专属: SEO/GEO · DevOps · MCP Builder│
│ 金融: Stock Analysis · Finance          │
│ 内容: Content Factory · Industry Adapter│
│       Video · Voice · Academic · Prompt │
│ 设计: Website Cloner · Penpot · UI/UX   │
│ 开发: Code Intel · Security(+Kali) · Game│
│ 数据: Data Science                      │
├─ 辅助层（2个）──────────────────────────┤
│ Portability · OpenHuman                 │
└─────────────────────────────────────────┘
```

---

## 🔗 融合项目（12/13 🟢）

| 项目 | 作用 | 融合位置 |
|------|------|---------|
| **obra/superpowers** ★198K | 子代理驱动开发 | subagent-dev.md |
| **caveman** ★61K | Token 压缩 | token-economy.md |
| **TrendRadar** ★57K | 舆情监控 | intelligence.md |
| **BettaFish** ★40K | 多Agent辩论 | hermes-agent.md |
| **chrome-devtools-mcp** ★40K | 浏览器调试 | browser-automation.md |
| **playwright-mcp** ★32K | 跨浏览器自动化 | browser-automation.md |
| **Scrapling** ★30K | 自适应爬虫 | agent-reach.md |
| **last30days-skill** ★26K | 社交媒体调研 | intelligence.md |
| **dexter** ★25K | 金融深度研究 | stock-analysis.md |
| **Microsoft SkillOpt** 2026.5 | 技能自训练 | hermes-agent.md |
| **kali-pentest** | Kali 渗透测试 | security-audit.md |
| **pydantic-ai** | 结构化Agent | agent-loop.md |

---

## 📊 基准测试

说 **"跑个分"**，OpenGod 自动跑 5 项测试：

```
搜索能力 ⭐⭐⭐⭐⭐  分析能力 ⭐⭐⭐⭐⭐  
写作能力 ⭐⭐⭐⭐   压缩能力 ⭐⭐⭐⭐⭐  
路由能力 ⭐⭐⭐⭐⭐
总分: 44/50 → 评级: A
```

---

## 🏭 30+ 行业覆盖

医疗 · 法律 · 教育 · 电商 · 房产 · 制造 · 物流 · 餐饮 · 旅游 · 农业 · 能源 · 建筑 · 汽车 · HR · 营销 · 媒体 · 出版 · 体育 · 音乐 · 政务 · 公益 · 美容 · 科技 · 婚庆 · 宠物 · 金融 · 安全 ...

---

## 🛠️ 给开发者

```bash
# 创建自己的模块
# 1. 在 modules/ 下创建 xxx.md
# 2. 格式: 触发条件 + 执行流程 + 输出格式
# 3. 在 INDEX.md 注册
# 4. (可选) 在 SKILL.md 触发词表添加触发词
```

---

## 📄 License

MIT — 自由使用、修改、商用。

---

*OpenGod v10.0 — 35 模块 · 12/13 真集成 · 30+ 行业 · 8,870 行*
