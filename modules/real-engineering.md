# Real Engineering — 实战工程技能库 (🟢 真集成)

> **来源**: mattpocock/skills (MIT License) — 41 个实战工程技能，Matt Pocock 日常使用
> **集成方式**: 整包搬入 `skills/real-engineering/`，6 个类别，按需加载
> **版本**: v10.6 新增
> **定位**: 不做 Vibe Coding，做 Real Engineering

---

## 核心定位

OpenGod 已有 **code-intelligence**（代码审查/重构）和 **subagent-dev**（子代理驱动开发），但这些是高层流程。Real Engineering 技能库提供的是 **原子级、可组合的实战技能**——每个技能解决一个具体的工程问题。

```
OpenGod 工作流（宏观） + Real Engineering 技能（微观） + Agency Agent 人格（身份）
     ↓                          ↓                              ↓
  管流程编排                  管具体操作                    管输出风格
```

---

## 6 个类别 · 41 个技能

### 1. Engineering（17 个）— 核心工程技能

| 技能 | 用途 |
|------|------|
| `ask-matt` | 向 Matt 提问工程问题 |
| `code-review` | 双轴代码审查（Standards + Spec），并行子代理 |
| `codebase-design` | 代码库架构设计 |
| `diagnosing-bugs` | 系统性 Bug 诊断 |
| `domain-modeling` | 领域建模 |
| `grill-with-docs` | 基于文档的代码审查 |
| `implement` | 实现功能 |
| `improve-codebase-architecture` | 改进代码库架构 |
| `prototype` | 快速原型 |
| `research` | 技术调研 |
| `resolving-merge-conflicts` | 解决合并冲突 |
| `setup-matt-pocock-skills` | 初始化技能配置 |
| `tdd` | 测试驱动开发 |
| `to-spec` | 将需求转为规格 |
| `to-tickets` | 将规格转为工单 |
| `triage` | Issue 分类 |
| `wayfinder` | 代码库导航 |

### 2. Productivity（5 个）— 效率工具

| 技能 | 用途 |
|------|------|
| `grill-me` | AI 反向质询你的代码 |
| `grilling` | 深度质询会话 |
| `handoff` | 会话交接/上下文传递 |
| `teach` | 教学式解释 |
| `writing-great-skills` | 编写高质量技能 |

### 3. Misc（4 个）— 杂项工具

| 技能 | 用途 |
|------|------|
| `git-guardrails-claude-code` | Git 安全护栏 |
| `migrate-to-shoehorn` | 迁移到 Shoehorn |
| `scaffold-exercises` | 脚手架练习 |
| `setup-pre-commit` | 配置 Pre-commit |

### 4. Personal（2 个）— 个人效率

| 技能 | 用途 |
|------|------|
| `edit-article` | 编辑文章 |
| `obsidian-vault` | Obsidian 知识库管理 |

### 5. Deprecated（4 个）— 已废弃（仅参考）

| 技能 | 用途 |
|------|------|
| `design-an-interface` | 设计接口 |
| `qa` | QA 测试 |
| `request-refactor-plan` | 请求重构计划 |
| `ubiquitous-language` | 通用语言 |

### 6. In-Progress（9 个）— 开发中

| 技能 | 用途 |
|------|------|
| `batch-grill-me` | 批量代码质询 |
| `claude-handoff` | Claude 会话交接 |
| `loop-me` | 循环迭代 |
| `setup-ts-deep-modules` | 配置 TS 深度模块 |
| `to-questionnaire` | 生成问卷 |
| `wizard` | 向导式配置 |
| `writing-beats` | 写作节拍 |
| `writing-fragments` | 写作片段 |
| `writing-shape` | 写作结构 |

---

## OpenGod 模块 ↔ Real Engineering 技能映射

| OpenGod 模块 | 推荐技能 | 场景 |
|-------------|---------|------|
| **code-intelligence** | `code-review` + `diagnosing-bugs` | 代码审查时增强审查深度 |
| **subagent-dev** | `implement` + `tdd` + `prototype` | 开发流程中嵌入 TDD 和原型 |
| **code-intelligence** | `improve-codebase-architecture` | 架构重构时用专业方法论 |
| **deep-thinking** | `research` + `domain-modeling` | 深度调研时结构化探索 |
| **content-factory** | `edit-article` | 文章编辑时用专业编辑流程 |
| **workflow-engine** | `to-spec` + `to-tickets` | 需求→规格→工单的完整链路 |
| **project-management** | `triage` | Issue 分类管理 |

---

## 路由规则

### 规则 1: 原子组合
Real Engineering 技能是原子级的，可自由组合。例如：
- "审查代码" → `code-review` + `grill-me`
- "开发新功能" → `to-spec` → `implement` → `tdd` → `code-review`

### 规则 2: 技能链
```
需求 → to-spec → to-tickets → implement → tdd → code-review → grill-me
```

### 规则 3: 触发词
| 触发词 | 加载技能 |
|--------|---------|
| "审查代码" / "review" | `code-review` |
| "bug" / "报错" / "修bug" | `diagnosing-bugs` |
| "TDD" / "测试驱动" | `tdd` |
| "架构" / "重构" | `improve-codebase-architecture` |
| "调研" / "技术选型" | `research` |
| "原型" / "POC" | `prototype` |
| "合并冲突" | `resolving-merge-conflicts` |
| "质询" / "反问我" | `grill-me` |

---

## 文件结构

```
skills/real-engineering/
├── README.md              # 原始 README
├── LICENSE                # MIT License
├── AGENTS.md              # Agent 调用规范
├── CHANGELOG.md           # 变更日志
├── CLAUDE.md              # Claude Code 配置
├── CONTEXT.md             # 上下文说明
├── package.json           # npm 包配置
├── docs/                  # 22 个详细文档
│   ├── engineering/       # 17 个工程文档
│   └── productivity/      # 5 个效率文档
├── scripts/               # 2 个管理脚本
│   ├── link-skills.sh     # 链接技能
│   └── list-skills.sh     # 列出技能
├── .agents/               # Agent 配置（4 文件）
│   ├── invocation.md      # 调用规范
│   ├── writing-docs.md    # 文档编写规范
│   └── adr/               # 架构决策记录
├── .claude-plugin/        # Claude 插件配置（2 文件）
│   ├── marketplace.json   # 市场配置
│   └── plugin.json        # 插件定义
├── .out-of-scope/         # 3 个设计决策
├── engineering/           # 17 个核心工程技能
├── productivity/          # 5 个效率技能
├── misc/                  # 4 个杂项技能
├── personal/              # 2 个个人技能
├── deprecated/            # 4 个已废弃技能
└── in-progress/           # 9 个开发中技能
```

---

## 与其他模块的关系

| 维度 | code-intelligence | subagent-dev | Real Engineering |
|------|:--:|:--:|:--:|
| 粒度 | 高层流程 | 子代理编排 | 原子技能 |
| 审查 | 代码质量+安全 | 无 | 双轴审查(Standards+Spec) |
| 开发 | 无 | 7步交付流程 | TDD+原型+实现 |
| 调试 | 无 | 无 | 系统性 Bug 诊断 |
| 组合 | 独立使用 | 独立使用 | 可嵌入任何模块 |

> **核心原则**: Real Engineering 不替代 code-intelligence 和 subagent-dev，而是增强它们。当 code-intelligence 做代码审查时，嵌入 `code-review` 技能获得双轴审查能力；当 subagent-dev 做开发时，嵌入 `tdd` + `implement` 技能获得 TDD 流程。