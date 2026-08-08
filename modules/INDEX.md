# OpenGod 模块索引 v12.1（轻量版 · 43 模块）

> 用法：任务命中模块 → 只读对应文件。禁止全量读本目录。
> 来源/成熟度/历史版本详见 .backup-optimize-20260808/ 或 git log，不再内联。

## 模块表（文件 = modules/<name>.md）

```
认知层(6)  deep-thinking(五大推理策略) · claude-code-brain(递归子代理+断点续传)
           hermes-agent(自进化学习循环) · agent-loop(AutoGPT/MetaGPT/CrewAI/pydantic-ai)
           workflow-engine(n8n/langflow/dify编排) · self-healing(自愈引擎)
感知层(5)  agent-reach(搜索工具路由) · intelligence(情报看板) · rag-knowledge(RAG知识引擎)
           document-intelligence(文档解析) · memory-fusion(mem0+MemPalace统一记忆)
行动层-金融(2)  stock-analysis(股票分析) · finance(金融引擎)
行动层-内容(9)  content-factory(内容工厂) · industry-adapter(30+行业适配) · video-production(视频生产线)
           seedance-directing(导演引擎) · voice-audio(配音TTS) · academic-writing(学术写作)
           novel-writing(小说创作) · prompt-reverser(提示词反推) · ai-companion(AI陪伴引擎)
行动层-设计(3)  website-cloner(网站克隆) · penpot(Design Token) · ui-ux-skill(界面规范)
行动层-开发(5)  subagent-dev(子代理开发) · token-economy(Token经济) · security-audit(安全审计)
           code-intelligence(代码审查) · game-dev(游戏Mod) · ponytail(克制层/YAGNI)
行动层-数据(2)  data-science(数据分析) · browser-automation(浏览器操控)
保障层(2)   evolution-engine(7层自进化) · quality-judge(6维质量裁判)
辅助层(4)   portability(可移植) · openhuman(记忆中枢) · agency-agents(248人格库) · real-engineering(41工程技能)
           + knowledge-distillation(知识蒸馏)
子技能目录 skills/ai-manju-studio/(漫剧五问导演) · skills/seedance/(28导演子技能) · skills/real-engineering/(41原子技能)
人格库     agents/agency/(248 Agent / 17领域：engineering/marketing/security/specialized/support，按需单文件读)
脚本       scripts/ (novel/ seedance/ ai-companion/ 等)
```

## 职责边界矩阵（重叠场景选模块依据，防止漂移）

```
感知层:  搜网络→agent-reach | 读本地文件→document-intelligence | 操作网页→browser-automation | 持续监控→intelligence
内容层:  AI美女教程→agnes-cms-publisher | 通用文章→content-factory | 学术→academic-writing
         视频→video-production | 专业导演→seedance-directing | 长篇小说→novel-writing | 纯音频→voice-audio
开发层:  代码质量→code-intelligence | 安全→security-audit | 游戏Mod→game-dev | 写前防过度→ponytail
         (ponytail=写之前预防, code-intelligence=写之后审查)
认知层:  具体推理→deep-thinking | 代码子代理编排→claude-code-brain | 可视化编排→workflow-engine
记忆层:  主动记忆管理→memory-fusion | 被动记忆中枢→openhuman | 记忆复核→hermes-agent
设计层:  逆向克隆→website-cloner | 原创设计→ui-ux-skill | Token系统→penpot
蒸馏:    产可执行skill→knowledge-distillation | 产文章→content-factory
```

## 行业覆盖（30+ 行业均走 industry-adapter + 对应模块）

金融=stock-analysis+finance | 内容=content-factory+video+voice+novel+seedance | 设计=penpot+ui-ux+cloner
开发=code-intelligence+security+browser+subagent-dev+ponytail | 游戏=game-dev | 数据=data-science
安全=security-audit | 运营=workflow+hermes+memory-fusion | 成本=token-economy | MCP=mcp-server-builder
网站=seo-geo+content-factory | 学术=academic+agent-reach+document

## 版本

v12.1 (2026-08-08): 轻量压缩版，18KB→6KB，砍来源/成熟度/融合清单/历史表，保留决策必需信息。
