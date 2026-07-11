# Agent-Reach 全网感知系统 v3.0 — Scrapling 增强版

> 把 Agent 装上"眼睛+耳朵"——不仅能搜，还知道去哪搜、怎么搜、搜完怎么验证

来源融合: Agent-Reach + WorkBuddy 内置搜索工具 + ima-mcp + lexiang
+ **Scrapling v8.5** (★30K) — 自适应AI爬虫框架

---

## 搜索工具路由表（决策树）

遇到搜索需求时，按此路由表选择工具，**不要猜，直接查表**：

```
用户想要搜索/查找什么？
  │
  ├─ 金融数据（股票/基金/指数/板块/宏观/财报/汇率/大宗商品）
  │   ├─ A股/港股/美股行情 → westock-data skill
  │   ├─ 选股/选基/筛选 → westock-tool skill
  │   ├─ 自然语言问股/问基 → neodata-financial-search
  │   ├─ 金融分析/投资决策 → wb-finance-skill (总入口)
  │   └─ 补充信息 → WebSearch(topic: finance/news)
  │
  ├─ 知识库文档（私有/团队/企业知识）
  │   ├─ ima 个人知识库 → ima-mcp__search_knowledge
  │   ├─ lexiang 企业知识库 → lexiang skill (先读 lexiang-search 子模块)
  │   └─ 知识库列表 → ima-mcp__get_knowledge_base_list
  │
  ├─ 网页/文章/教程/公开信息
  │   ├─ 通用搜索 → WebSearch (topic: general/news/technology/programming)
  │   ├─ 深度阅读 → WebFetch (传入 URL + 提取prompt)
  │   ├─ 学术/论文 → WebSearch(topic: academic)
  │   ├─ 医疗/法律 → WebSearch(topic: medical/legal)
  │   └─ 多角度搜索 → WebSearch(query_keyword_groups: ["角度1","角度2","角度3"])
  │
  ├─ 历史对话/过去的决策
  │   └─ conversation_search (搜索所有历史对话记录)
  │
  ├─ 代码/开源项目
  │   ├─ GitHub 搜索 → GitHub MCP (如已连接)
  │   ├─ 一般代码搜索 → WebSearch(query + "github")
  │   ├─ 本地代码库 → Grep / Glob / codebase-memory MCP
  │   └─ cc-haha 源码 → cc-haha-codex skill
  │
  ├─ 多媒体内容
  │   ├─ 图片/截图中的信息 → Read (直接查看)
  │   ├─ PDF 文档 → Read (PDF解析)
  │   ├─ ima 多媒体 → ima-mcp__fetch_media_content
  │   └─ 视频/音频 → yt-dlp + WebFetch (字幕) 或提示用户提供文本
  │
  └─ 社交媒体/舆情/实时热点
      ├─ 中文热点 → WebSearch(query + "site:weibo.com" 或 query + "热搜")
      ├─ 英文热点 → WebSearch(topic: news, query + "twitter reddit")
      ├─ 行业动态 → WebSearch(topic: news, query + "最新" + 关键词)
      └─ 技术动态 → WebSearch(topic: technology, query + "2026")
```

---

## WebSearch 高级策略

### Topic 参数选择规则

| 搜索场景 | topic 参数 | query 示例 |
|---------|-----------|-----------|
| 实时新闻/热点 | `news` | "AI行业最新动态" |
| 编程/开发 | `programming` | "Python async best practices" |
| 技术文档 | `documentation` | "React 19 hooks API" |
| 金融行情 | `finance` | "茅台最新财报" |
| 学术研究 | `academic` | "transformer attention mechanism" |
| 医疗健康 | `medical` | "毛囊炎最新治疗方法" |
| 法律法規 | `legal` | "个人独资企业注销流程" |
| 通用查询 | `general` (默认) | "武汉最近天气" |

### 多角度搜索（query_keyword_groups）

当需要对比、多维度分析时，使用 `query_keyword_groups` 一次覆盖多个角度：

```
示例: 调研"AI Agent 框架选型"
query: "AI agent framework comparison 2026"
query_keyword_groups:
  1. "LangChain vs AutoGPT vs CrewAI comparison 2026"
  2. "best AI agent framework 2026 benchmark"
  3. "AI Agent框架 对比 评测 2026"
  4. "LangGraph MetaGPT OpenManus comparison"
  5. "AI Agent 开发框架 选型指南"
```

