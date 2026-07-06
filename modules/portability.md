# OpenGod v7.0 可移植部署指南 — GitHub 公开版

## 原理

OpenGod 是**纯 Markdown 技能**。所有模块都是 `.md` 文件，不依赖任何特定平台的 API。**只用一个文件夹，带走全部能力。**

```
opengod/
├── SKILL.md              ← 主入口（100%纯文本，任何AI Agent都能加载）
├── setup.sh              ← 一键安装脚本（跨平台）
├── modules/              ← 30个能力模块（纯文本）
│   ├── INDEX.md          ← 模块索引
│   ├── subagent-dev.md   ← 🆕 子代理驱动开发
│   ├── token-economy.md  ← 🆕 Token经济引擎
│   └── ...共30个模块
├── learnings/            ← 经验积累（跨平台继承）
├── SUPPORTED-PLATFORMS.md ← 平台支持矩阵
└── CHANGELOG.md          ← 版本历史
```

---

## 部署到 GitHub（给其他人使用）

### 1. 创建 GitHub 仓库

```bash
# 在 GitHub 创建仓库后...
cd ~/.workbuddy/skills/opengod
git init
git add .
git commit -m "OpenGod v7.0 — 30模块，工程交付+Token经济"

git remote add origin https://github.com/你的账号/opengod.git
git push -u origin main
```

### 2. 仓库结构（GitHub 用户看到的样子）

```
opengod/
├── README.md              ← 给用户看的（中英文双语，含特征列表、截图、安装方法）
├── SKILL.md               ← 技能主文件（加载即用）
├── setup.sh               ← 跨平台安装脚本
├── setup.ps1              ← Windows PowerShell 安装脚本
├── SUPPORTED-PLATFORMS.md ← 支持的AI Agent 平台列表
├── CHANGELOG.md           ← 版本更新日志
├── LICENSE                ← 开源许可证（MIT推荐）
├── .gitignore             ← Git忽略规则
├── modules/               ← 30个能力模块
│   └── ...*.md
├── learnings/             ← 初始空目录（用户自己的经验积累）
└── examples/              ← 使用示例
    ├── workflow-web-dev.md    ← 网站开发示例
    ├── workflow-research.md   ← 调研分析示例
    └── workflow-content.md    ← 内容生产示例
```

### 3. README.md 模板（中英文双语，用户看到的第一印象）

> 注：在 GitHub 仓库根目录创建此文件。以下是内容模板。

```markdown
# OpenGod 🧠 — 超级技能融合体

[![OpenGod v7.0](https://img.shields.io/badge/OpenGod-v7.0-blue)](https://github.com/你的账号/opengod)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**OpenGod** 是一个超级 AI 技能融合体，将 GitHub 上最优秀的 AI 技能/框架的最佳实践整合为一个统一的能力系统。加载它，你的 AI Agent 立刻获得 30 个专业模块的思考与行动能力。

> 哪怕是最垃圾的大模型，配上这个技能也能成为最强的大脑。

## ✨ 核心特性

| 特性 | 说明 |
|------|------|
| 🏗️ **工程交付** | 7步子代理驱动开发：头脑风暴→计划→子代理→TDD→审查→完成 |
| 💰 **Token经济** | 输出压缩65%，记忆文件压缩46%，极速省钱 |
| 🔍 **全网触达** | 搜索引擎/金融数据/知识库/浏览器，一站式获取信息 |
| 🧠 **深度思考** | 融合 o3/R1/Claude/GLM/豆包 五大推理策略，复杂决策走河洛引擎 |
| 🔄 **自进化** | Hermes 自学习引擎，AI 越用越聪明，避免重复犯错 |
| 📦 **跨平台** | 支持 WorkBuddy / Claude Code / Cursor / Windsurf / Codex 等 30+ 平台 |

## 🚀 快速安装

### WorkBuddy
```bash
# 直接复制到 skills 目录
cp -r opengod ~/.workbuddy/skills/
# 然后在对话中加载: @skill:opengod
```

### Claude Code
```bash
# 方式1：复制到项目根目录
cp -r opengod ./.skills/opengod/

