# OpenGod v10.2 模块索引

**36** 个原生能力模块。覆盖 **30+ 行业**。

## 核心认知层

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 1 | 河洛太极引擎 | SKILL.md | 深度思考降维打击 | 100% |
| 2 | Deep Thinking | deep-thinking.md | o3+R1+Claude+GLM+豆包 | 100% |
| 3 | Claude Code Brain | claude-code-brain.md | CC v2.1.197 最新大脑 | 100% |
| 4 | Hermes 自进化 🆙 | hermes-agent.md | Hermes #30 + self-improving-agent + BettaFish#40K + **Microsoft SkillOpt** | **99%** |
| 5 | Agent Loop 🆙 | agent-loop.md | AutoGPT#5+MetaGPT#35+CrewAI#50+**pydantic-ai** | **95%** |
| 6 | Workflow Engine | workflow-engine.md | n8n#4+langflow#10+dify#11 | 90% |
| 7 | **Self-Healing Engine** **🆕** | self-healing.md | — | 95% |

## 记忆与感知层

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 8 | Memory Fusion | memory-fusion.md | mem0#45 + MemPalace | 95% |
| 9 | Agent-Reach 感官 🆙 | agent-reach.md | Agent-Reach + 全搜索融合 + **Scrapling(★30K)** | **99%** |
| 10 | Intelligence 情报 🆙 | intelligence.md | worldmonitor#19+MediaCrawler#20+**TrendRadar#57K+last30days#26K** | **98%** |
| 11 | RAG 知识引擎 | rag-knowledge.md | ragflow#29+anything-llm#47 | 85% |
| 12 | Document Intelligence | document-intelligence.md | MinerU#40+markitdown#13+PaddleOCR#28 | 95% |

## 行动层

### 金融类

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 13 | Stock Analysis 🆙 | stock-analysis.md | daily_stock + **dexter(★25K)** | **98%** |
| 14 | Finance 引擎 | finance.md | OpenBB#36+ai-hedge-fund#48 | 90% |

### 内容类

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 15 | Content Factory 🆙 | content-factory.md | MoneyPrinterTurbo#23+**storm(★28K)** | **98%** |
| 16 | **Industry Adapter** **🆕** | industry-adapter.md | 30+行业万能适配 | **95%** |
| 17 | **SEO/GEO Optimization** | seo-geo-optimization.md | 2026 GEO 最佳实践 | 90% |
| 18 | Video Production | video-production.md | OpenMontage#1+agnes-video-gen | 100% |
| 19 | Voice & Audio | voice-audio.md | GPT-SoVITS#42+ChatTTS+CosyVoice | 90% |
| 20 | Academic Writing | academic-writing.md | 学术写作全流程 | 85% |
| 21 | Prompt Reverser | prompt-reverser.md | CLIP Interrogator + 图片反推 | 95% |

### 设计类

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 22 | Website Cloner | website-cloner.md | ai-website-cloner | 75% |
| 23 | Penpot 设计 | penpot.md | Penpot | 100% |
| 24 | UI/UX Skill | ui-ux-skill.md | ui-ux-pro-max#22 | 100% |

### 开发类

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 25 | Subagent Dev | subagent-dev.md | obra/superpowers #1(★198K) | 95% |
| 26 | Token Economy | token-economy.md | caveman #2(★61K) | 95% |
| 27 | Security Audit 🆙 | security-audit.md | Anthropic Cybersecurity + **kali-pentest 269工具** | **98%** |
| 28 | Code Intelligence 🆙 | code-intelligence.md | superpowers+spec-kit+**obra review** | **95%** |
| 29 | Game Development | game-dev.md | DST饥荒Mod+通用游戏 | 90% |
| 30 | **DevOps Deployment** **🆕** | devops-deployment.md | — | 90% |
| 31 | **MCP Server Builder** **🆕** | mcp-server-builder.md | MCP协议 + FastMCP | 90% |
| 32 | **Ponytail 克制层** **🆕** | ponytail.md | DietrichGebert/ponytail(★73K, MIT) YAGNI 决策梯 | 95% |

### 数据类

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 32 | Data Science | data-science.md | 数据分析/可视化 | 85% |
| 33 | Browser Automation 🆙 | browser-automation.md | browser-use#19 + chrome-devtools-mcp#40K + playwright-mcp#32K | **95%** |

## 辅助层

| # | 模块 | 文件 | 来源 | 成熟度 |
|:--:|------|------|------|:--:|
| 34 | Portability | portability.md | — | 100% |
| 35 | OpenHuman 记忆 | openhuman.md | OpenHuman | 80% |
| 36 | **Knowledge Distillation 知识蒸馏** **🆕** | knowledge-distillation.md | kangarooking/cangjie-skill(★1.3K, MIT) RIA-TV++ 六阶段（含阶段-1 合法原文获取） | 95% |