### 搜索可信度分级

```
优先级（来源可信度）:
  L0 (最高): 官方文档/政府网站/学术论文
  L1: 知名技术媒体(GitHub官方/StackOverflow/O'Reilly)
  L2: 主流媒体(新浪财经/东方财富/华尔街见闻)
  L3: 个人博客/社区论坛(知乎/掘金/CSDN) — 需交叉验证
  L4: 社交媒体(微博/小红书/抖音) — 仅作舆情参考，不引用为事实
  L5 (最低): AI生成内容/未署名的聚合站 — 需多次验证
```

---

## WebFetch 深度阅读策略

### 使用时机
- WebSearch 返回了感兴趣的链接
- 需要提取页面的详细数据
- 需要阅读完整文章而非摘要

### Prompt 模板

```
获取网页内容时，prompt 按需使用以下模板:

"提取文章的核心观点和关键数据，忽略广告和导航栏"
"提取所有数字、日期、百分比和统计数据"
"提取技术文档中的 API 参数和用法示例"
"总结这篇文章的论点，保留原文中的引用和来源"
"提取页面上所有产品名称、价格和功能对比"
```

---

## 信息采集三阶段流水线

```
Phase 1: 快速扫描 (Broad)
  目标: 用最少时间了解领域全貌
  方法: WebSearch × 1 (topic匹配) + WebSearch × 1 (query_keyword_groups)
  产出: 领域关键词列表 + 核心话题 + 主要信息源
  时限: 2轮搜索

Phase 2: 深度挖掘 (Deep)
  目标: 对关键子话题逐一下钻
  方法: 针对每个关键词 → WebSearch + WebFetch(最佳结果)
  产出: 详细数据 + 分析框架 + 引用来源
  时限: 每子话题2-3轮

Phase 3: 交叉验证 (Verify)
  目标: 确保信息准确
  方法: 
    - 关键数据至少2个独立来源
    - 金融数据用 westock-data 二次确认
    - 日期/数字对比至少3个来源
  产出: 标注置信度的最终报告
```

---

## 融合已有技能的执行规则

### 金融类搜索：强制走专业工具

```
规则: 凡是涉及股票代码(600xxx/000xxx/300xxx)、基金代码(159xxx/510xxx)、
     板块名称、宏观经济指标的搜索，不得直接用 WebSearch
     
正确路径:
  westock-data → 获取结构化行情/财报/估值
  neodata-financial-search → 自然语言转数据查询  
  wb-finance-skill → 综合金融分析
  WebSearch → 仅用于补充舆情/新闻/讨论
```

### 知识库搜索：优先查内部再查外部

```
规则: 先查 ima-mcp 和 lexiang，无结果才去 WebSearch

正确路径:
  1. ima-mcp__search_knowledge → "我要找关于XXX的知识"
  2. lexiang_search → 搜索企业知识库
  3. conversation_search → "之前有没有讨论过XXX"
  4. WebSearch → 最后才查公共网络
```

### 历史经验搜索：先查记忆

```
规则: 不确定是否做过某件事时，先查历史对话

正确路径:
  1. conversation_search(query: "XX话题的历史讨论")
  2. 本地 learnings/ 目录
  3. WorkBuddy 工作日志 memory/YYYY-MM-DD.md
```

---

## 多源交叉验证矩阵

| 信息类型 | 最少来源数 | 推荐来源组合 | 不信任来源 |
|---------|:--------:|------------|-----------|
| 金融数据 | 3 | westock-data + neodata + WebSearch | 贴吧/微信群 |
| 技术方案 | 2 | 官方文档 + GitHub Issues + StackOverflow | AI生成文章 |
| 新闻事件 | 3 | 官媒 + 主流媒体 + 第三方 | 标题党/聚合站 |
| 医疗建议 | 3 | 权威医学网站 + 临床指南 + 医生咨询 | 偏方/广告 |
| 法律信息 | 2 | 官方法规 + 专业律所解读 | 自媒体解读 |
| 产品价格 | 2 | 官网 + 第三方比价平台 | 非授权渠道 |

---