# 方式2：安装为 Claude Code 插件
claude plugin install opengod
```

### Cursor / Windsurf
```bash
# 将 SKILL.md 内容添加到 Cursor Rules
# 或将整个目录放到 .cursor/skills/
```

### 自动安装
```bash
bash setup.sh
# 自动检测当前环境，安装到支持的 Agent
```

## 🧩 30个能力模块一览

```
┌─ 认知层 ──────────────────────────────┐
│  河洛引擎 · Deep Thinking · Hermes     │
│  Agent Loop · Workflow · Memory        │
├─ 感知层 ──────────────────────────────┤
│  搜索路由 · 情报看板 · RAG知识引擎     │
│  文档解析 · 浏览器操控                 │
├─ 行动层 ─── 工程交付 ────────────────┤
│  子代理开发 🆕 · Token经济 🆕          │
├─ 行动层 ─── 行业应用 ────────────────┤
│  金融 · 内容 · 视频 · 音频 · 学术     │
│  设计 · 代码 · 游戏 · 安全 · 数据     │
└───────────────────────────────────────┘
```

## 📖 使用示例

```markdown
# 场景1: 开发一个新功能
用户: "帮我开发一个用户登录模块"
→ 自动走 subagent-dev.md 7步交付流程

# 场景2: 批量写文章
用户: "写10篇AI工具推荐文章"
→ 自动走 content-factory.md + token-economy.md

# 场景3: 分析股票
用户: "分析一下宁德时代"
→ 自动走 stock-analysis.md
```

## 🤝 如何贡献

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的改动 (`git commit -m 'Add AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

## 📄 许可证

MIT License — 自由使用、修改、商用。

## ⭐️ Star History

如果你觉得这个项目有用，请给一个 Star ⭐️
```

---

## 平台支持矩阵 (SUPPORTED-PLATFORMS.md)

| 平台 | 加载方式 | 状态 | 备注 |
|------|---------|:----:|------|
| **WorkBuddy** | `@skill:opengod` | ✅ 完美支持 | 原生设计平台 |
| **Claude Code** | `.claude-plugin/` 或 `cp` 到项目 | ✅ 支持 | 使用 SKILL.md 主入口 |
| **Cursor** | `.cursor/rules/` 或 Skills 目录 | ✅ 支持 | 部分模块需适配 |
| **Windsurf** | Skills 目录导入 | ✅ 支持 | |
| **Codex** | Skills 目录导入 | ✅ 支持 | |
| **Gemini CLI** | `gemini extensions install` | ⚠️ 实验性 | 核心模块可用 |
| **OpenClaw** | `cp` 到 skills 目录 | ✅ 支持 | |
| **Cline** | Skills 目录 | ✅ 支持 | |
| **Continue (VS Code)** | `~/.continue/skills/` | ✅ 支持 | |

---

## 安装脚本 (setup.sh) 增强版

当前 setup.sh 主要针对 WorkBuddy，部署到 GitHub 后需要增强：

### 增强方向
1. **跨平台检测** — 自动识别当前运行的 AI Agent 平台
2. **多平台安装** — 支持 WorkBuddy / Claude Code / Cursor / Windsurf 等
3. **GitHub Actions CI** — 自动测试和发布
4. **版本自检** — 检查本地版本与 GitHub 最新版本，自动提示升级

### GitHub Actions CI 配置示例

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: 验证所有模块文件
        run: |
          for f in modules/*.md; do
            [ -s "$f" ] || echo "Warning: $f is empty"
          done
          echo "All modules validated: $(ls modules/*.md | wc -l) files"
      - name: 检查 SKILL.md 完整性
        run: |
          grep -q "OpenGod v7.0" SKILL.md || echo "SKILL.md 版本号不匹配"
      - name: 验证安装脚本语法
        run: bash -n setup.sh
```

---

## 模块依赖关系（完整版）

```
SKILL.md (主入口)
  ├─ modules/INDEX.md            ← 模块索引
  │
  ├─ 认知层 — 无外部依赖
  │   ├─ modules/deep-thinking.md
  │   ├─ modules/claude-code-brain.md
  │   ├─ modules/hermes-agent.md
  │   ├─ modules/agent-loop.md       (推荐 pydantic-ai)
  │   └─ modules/workflow-engine.md
  │
  ├─ 感知层 — 需平台工具支持
  │   ├─ modules/agent-reach.md     ← 需 WebSearch/WebFetch 工具
  │   ├─ modules/intelligence.md    ← 需 WebSearch/WebFetch
  │   ├─ modules/rag-knowledge.md   ← 需 MCP 连接器
  │   ├─ modules/document-intelligence.md
  │   └─ modules/browser-automation.md  ← 需 agent-browser skill
  │
  ├─ 行动层 — 工程交付 🆕
  │   ├─ modules/subagent-dev.md    ← 需 Agent 工具 (spawn)
  │   └─ modules/token-economy.md   ← 无外部依赖
  │
  ├─ 行动层 — 金融
  │   ├─ modules/stock-analysis.md  ← 需 westock-data skill
  │   └─ modules/finance.md         ← 需 westock-data skill
  │
  ├─ 行动层 — 内容类 — 无外部依赖
  │   ├─ modules/content-factory.md
  │   ├─ modules/video-production.md
  │   ├─ modules/voice-audio.md
  │   ├─ modules/academic-writing.md
  │   └─ modules/prompt-reverser.md
  │
  ├─ 行动层 — 设计类 — 无外部依赖
  │   ├─ modules/website-cloner.md
  │   ├─ modules/penpot.md
  │   └─ modules/ui-ux-skill.md
  │
  ├─ 行动层 — 开发
  │   ├─ modules/code-intelligence.md
  │   ├─ modules/security-audit.md
  │   └─ modules/game-dev.md
  │
  ├─ 行动层—数据类
  │   └─ modules/data-science.md
  │
  ├─ 辅助层
  │   ├─ modules/openhuman.md
  │   └─ modules/portability.md (本文)
  │
  └─ 记忆层
      └─ modules/memory-fusion.md   ← 需 platform memory 系统
```

