# Intelligence Dashboard 情报看板 v3.0 — 舆情增强版

来源: worldmonitor(#19, 94.6k stars) + MediaCrawler(#20, 110.3k stars) + Agent-Reach 搜索融合
+ **TrendRadar v7.5** (#57K stars) — AI舆情趋势监控
+ **last30days-skill** v7.5 (#26K stars) — 社交媒体研究

---

## 实时全球情报架构 v3.0

```
数据采集层（Agent-Reach 搜索路由 + TrendRadar 舆情监控）
  │
  ├─ 实时舆情监控 (🆕 TrendRadar)
  │   ├─ 多平台热点聚合（微博/抖音/B站/知乎/小红书/公众号）
  │   ├─ RSS 订阅源（自定义关键词 + AI 智能筛选）
  │   ├─ 情感洞察与趋势预测
  │   ├─ 多语言 AI 翻译
  │   └─ 智能推送（支持多通道）
  │
  ├─ 通用搜索 → WebSearch(topic 匹配)
  │   ├─ 新闻: topic=news
  │   ├─ 科技: topic=technology
  │   ├─ 金融: topic=finance
  │   ├─ 学术: topic=academic
  │   └─ 多角度: query_keyword_groups
  │
  ├─ 社交媒体深度调研 (🆕 last30days)
  │   ├─ 社交平台趋势扫描（查看"最近30天"社交媒体发生了什么事）
  │   ├─ 多平台关键词聚合（微信/抖音/小红书/微博/知乎/B站/百度/头条）
  │   ├─ 轻量级调研报告（快速回应用户"What's happening"类问题）
  │   └─ 适合: AIGEO内容选题、社交媒体趋势、热点追踪
  │
  ├─ 深度阅读 → WebFetch(URL)
  │   提取: 全文内容/数据/引用
  │
  ├─ 知识库 → ima-mcp + lexiang
  │   搜索: 个人知识库 + 企业知识库
  │
  ├─ 金融数据 → westock-data + neodata + wb-finance
  │   获取: 行情/财报/宏观/外汇
  │
  └─ 历史参考 → conversation_search
      回溯: 相关讨论/历史决策/过往分析
       │
       ▼
处理层
  ├─ NLP 实体提取 (人物/组织/地点/事件)
  ├─ 情感分析 (正面/负面/中性)
  ├─ 关系图谱 (实体间关联)
  ├─ 趋势检测 (突发/异常/周期)
  ├─ 多语翻译 (中/英/日/韩/俄/阿)
  └─ AI 简报自动生成 (🆕 TrendRadar)
       └─ 每日/每周自动生成舆情简报，推送关键词<用户定义>
       │
       ▼
分析层
  ├─ 意图分析 → 5大力量中心态势评估
  ├─ 决策内核 → 6变量穷举可能情景
  └─ 风险评分 → 0-100 风险指数
       │
       ▼
输出层
  ├─ 实时态势看板 (Markdown/HTML)
  ├─ 预警推送 (企微/飞书/Telegram/邮件/钉钉/ntfy/bark/slack) 🆕
  ├─ 日报/周报自动生成
  └─ 舆情分析深度报告 (含多平台对比、情感趋势曲线)
```

---

## TrendRadar 舆情监控 (🆕 v7.5 新增)

### 触发场景
- 用户说"帮我监控XX话题/行业的舆情"
- 需要实时热点聚合和智能推送的场景
- AI 日报/周报自动生成

### 工作流程

```
用户指定关键词/主题
  │
  ├─ 多平台热点采集
  │   ├─ 聚合多个平台的实时热点
  │   ├─ 按关键词精准筛选
  │   └─ 覆盖范围: 微博/B站/知乎/头条/公众号/百度热搜
  │
  ├─ RSS 订阅监控
  │   ├─ 支持自定义 RSS 源
  │   ├─ AI 智能筛选（过滤低质量/重复内容）
  │   └─ 多语言 RSS 支持
  │
  ├─ AI 智能分析
  │   ├─ 情感分析（正面/负面/中性，含趋势曲线）
  │   ├─ 趋势预测（NLP预测下一阶段热点走向）
  │   ├─ AI 翻译（多语言内容互译）
  │   └─ 自动生成"舆情分析简报"
  │
  └─ 多渠道推送
      ├─ 微信/企微/飞书/钉钉
      ├─ Telegram/邮件
      ├─ ntfy/bark/slack
      └─ 可自定义推送时间和频率
```

### 舆情简报模板

```markdown
# [关键词] 舆情日报 - [日期]

## 热点概览
[3-5条今日最重要的相关热点]

## 情感趋势
正面: XX% | 中性: XX% | 负面: XX%
[与昨日对比的变化]

## 平台分布
| 平台 | 热度 | 主要话题 |
|------|:---:|---------|
| 微博 | 🔥🔥🔥 | ... |
| 知乎 | 🔥🔥 | ... |
| B站 | 🔥🔥🔥 | ... |

## AI 趋势预判
[基于NLP的趋势走向预测]
```

---

## Last30Days 社交媒体调研 (🆕 v7.5 新增)

### 触发场景
- "最近AI绘画圈有什么大事？" — 本质上在问"最近30天发生了什么"
- "帮我看看小红书上XX话题的趋势"
- "最近抖音在流行什么"

### 工作流程

```
用户模糊调研请求
  │
  ├─ 判断: 是否在问"What happened recently"?
  │   ├─ YES → 启动 last30days 调研流程
  │   └─ NO  → 走标准情报流程
  │
  ├─ 多平台关键词聚合
  │   ├─ WebSearch(query + "site:xiaohongshu.com" + "最近/最新")
  │   ├─ WebSearch(query + "site:douyin.com" + "最新")
  │   ├─ WebSearch(query + "site:weibo.com" + "热搜")
  │   ├─ WebSearch(query + "site:zhihu.com" + "最新")
  │   └─ 微信/头条/百度联动搜索
  │
  ├─ 分析汇总
  │   ├─ 提取高频词/话题聚类
  │   ├─ 识别爆发性增长话题
  │   ├─ 跨平台话题关联分析
  │   └─ 输出"最近30天调研报告"
  │
  └─ 输出格式
      ├─ 轻量版: 3-5个关键发现（适合快速回复）
      └─ 完整版: 多平台对比 + 趋势分析 + 关键KOL
```

---

## 搜索执行策略（不再是概念，直接可执行）

### 舆情采集模板

```yaml
任务: "分析AI绘画行业本周动态"
执行:
  step1:
    工具: WebSearch
    params:
      topic: news
      query: "AI绘画 人工智能绘画 最新动态 2026"
  
  step2:
    工具: WebSearch
    params:
      query: "AI绘画行业动态"
      query_keyword_groups:
        - "Stable Diffusion SDXL 最新更新 2026"
        - "Midjourney ComfyUI 最新功能"
        - "AI绘画 行业报告 市场规模 2026"
        - "AI image generation latest news 2026"
        - "AI绘画 大模型 创业公司 融资"

  step3:
    工具: WebFetch
    目标: step1 和 step2 中排名最高的 3-5 个链接
    prompt: "提取文章中的核心事件、关键数据、涉及公司和人物、时间线"

  step4:
    工具: conversation_search
    query: "之前讨论过的AI绘画行业分析"

  step5:
    工具: ima-mcp__search_knowledge
    搜索: 知识库中相关行业报告
```

---

## 社媒爬虫矩阵（WorkBuddy 等效方案）

| 平台 | 原采集方式 | OpenGod 内置替代 | 效果 |
|------|-----------|-----------------|:--:|
| 小红书 | 笔记/评论爬虫 | WebSearch(query + "site:xiaohongshu.com") | ⚠️ 有限 |
| 抖音 | 视频/评论 | WebSearch(query + "抖音") | ⚠️ 有限 |
| B站 | 视频/评论 | WebFetch(B站链接) | ✅ |
| 微博 | 帖子/评论 | WebSearch(query + "site:weibo.com") | ✅ |
| 知乎 | 问答/文章 | WebSearch(query + "site:zhihu.com") | ✅ |
| 百度贴吧 | 帖子/回复 | WebSearch(query + "site:tieba.baidu.com") | ✅ |
| Twitter/X | 推文 | WebSearch(query + "twitter") | ⚠️ |
| Reddit | 帖子/评论 | WebSearch(query + "site:reddit.com") | ✅ |
| GitHub | 仓库/Issue | WebSearch(query + "github") | ✅ |
| RSS | 订阅源 | WebFetch(RSS URL) | ✅ |

---

## 情报分析标准模板

```markdown
# [主题] 情报日报 - [日期]

## 态势总览
风险等级: 🟢低 / 🟡中 / 🔴高
关键变化: [一句话总结最重要的变化]

## 五力分析 (静态拓扑)
| 力量中心 | 当前状态 | 趋势 | 关键信号 |
|---------|:------:|:---:|---------|
| 公众情绪 | 🔴负面 | ↑ | [来源: WebSearch舆情] |
| 政策走向 | 🟡中性 | → | [来源: 官方渠道] |
| 市场反应 | 🟢正面 | ↑ | [来源: westock-data] |
| 竞品动态 | 🟡关注 | → | [来源: WebFetch竞品站] |
| 技术风险 | 🟢低 | → | [来源: GitHub/技术社区] |

## 能量流转分析 (动态流转)
- 能量从 [来源] 流向 [目标]
- 卡点: [哪个环节能量停滞]
- 势能差: [最大的驱动力在哪]

## 关键情报
| # | 来源 | 摘要 | 置信度 | 影响评分 |
|---|------|------|:-----:|:------:|
| 1 | WebFetch(URL) | 摘要 | 高/中/低 | 8/10 |
| 2 | WebSearch | 摘要 | 高/中/低 | 6/10 |
| ... |

## 状态空间全景
- 选定6变量: [变量1/变量2/.../变量6]
- 当前状态: [状态名]
- 最优状态: [状态名] → [为什么]
- 路径: [如何从当前状态走到最优状态]

## 行动建议
| 优先级 | 行动 | 依据 | 时效 |
|:-----:|------|------|:--:|
| P0 | [立即执行] | [来源] | 24h内 |
| P1 | [本周执行] | [来源] | 本周 |
| P2 | [观察] | [来源] | 持续 |
```

---

## 在 OpenGod 中的执行方式

```
用户说"分析XX行业动态" / "XX舆情如何" / "最近XX发生了什么?"
  │
  ├─ 含"最近/最新/近日/what's happening"关键词?
  │   └─ YES → last30days 社交媒体调研流程（轻量快速）
  │
  ├─ 含"监控/跟踪/关注XX动态"?  
  │   └─ YES → TrendRadar 舆情监控流程（持续监控+推送）
  │
  └─ 标准情报 → 走完整情报分析
  │
  ▼
第1步: 启动搜索 (Agent-Reach 路由)
  ├─ WebSearch × 2 (一次通用 + 一次多角度)
  └─ WebFetch × N (高价值链接)
  │
  ▼
第2步: 数据汇集
  ├─ 结构化数据: westock/neodata (如涉及金融)
  ├─ 历史参考: conversation_search
  └─ 知识库: ima-mcp/lexiang
  │
  ▼
第3步: 意图分析
  ├─ 静态拓扑: 画出5大力量中心
  └─ 动态流转: 追踪能量流转路径
  │
  ▼
第4步: 状态空间穷举
  └─ 锁定6变量 → 穷举状态空间 → 选出最优状态
  │
  ▼
第5步: 输出报告
  └─ 按标准模板输出情报日报 / 舆情简报
  │
  ▼
第6步: 沉淀
  └─ self-improving-agent 记录经验 / 如果含"监控"则设置持续推送
```

---

_版本: v3.0 (2026-07-06) — 新增 TrendRadar 舆情监控 + last30days 社交媒体调研_