## 职责边界矩阵 (v6.4 新增 — 消除模块重叠)

> 多个模块功能相近时，按下表明确分工。命中重叠场景时按此表选模块，不要在模块间漂移。

### 感知层分工（都管"获取信息"）

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| 搜网络公开信息 | agent-reach | intelligence | agent-reach 是通用搜索路由；intelligence 是**持续监控的情报看板** |
| 读本地文件/PDF/图片 | document-intelligence | agent-reach | document-intelligence 管**已存在的文件**；agent-reach 管**网络信息** |
| 操作网页（填表/点击） | browser-automation | agent-reach | browser 是**交互**；agent-reach 的 WebFetch 是**只读抓取** |
| 持续监控某主题动态 | intelligence | agent-reach | intelligence 有 Cron 看板；agent-reach 是一次性查询 |

### 行动层-内容类分工（都管"产出内容"）

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| AI美女/写真/提示词教程文章 | agnes-cms-publisher | content-factory | 专用工作流（GitHub图床+CMS发布） |
| 通用文章/GEO/SEO/教程 | content-factory | academic-writing | content-factory 是通用内容工厂 |
| 学术论文/综述/引用 | academic-writing | content-factory | academic-writing 管引用规范/降重 |
| 视频短片/动画 | video-production | content-factory | video-production 管分镜/关键帧/生视频 |
| 配音/TTS/旁白 | voice-audio | video-production | voice-audio 管纯音频；视频配音走 video-production 统筹 |

### 行动层-开发类分工（都管"代码"）

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| 代码审查/重构/测试/性能 | code-intelligence | security-audit | code-intelligence 管**质量**；security-audit 管**安全** |
| 漏洞扫描/合规检查 | security-audit | code-intelligence | security-audit 是**专项安全**检查 |
| 游戏/Mod 开发 | game-dev | code-intelligence | game-dev 管 Lua/Mod结构/素材；通用代码走 code-intelligence |
| 写代码前防过度工程 | **ponytail** | code-intelligence | ponytail 是**写之前的预防**（YAGNI 梯子）；code-intelligence 是**写完之后的审查** |
| 拆书/把书蒸馏成可执行 skill | **knowledge-distillation** | content-factory | knowledge-distillation 产出**可执行 skill 定义**（供 agent 调用）；content-factory 产出**文章/教程**（供人读） |

### 认知层分工（都管"思考/编排"）

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| 单次深度推理 | deep-thinking | 河洛引擎 | deep-thinking 管**具体推理**；河洛管**复杂决策的态势分析** |
| 代码任务的子代理编排 | claude-code-brain | agent-loop | 代码任务优先 claude-code-brain；通用多步走 agent-loop |
| 可视化工作流编排 | workflow-engine | agent-loop | workflow-engine 是**设计时编排**；agent-loop 是**运行时循环** |

### 记忆层分工（都管"记忆"）

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| 写入/检索结构化记忆 | memory-fusion | openhuman | memory-fusion 是**主动记忆管理**；openhuman 是**被动记忆中枢** |
| 跨项目用户画像 | memory-fusion (L5层) | openhuman | 用户级偏好走 memory-fusion 决策树 |
| 记忆复核/纠偏 | hermes-agent (复核机制) | memory-fusion | 复核机制在 hermes；写入在 memory-fusion |

### 设计类分工（都管"设计"）

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| 克隆已有网站结构 | website-cloner | ui-ux-skill | website-cloner 是**逆向**；ui-ux 是**原创设计** |
| 设计系统/Design Token | penpot | ui-ux-skill | penpot 管**token 系统**；ui-ux 管**界面规范** |
| 界面规范/组件库 | ui-ux-skill | penpot | ui-ux 管交互/视觉规范 |

---

## 行业覆盖矩阵

| 行业 | 模块覆盖 |
|------|---------|
| **全行业 (30+)** | **industry-adapter 🆕 + 所有模块** |
| 金融投资 | stock-analysis + finance |
| 内容创作 | content-factory + video-production + voice-audio + academic-writing |
| 设计创意 | penpot + ui-ux + website-cloner |
| 软件开发 | code-intelligence + security-audit + browser-automation + subagent-dev + **ponytail** |
| 游戏开发 | game-dev |
| 数据分析 | data-science |
| 学术研究 | academic-writing + agent-reach + document-intelligence |
| 安全审计 | security-audit + code-intelligence |
| 自动化运营 | workflow-engine + hermes-agent + memory-fusion |
| 成本优化 | token-economy |
| MCP生态 | mcp-server-builder |
| 网站运营 | seo-geo-optimization + content-factory |
| 知识蒸馏/方法论沉淀 | knowledge-distillation |