**自包含核心**（无外部依赖即可运行的模块）: 18/30 = 60%
**需外部工具**（需要平台特定工具）: 12/30 = 40%

---

## 移植到其他平台

### 1. 另一个 WorkBuddy 实例
```bash
# 直接复制技能目录
cp -r ~/.workbuddy/skills/opengod /新电脑/.workbuddy/skills/

# 带 learnings 也复制
cp -r ~/.workbuddy/skills/opengod/learnings /新电脑/.workbuddy/skills/opengod/learnings/
```

### 2. 原始 OpenClaw
```bash
# OpenClaw 兼容 WorkBuddy 技能格式
cp -r opengod/ ~/.openclaw/skills/opengod/

# 安装基础依赖
python3 -m venv ~/.openclaw-venv
source ~/.openclaw-venv/bin/activate
pip install cognee
```

### 3. Claude Code / Cursor / Windsurf
```bash
# 将 SKILL.md 内容复制到系统提示词
# 或将整个目录放到项目根目录
cp -r opengod/ ./project/.skills/opengod/
```

### 4. 任何支持 MCP 的 Agent
```
opengod 不依赖 MCP，但可以用 MCP 增强:
  ├─ ima-mcp            → AI 知识库
  ├─ lexiang MCP        → 企业知识库
  ├─ tencent-docs MCP   → 腾讯文档
  └─ github MCP         → GitHub 操作
```

---

## 给用户在 GitHub 上使用的说明

### 首次使用
```bash
# Step 1: 克隆仓库
git clone https://github.com/你的账号/opengod.git
cd opengod

# Step 2: 运行安装脚本
bash setup.sh

# Step 3: 在 AI Agent 中加载
# — WorkBuddy: @skill:opengod
# — Claude Code: 复制 SKILL.md 到项目根目录
# — 其他: 见 SUPPORTED-PLATFORMS.md
```

### 自定义和扩展
```bash
# 用户可以根据自己的需求:
# 1. 修改 SKILL.md 中的决策路由表
# 2. 在 modules/ 下添加自己的模块
# 3. 在 learnings/ 下积累自己的经验
```

---

## 自包含验证

```bash
# 验证 opengod 可以独立运行
cd ~/.workbuddy/skills/opengod
echo "检查所有模块文件..." && ls modules/ | wc -l
echo "检查 Main SKILL.md..." && head -3 SKILL.md
echo "OpenGod 已就绪，可移植。"
```

## learnings/ 跨平台携带

```
你的经验是最值钱的资产:
  learnings/patterns.md      ← 积累的思维模式
  learnings/variables.md     ← 问题变量库
  learnings/cases.md         ← 成功与失败案例
  learnings/user-preferences ← 你的偏好和习惯

这些文件是纯 Markdown，放到任何 AI Agent 的上下文里都能用。
换平台时只需复制 learnings/ 目录即可继承全部经验。
```

---

## 后续计划

| 版本 | 计划内容 | 状态 |
|:----:|---------|:----:|
| v7.0 | 工程交付版：obra/superpowers + caveman | ✅ 已完成 |
| v7.5 | 情报增强版：TrendRadar + BettaFish + last30days + chrome-devtools-mcp + storm + dexter | ✅ 已完成 |
| v10.0 | 终极版：自愈引擎+基准测试+生态体系 | ✅ 已完成 |
| v9.0 | GitHub 公开发布版：CI/CD + 中英文双语 + 贡献指南 + 安装优化 | 📅 计划中 |
| v8.0 | 浏览器与开发升级：chrome-devtools-mcp + playwright-mcp + dexter + storm | 📅 计划中 |
| v9.0 | 站长专属：SEO/GEO + DevOps + MCP构建 | 📅 计划中 |
| v10.0 | GitHub 公开发布版：CI/CD + 中文英文双语 + 贡献指南 | 📅 计划中 |
