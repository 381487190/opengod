# OpenGod v10.3 — AI 助手技能框架（诚实修订版）

> 一套**分层的任务调度 + 决策方法论**框架：让宿主 AI 在复杂 / 多步骤任务中更有条理、更少翻车。
>
> **诚实声明（必读）**：OpenGod 是**方法论 + 路由层**，**不提供任何新能力**。它的上限完全等于你的宿主模型 + 已装工具。它**不会**让弱模型变强，但能让强模型在复杂任务中更有序、更可审计。仓库里多数"融合项目"是**方法论借鉴**（学了思路、用宿主原生能力复刻），不是真的装了那个仓库。

[![OpenGod v10.3](https://img.shields.io/badge/OpenGod-v10.3-7c3aed)](https://github.com/381487190/opengod)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Modules](https://img.shields.io/badge/Modules-37-blue)](modules/)
[![Vendor](https://img.shields.io/badge/Vendor-8%20repos%20%C2%B7%201855%20SKILLs-success)](VENDOR.md)
[![Audit](https://img.shields.io/badge/Audit-Passed-brightgreen)](AUDIT.md)

---

## ✨ 它是什么 / 不是什么

**是：**
- 触发词 → 模块路由（搜索 / 分析 / 写文 / 写码 / 做视频…自动走对应流程）
- 错误恢复链（工具失败自动换参数 → 换能力 → 降级）
- 河洛引擎 6 步（复杂决策的强制结构化思考，每步必产出可检查文本）
- 组合场景仲裁（多任务命中时的固定执行序，避免乱序）

**不是：**
- ❌ 不是新模型 / 新能力，不会"让最垃圾的模型变最强大脑"
- ❌ 不绑定特定 API；它适配宿主已有的工具（工具抽象层）
- ❌ 多数"融合项目"是 **🟡 方法论借鉴**（用宿主原生能力复刻思路），默认不是真装了那个仓库

---

## 🔗 集成深度（三档诚实标注）

| 标记 | 含义 |
|------|------|
| 🟢 宿主已装 | 模块引用了**你的宿主环境已提供的**能力（技能 / MCP / 工具）。**opengod 自身不捆绑这些** |
| 🟡 方法论 | 借鉴某开源项目思路，用宿主原生能力复刻，**未安装**该项目 |
| ⚪ 需安装 | 运行 `bash setup.sh` 装上真依赖后，才能从 🟡 变 🟢（依赖仍由宿主/外部提供，非 opengod 携带） |

> ⚠️ **关键澄清**：OpenGod 是**纯 markdown 框架，自身不含任何代码或工具**。
> 下面 🟢 的"可用"是指"**你的宿主（WorkBuddy）已经装好了对应技能**"，opengod 只是把任务路由过去。
> 换一台没装这些技能的宿主，🟢 模块会失效。**所以 🟢 是"宿主依赖型可用"，不是"集成进 opengod"。**

**默认（0 安装）即 🟢 宿主可用** —— 在你自己的 WorkBuddy 上，靠的是宿主**已装的技能 / MCP**：
- `agent-reach` → WebSearch / WebFetch / ima-mcp / lexiang / westock / conversation_search
- `stock-analysis` / `finance` → westock-data / westock-tool / neodata / wb-finance-skill
- `content-factory` / `video-production` / `voice-audio` → agnes-* 系列技能
- `data-science` → 宿主 Python(pandas/numpy) + 可视化组件
- `intelligence` / `rag-knowledge` → ima-mcp / lexiang
- `self-healing` / `hermes-agent` / `memory-fusion` → 宿主记忆系统
- `code-intelligence` / `subagent-dev` / `claude-code-brain` → Grep / Glob / Read / Agent / TeamCreate

> 注：以上"已装"是针对**本机现状**。其中 `lexiang` 在本机 connector 处于 disconnected 状态，因此引用它的模块实际需先连接乐享才能用。详见 [INTEGRATION.md](INTEGRATION.md) 的"本机实测可用性提醒"。

**🟡 方法论（默认即此，不装也能用，走复刻思路）**：obra/superpowers、caveman、TrendRadar、BettaFish、dexter、Scrapling、kali-pentest、pydantic-ai、Microsoft SkillOpt 等 —— 详见 [INTEGRATION.md](INTEGRATION.md) 每模块说明。

**⚪ 需安装**：运行 `bash setup.sh` 装 Scrapling / pydantic-ai / SkillOpt / knowledge-storm，对应模块从 🟡 升级为 🟢。

> 旧版 README 宣称"12/13 真集成""哪怕最垃圾模型也能变最强大脑""融合 Top50 项目"属于夸大/不实，本版已移除。真实情况：**opengod 零可执行文件，所有能力来自宿主**。真实集成度见 **INTEGRATION.md** 与 **AUDIT.md**。

---

## 🚀 快速开始

```bash
# 1. 下载
git clone https://github.com/381487190/opengod.git

# 2. 加载 SKILL.md 到你的 AI（0 安装即可用 🟢 部分）
#    WorkBuddy:  @skill:opengod
#    Claude Code: cp SKILL.md .claude/skills/
#    Cursor:     添加到 Cursor Rules
#    任何 AI:    把 SKILL.md 内容复制到系统提示词

# 3.（可选）安装真依赖，让更多模块从 🟡 变 🟢
bash setup.sh
```

---

## 🧩 37 模块全景（四层）

```
┌─ 认知层 ──────────────────────────────┐
│ 河洛引擎 · Deep Thinking · Claude Brain│
│ Hermes 自进化 · Agent Loop · Workflow  │
│ Memory Fusion · Self-Healing           │
├─ 感知层 ──────────────────────────────┤
│ Agent-Reach · Intelligence · RAG      │
│ Document Intel · Browser Automation    │
├─ 行动层 ──────────────────────────────┤
│ 工程: Subagent Dev · Token Economy     │
│ 站长: SEO/GEO · DevOps · MCP Builder   │
│ 金融: Stock Analysis · Finance         │
│ 内容: Content · Industry · Video · Voice│
│       Academic · Prompt · Data Science │
│ 设计: Website Cloner · Penpot · UI/UX  │
│ 开发: Code Intel · Security · Game     │
│ 蒸馏: Knowledge Distillation           │
├─ 辅助层 ──────────────────────────────┤
│ Portability · OpenHuman                │
└───────────────────────────────────────┘
```

完整清单与触发词见 [modules/INDEX.md](modules/INDEX.md)。

---

## 📦 自带 SKILL 仓库（Vendor）

不再靠你去 `git clone` —— 源码已**真打包进 `vendor/`**，克隆即用：

| 仓库 | 来源 | SKILL 数 | 方向 |
|------|------|----------|------|
| **ECC** | [affaan-m/everything-claude-code](https://github.com/affaan-m/ECC) | 889 | 全领域（开发/设计/研究/商业） |
| **claude-skills** | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 775 | 200+ 领域（C级管理/技术/合规/营销） |
| **gstack** | [garrytan/gstack](https://github.com/garrytan/gstack) | 59 | Agent 工作流自动化 |
| **marketingskills** | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 47 | 营销策略/增长/文案/转化 |
| **skills** | [mattpocock/skills](https://github.com/mattpocock/skills) | 39 | TypeScript/React/Next.js 前端 |
| **claude-mem** | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 20 | 长上下文优化/RAG/记忆管理 |
| **superpowers** | [obra/superpowers](https://github.com/obra/superpowers) | 14 | Agent 设计模式/代码质量 |
| **ponytail** | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 12 | "懒人开发者"方法论（减少 80-94% 代码） |

> 每个仓库保留了原始 LICENSE 与版权声明。另见 [VENDOR.md](VENDOR.md) 中每仓库的细分技能中文说明。

---

## 📑 集成深度矩阵 & 自检报告

- **[INTEGRATION.md](INTEGRATION.md)** —— 每个模块真实可调用的工具链 + 集成深度（🟢/🟡/⚪）。
- **[AUDIT.md](AUDIT.md)** —— 本仓库做的真实性审计：37 模块行数、哪些调了真工具、哪些是纯理论、旧版哪些标注是假的。

---

## 📊 基准测试（诚实说明）

说"跑个分"会触发 `self-healing.md` 里的 5 维自测（搜索 / 分析 / 写作 / 压缩 / 路由）。
**分数取决于你的宿主环境，不是固定 44/50。** 本仓库不再伪造基准分数。

---

## 🛠️ 给开发者

```bash
# 创建自己的模块
# 1. 在 modules/ 下创建 xxx.md（格式: 触发条件 + 执行流程 + 输出格式 + 真实工具调用）
# 2. 在 INDEX.md 注册
# 3. （可选）在 SKILL.md 触发词表添加触发词
# 4. 在 INTEGRATION.md 标注它的集成深度（🟢/🟡/⚪），禁止虚标 🟢
```

---

## 📄 License

MIT — 自由使用、修改、商用。

---

*OpenGod v10.3 — 37 模块 · 诚实化修订版 · 集成深度见 INTEGRATION.md · 自检见 AUDIT.md*
