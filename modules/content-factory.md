# 内容工厂引擎 v2.0 — 融合版

来源融合: MoneyPrinterTurbo(#23) + autoresearch(#26) + agnes-cms-publisher + agnes-image-gen

---

## 批量内容生产流水线（wanzhan.fun 日产3000篇专用）

```
Phase 1: 关键词挖掘
  源: WebSearch(百度/Google长尾词) + 5118 + 爱站
  输出: 每日100个高价值关键词

Phase 2: 模板匹配
  文章类型:
    ├─ 教程型 (how-to)
    ├─ 盘点型 (top-list)
    ├─ 对比型 (vs)
    ├─ 深度型 (ultimate guide)
    └─ 新闻型 (news brief)
  每个关键词 → 匹配最佳类型

Phase 3: AI 生成（并行100路）
  Prompt 模板:
    [角色] + [内容类型] + [关键词] + [结构要求] + [风格约束]
  
  质量检查:
    字数 > 800? ✓
    原创度 > 70%? ✓
    可读性 > 60? ✓
    至少3个小标题? ✓

Phase 4: 自动配图
  调用链: agnes-image-gen → 生成封面图 → GitHub图床(jsDelivr CDN) → 插入文章
  技能: agnes-image-gen (文生图 agnes-image-2.1-flash)
  质量: 1024×768, 与文章主题匹配

Phase 5: SEO 发布
  title/description/keywords → CMS发布 → 百度推送 → sitemap更新
```

---

## agnes-cms-publisher 专用流水线

当用户说"发文章、写教程、AI美女、批量发文、定时发文章"时，**直接调用 agnes-cms-publisher 技能**，它已经内置了完整的：

```
SD提示词引擎 → agnes-image-gen 文生图 → GitHub图床(jsDelivr CDN) → 写教程文章 → CMS发布

不要重复造轮子！下面这些场景直接交给 agnes-cms-publisher:
  ✅ AI美女写真图文章
  ✅ 提示词教程
  ✅ SD工作流教学
  ✅ 批量定时发文
  ✅ 写真图+文章配套发布
```

## Content-Factory vs agnes-cms-publisher 分工

| 场景 | 用哪个 | 原因 |
|------|--------|------|
| AI美女写真教程 | **agnes-cms-publisher** | 内置SD提示词引擎 + 图床 + CMS |
| 通用SEO文章（无配图） | Content-Factory | 纯文本批量生成 |
| 技术教程（需代码块） | Content-Factory | 复杂格式化 |
| 图文混合内容 | **agnes-cms-publisher** | 图→文→发布一条龙 |
| GEO优化文章（日产3000篇） | Content-Factory | 批量关键词+模板 |
| 单篇精品深度文 | Content-Factory | 需要研究调研 |

---

## 素材采集工具链

| 需求 | 工具 |
|------|------|
| 热点话题 | WebSearch(topic: news) |
| 技术资料 | WebSearch(topic: technology) |
| 金融数据 | westock-data / neodata |
| 竞品分析 | WebFetch(竞品URL) |
| 知乎讨论 | WebSearch(query + "site:zhihu.com") |
| GitHub 项目 | WebSearch(query + "github") |
| 知识库参考 | ima-mcp / lexiang |

---

## autoresearch 自主调研引擎

```
调研循环:
  1. 接收研究主题
  2. WebSearch 多角度搜索 (query_keyword_groups)
  3. WebFetch 阅读并提取关键信息
  4. 交叉验证（至少2个独立来源）
  5. 发现新线索 → 扩展搜索
  6. 信息饱和 → 停止 (连续3轮无新信息)
  7. 生成结构化报告

饱和判断:
  连续3轮 WebSearch 无新信息 → 信息饱和 → 停止调研
```

---

## 在 OpenGod 中的执行方式

### 内容生产请求路由

```
用户说"写文章/发内容/做教程"
  │
  ├─ 涉及AI美女/写真/提示词?
  │   └─ YES → 加载 agnes-cms-publisher 技能执行
  │
  ├─ 涉及配图(非美女类)?
  │   └─ YES → Content-Factory 文字 + agnes-image-gen 配图
  │
  ├─ 纯文本/SEO/GEO?
  │   └─ YES → Content-Factory 批量流水线
  │
  └─ 需要调研?
      └─ YES → autoresearch 循环 → Content-Factory 写作
```

### 执行流程

1. 判断内容类型 → 选择引擎
2. 小批量试产（10篇） → 质量评估 → 调参
3. 质量稳定 → 全量生产
4. 通过 workflow-engine 编排并行任务
5. 监控指标：收录率/点击率/跳出率/转化率
6. 通过 self-improving-agent 记录经验

---

## STORM 知识整理引擎 (🆕 v7.5 新增)

> **融合**: stanford-oval/storm (★28K) — LLM 知识整理系统
> **定位**: 从"写文章"升级为"构建知识体系"。当需要从大量信息中提炼结构化知识时启动。

### STORM 核心流程

STORM 的核心理念：**仿照人类研究者的方式，先写大纲 → 收集资料 → 分节填充 → 综合成文**。

```
研究主题
  │
  ├─ 阶段1: 大纲生成
  │   输入: 一句话主题
  │   输出: 结构化大纲（含章节/子章节）
  │   工具: deep-thinking.md → 多角度拆解 → 生成大纲框架
  │
  ├─ 阶段2: 多源资料收集
  │   为每个章节独立搜索:
  │   ├─ WebSearch(章节关键词 + topic=technology/general)
  │   ├─ WebFetch(高价值链接 → 提取关键信息)
  │   ├─ 多角度搜索(query_keyword_groups 覆盖不同角度)
  │   └─ 对话历史(conversation_search 看看之前讨论过什么)
  │
  ├─ 阶段3: 分节生成
  │   每节独立撰写（避免上下文窗口溢出）:
  │   ├─ 大纲+资料 → 生成该节内容
  │   ├─ 自动标注引用来源
  │   ├─ 检查信息充分性（不充分则继续搜索）
  │   └─ 每节独立优化（可读性/逻辑性/完整性）
  │
  └─ 阶段4: 综合成文
      ├─ 合并各节 → 统一风格/去重/衔接
      ├─ 添加引言+结论+参考文献
      ├─ 质量检查（完整性/准确性/可读性）
      └─ 输出: 完整知识文章（3000-8000字）
```

### 与普通写作的区别

| 维度 | 标准内容生产 | STORM 知识整理 🆕 |
|------|------------|-----------------|
| 触发场景 | SEO/批量/日常更新 | 深度研究/知识体系构建 |
| 信息源 | 1-3个关键词搜索 | 每节独立搜索(N个章节×3+源) |
| 文章长度 | 800-1500字 | 3000-8000字 |
| 引用来源 | 偶尔标注 | 每节必标注 |
| 适用内容 | 教程/盘点/对比 | 百科类/深度综述/技术白皮书 |
| 质量 | 批量合格 | 精品深度 |

### 触发器

- "帮我写一篇XX的深度文章"
- "写一份XX的完整指南/白皮书"
- "把XX话题整理成一份知识库文档"
- "写一份XX的百科式介绍"

---

_版本: v2.5 (2026-07-06) — 新增 STORM(★28K) 知识整理引擎_
