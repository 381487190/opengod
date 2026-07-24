# Agency Agents — 专业人格库 (🟢 真集成)

> **来源**: msitarzewski/agency-agents (MIT License) — 248 个专业 Agent 人格定义
> **集成方式**: 整包搬入 `agents/agency/`，17 个领域，按需加载人格
> **版本**: v10.5 新增

---

## 核心定位

OpenGod 的模块告诉 **做什么**，Agency Agents 告诉 **以什么身份做**。

当 OpenGod 路由到一个模块（如 content-factory、code-intelligence、security-audit），可以在执行前加载对应领域的 Agent 人格，让输出更专业、更有针对性。

```
用户指令 → OpenGod 路由 → 模块（什么流程） + Agent 人格（什么身份） → 执行
```

---

## 17 个领域 · 248 个 Agent

| # | 领域 | 目录 | 数量 | 典型 Agent |
|:--:|------|------|:--:|-----------|
| 1 | **Academic** | `academic/` | 6 | 论文审稿、文献综述、研究方法 |
| 2 | **Design** | `design/` | 9 | UI 设计、品牌守护、图片提示词、包容性设计 |
| 3 | **Engineering** | `engineering/` | 54 | 代码审查、后端架构、API 平台、数据工程、CMS 开发 |
| 4 | **Finance** | `finance/` | 5 | 财务分析、投资策略、风险评估 |
| 5 | **Game Dev** | `game-development/` | 5 | 游戏设计、关卡设计、Mod 开发 |
| 6 | **GIS** | `gis/` | 13 | 地理信息、地图可视化、空间分析 |
| 7 | **Healthcare** | `healthcare/` | 3 | 医疗数据分析、临床决策 |
| 8 | **Marketing** | `marketing/` | 36 | SEO、ASO、内容营销、社交媒体、百度优化 |
| 9 | **Paid Media** | `paid-media/` | 7 | 广告投放、竞价策略、ROI 优化 |
| 10 | **Product** | `product/` | 5 | 产品策略、用户研究、路线图 |
| 11 | **Project Mgmt** | `project-management/` | 7 | 敏捷管理、Sprint 规划、风险管控 |
| 12 | **Sales** | `sales/` | 9 | 销售策略、客户沟通、CRM 管理 |
| 13 | **Security** | `security/` | 12 | 安全审计、渗透测试、代码安全、区块链安全 |
| 14 | **Spatial** | `spatial-computing/` | 6 | VR/AR、空间计算、3D 交互 |
| 15 | **Specialized** | `specialized/` | 56 | 业务策略、自动化治理、合同审查、身份信任 |
| 16 | **Support** | `support/` | 6 | 技术支持、客服、文档编写 |
| 17 | **Testing** | `testing/` | 9 | QA 测试、自动化测试、性能测试 |

---

## OpenGod 模块 ↔ Agent 人格映射

| OpenGod 模块 | 推荐 Agent 领域 | 触发场景 |
|-------------|:-----------:|---------|
| **content-factory** | `marketing` | SEO 文章/内容营销时加载 SEO 专家人格 |
| **code-intelligence** | `engineering` | 代码审查时加载 Code Reviewer 人格 |
| **security-audit** | `security` | 安全扫描时加载安全审计员人格 |
| **game-dev** | `game-development` | 游戏开发时加载游戏设计师人格 |
| **ui-ux-skill** | `design` | UI 设计时加载 UI 设计师人格 |
| **academic-writing** | `academic` | 论文写作时加载学术审稿人人格 |
| **finance / stock-analysis** | `finance` | 金融分析时加载财务分析师人格 |
| **subagent-dev** | `engineering` | 架构设计时加载后端架构师人格 |
| **data-science** | `engineering` | 数据工程时加载数据工程师人格 |
| **project-management** | `project-management` | 项目规划时加载 PM 人格 |
| **industry-adapter** | `specialized` | 行业特定场景时加载业务策略师人格 |