## 常见搜索场景速查

| 用户问什么 | 用什么工具 | 参数 |
|-----------|-----------|------|
| "茅台今天股价多少" | westock-data | — |
| "帮我选一只高股息ETF" | westock-tool | — |
| "最近有什么AI新闻" | WebSearch | topic:news |
| "对比LangChain和LlamaIndex" | WebSearch | query_keyword_groups |
| "我之前怎么配的Nginx" | conversation_search | — |
| "这个PDF里写了什么" | Read | file_path |
| "搜一下知识库里有没有XXX" | ima-mcp | — |
| "乐享里有没有YYY的文档" | lexiang | — |
| "这个网页内容提取" | WebFetch | URL |
| "GitHub上有没有XXX项目" | WebSearch | query + "github" |
| "分析宁德时代" | wb-finance-skill | — |
| "看下这张图" | Read | 图片路径 |

---

## 执行顺序铁律

```
1. 金融 → 专业工具 > WebSearch
2. 知识库 → 内部搜索 > 公共搜索
3. 历史 → 对话搜索 > 从头搜
4. 关键数据 → 交叉验证 > 单源引用
5. 不确定 → 标注置信度 > 假装确定
```

---

---

## Scrapling 自适应爬虫 (🆕 v8.5 新增)

> **融合**: dorisoy/Scrapling (★30K) — 自适应AI爬虫框架
> **定位**: 当 WebFetch 不够（被反爬/需动态渲染/要大规模采集）时，上 Scrapling
> **核心差异**: 自带反反爬、自适应元素跟踪、MCP Server、Spider 爬虫框架

### 与现有工具的定位

| 维度 | WebFetch | Scrapling 🆕 | agent-browser |
|------|:--------:|:------------:|:------------:|
| 定位 | 轻量级内容提取 | **生产级爬虫框架** | 浏览器操作 |
| 反爬能力 | 无 | ✅ TLS指纹/Cloudflare/代理轮换 | ✅ 真实浏览器 |
| 动态渲染 | ❌ | ✅ Playwright驱动 | ✅ |
| 自适应 | ❌ | ✅ auto_save/adaptive | ❌ |
| 大规模采集 | ❌ | ✅ Spider框架+并发+断点续传 | ❌ |
| MCP集成 | ❌ | ✅ 内置MCP Server | ❌ |
| 速度 | ⚡极快 | 🚀 快（带反爬优化） | 🐢 最慢 |

### 使用方式

```python
# 方式1: 极简 — Scrapling CLI 一行命令
# scrapling extract stealthy-fetch https://example.com output.md

# 方式2: Python 库 — 轻量采集
from scrapling import StealthyFetcher
p = StealthyFetcher.fetch('https://example.com')
title = p.css('h1').text

# 方式3: 自适应采集（网站结构变了也能自动找）
products = p.css('.product-card', auto_save=True)
# 几周后网站改版了...
products = p.css('.product-card', adaptive=True)  # 自动重新定位

# 方式4: 大规模 Spider（支持并发+断点续传+代理轮换）
from scrapling import Spider
class MySpider(Spider):
    start_urls = ['https://example.com/products']
    def parse(self, response):
        for product in response.css('.item'):
            yield product.text
```

### 在 OpenGod 中的执行方式

当遇到以下场景时，优先用 Scrapling 代替 WebFetch:

```
需要"爬数据" / "抓取" / "采集" / "批量" + 网页?
  │
  ├─ 被反爬了(403/Cloudflare)?
  │   └─ Scrapling StealthyFetcher（自带反爬绕行）
  │
  ├─ 需要大规模采集(>100页)?
  │   └─ Scrapling Spider（并发+断点续传）
  │
  ├─ 网站内容动态加载(JS渲染)?
  │   └─ Scrapling DynamicFetcher（Playwright驱动）
  │
  ├─ 网站经常改版?
  │   └─ Scrapling auto_save/adaptive（自适应元素追踪）
  │
  └─ 只需要读一篇文章/看一个页面?
      └─ WebFetch（最快，别用Scrapling杀鸡用牛刀）
```

---

_版本: v3.0 (2026-07-06) — 新增 Scrapling(★30K) 自适应爬虫，增强反爬/动态渲染/大规模采集能力_