## 已有技能融合矩阵

| 已有技能 | 融合位置 | 状态 |
|---------|---------|:--:|
| agnes-ai | video-production, content-factory | ✅ |
| agnes-image-gen | video-production, content-factory, game-dev | ✅ |
| agnes-video-gen | video-production | ✅ |
| agnes-cms-publisher | content-factory | ✅ |
| ai-manhua-storyboard-director | video-production, voice-audio | ✅ |
| cc-haha-codex | agent-loop 引用 | ✅ |
| self-improving-agent | hermes-agent | ✅ |
| wb-finance-skill | stock-analysis, finance | ✅ |
| westock-data | stock-analysis, finance | ✅ |
| westock-tool | stock-analysis | ✅ |
| neodata-financial-search | stock-analysis, finance | ✅ |
| ima-mcp | agent-reach, intelligence | ✅ |
| lexiang | agent-reach, intelligence | ✅ |
| agent-browser | browser-automation | ✅ |
| ponytail | ponytail.md | ✅ |
| cangjie-skill（仓颉.Skill） | knowledge-distillation.md | ✅ |

## GitHub Top 50 融合状态更新 (v7.0)

### 新增融合项目

| 排名 | 项目 | 星标 | OpenGod 模块 | 深度 | 安装方式 | 本机状态 |
|:--:|------|:---:|-------------|:--:|---------|:-------:|
| #1 | **obra/superpowers** | **★198K** | subagent-dev.md | 🟢 | `git clone` | ✅ |
| #2 | **caveman** | **★61K** | token-economy.md | 🟢 | `git clone` | ✅ |
| #3 | **TrendRadar** | **★57K** | intelligence.md | 🟢 | git clone | ✅ |
| #4 | **BettaFish** | **★40K** | hermes-agent.md | 🟢 | `git clone` | ✅ |
| #5 | **chrome-devtools-mcp** | **★40K** | browser-automation.md | 🟢 | `npx` | ✅ |
| #6 | **playwright-mcp** | **★32K** | browser-automation.md | 🟢 | `npx` | ✅ |
| #7 | **Scrapling** | **★30K** | agent-reach.md | 🟢 | `pip install` | ✅ |
| #8 | **storm** | **★28K** | content-factory.md | 🟡 | pip不可装 | 📦 |
| #9 | **last30days-skill** | **★26K** | intelligence.md | 🟢 | `git clone` | ✅ |
| #10 | **dexter** | **★25K** | stock-analysis.md | 🟢 | `git clone` | ✅ |
| #11 | **Microsoft SkillOpt** | **2026.5** | hermes-agent.md | 🟢 | `pip install` | ✅ |
| #12 | **kali-pentest** | **★GitHub** | security-audit.md | 🟢 | `git clone` | ✅ |
| — | **pydantic-ai** | trending | agent-loop.md | 🟢 | `pip install` | ✅ |

## 版本

- **v10.2** (2026-07-11): 仓颉.Skill 知识蒸馏融合 — 新增 knowledge-distillation.md（RIA-TV++ 六阶段：书/视频/播客→可执行 skill），飞书中转已砍，本地直通
- **v10.1** (2026-07-11): Ponytail 克制层融合 — 新增 ponytail.md（YAGNI 七级决策梯 + 三档强度），编码任务叠加反过度工程
- **v10.0** (2026-07-06): 终极版 — 自愈引擎 + 基准测试 + 生态
  - 新增: self-healing.md（自愈引擎：诊断→会话修复→持久化，让技能活着）
  - 新增: 基准测试套件（5项测试/50分制/S-A-B-C-D评级）
  - 新增: 状态看板（"跑个分"/"状态"触发即时能力报告）
  - 新增: 模块注册表生态（第三方模块开发指南+质量评级）
  - 提升: 从"静态技能"升级为"活着的自愈技能"
- **v9.5** (2026-07-06): 全行业覆盖版 — 30+行业适配器
  - 新增: mcp-server-builder.md（MCP服务器构建、发布、模板、最佳实践）
  - 提升: 33模块覆盖，新增"MCP生态"行业覆盖
- **v7.5** (2026-07-06): 情报增强版 — 融合 TrendRadar + BettaFish + chrome-devtools-mcp + storm + dexter
- v6.3 (2026-07-02): Claude Code大脑 + 静默输出
- v6.1 (2026-07-02): 行业技能大融合 — 新增6模块，26模块覆盖9大行业
- v6.0 (2026-07-02): 全面融合升级 — 20模块，13技能全打通