---

## 路由规则

### 规则 1: 模块优先
```
用户请求 → 先匹配 OpenGod 模块（流程） → 再匹配 Agent 人格（身份）
```

### 规则 2: 主动加载
当 OpenGod 模块命中以下场景时，**自动加载**对应 Agent 人格：

| 触发词 | 加载人格 |
|--------|---------|
| "代码审查" / "review 代码" | `engineering/engineering-code-reviewer.md` |
| "安全审计" / "扫描漏洞" | `security/security-appsec-engineer.md` |
| "SEO 优化" / "搜索引擎" | `marketing/marketing-agentic-search-optimizer.md` |
| "UI 设计" / "界面设计" | `design/design-ui-designer.md` |
| "论文" / "学术" | `academic/` 领域 |
| "游戏" / "Mod" | `game-development/` 领域 |
| "财务" / "投资" | `finance/` 领域 |
| "项目管理" / "Sprint" | `project-management/` 领域 |

### 规则 3: 人格覆盖
- Agent 人格不影响 OpenGod 模块的执行流程，只影响输出风格和关注点
- 同一请求可叠加多个 Agent 人格（如："代码审查 + 安全审计" → 加载两个 Agent）
- 人格加载后，在当前对话中持续生效，直到用户切换任务

---

## 使用方式

### 手动指定
```
用 [Agent 名称] 的身份帮我 [任务]
```

### 自动匹配
OpenGod 根据任务描述自动匹配领域 → 加载最匹配的 Agent 人格

### 人格组合
```
用 Code Reviewer + Security Auditor 的身份审查这个 PR
```

---

## 文件结构

```
agents/agency/
├── divisions.json          # 17 个领域定义（名称/图标/颜色）
├── tools.json              # 16 个工具平台适配（Claude Code/Cursor/Codex/...）
├── LICENSE                 # MIT License
├── academic/               # 6 个学术 Agent
├── design/                 # 9 个设计 Agent
├── engineering/            # 54 个工程 Agent
├── finance/                # 5 个金融 Agent
├── game-development/       # 5 个游戏开发 Agent
├── gis/                    # 13 个 GIS Agent
├── healthcare/             # 3 个医疗 Agent
├── marketing/              # 36 个营销 Agent
├── paid-media/             # 7 个付费媒体 Agent
├── product/                # 5 个产品 Agent
├── project-management/     # 7 个项目管理 Agent
├── sales/                  # 9 个销售 Agent
├── security/               # 12 个安全 Agent
├── spatial-computing/      # 6 个空间计算 Agent
├── specialized/            # 56 个专业 Agent
├── support/                # 6 个支持 Agent
└── testing/                # 9 个测试 Agent
```

---

## Agent 人格格式

每个 Agent 文件包含：
- **Frontmatter**: name, description, color, emoji, vibe
- **Identity & Memory**: 角色定义、性格、经验
- **Core Mission**: 核心任务目标
- **Critical Rules**: 执行规则和约束
- **Checklist/Process**: 可执行的工作流程

---

## 与现有模块的关系

| 场景 | 已有模块 | Agency Agent 增强 |
|------|---------|-----------------|
| 代码审查 | code-intelligence.md | 加载 Code Reviewer 人格，输出更专业 |
| 安全审计 | security-audit.md | 加载 AppSec 工程师人格，增加渗透测试视角 |
| SEO 内容 | content-factory.md | 加载 SEO 专家人格，关注搜索意图和排名 |
| UI 设计 | ui-ux-skill.md | 加载 UI 设计师人格，关注交互和视觉规范 |
| 游戏开发 | game-dev.md | 加载游戏设计师人格，关注玩家体验 |
| 金融分析 | stock-analysis.md | 加载金融分析师人格，关注风险收益比 |

> **核心原则**: 模块是骨架，Agent 人格是血肉。模块不变，人格随场景切换。