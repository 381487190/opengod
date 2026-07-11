# Document Intelligence 文档智能解析 — 原生模块

来源融合: MinerU(#60K stars) + markitdown(#107K stars) + PaddleOCR(#76K stars) + WorkBuddy Read

---

## 核心理念

> PDF/Word/Excel/图片/网页 → WorkBuddy 都能"看懂"。markitdown(微软)、MinerU(开放数据实验室)、PaddleOCR(百度) 三大项目证明了文档智能解析是 Agent 感知能力的基石。

---

## 文档类型 → 处理工具映射

| 文档格式 | 处理工具 | 能力 |
|---------|---------|------|
| .md / .txt | Read 直接读取 | 原生格式，无需转换 |
| .html / .htm | Read 直接读取 | 自动提取文本 |
| .pdf | Read (内置PDF解析) | 逐页提取文本+视觉 |
| .png / .jpg / .gif | Read (多模态视觉) | 直接"看懂"图片内容 |
| .ipynb | Read (Jupyter解析) | 代码+输出全提取 |
| .csv / .json | Read + 结构化分析 | 表格/数据 |
| .docx / .xlsx | (需外部工具) | 提示: 用 pandoc 转 md 后读取 |
| 网页截图 | Read (视觉) | 直接分析截图内容 |
| 代码文件 | Read (代码高亮) | 语言感知 |

---

## 文档处理流水线

```
用户上传/引用文档
  │
  ├─ 是文本格式(.md/.txt/.html/.py等)?
  │   └─ Read(path) → 直接获取全文
  │
  ├─ 是PDF?
  │   └─ Read(path) → 逐页文本 + 视觉内容
  │       ├─ 纯文本为主 → 提取文字，结构化输出
  │       ├─ 表格为主 → 提取为 Markdown 表格
  │       └─ 图片为主 → 多模态分析图片内容
  │
  ├─ 是图片(.png/.jpg)?
  │   └─ Read(path) → 多模态视觉理解
  │       ├─ 文档截图 → 提取文字、表格、布局
  │       ├─ 照片 → 描述内容
  │       └─ 图表 → 分析数据趋势
  │
  ├─ 是网页?
  │   └─ WebFetch(URL) → 提取纯文本
  │       或 Read(screenshot) → 视觉理解
  │
  └─ 是Office文档(.docx/.xlsx)?
      └─ 提示: 建议用户转为 .pdf 或 .md 后处理
         或使用 pandoc 转换
```

---

## MinerU 精华融入 — PDF 全链路解析

从 MinerU 汲取的 PDF 处理模式：

```
PDF 解析五步法:

Step 1: 版面分析
  → 识别: 标题/正文/表格/图片/页眉页脚
  → 工具: Read (WorkBuddy 内置)

Step 2: 文字提取
  → OCR 所有文字区域
  → 保留: 字体/大小/加粗/斜体信息

Step 3: 表格提取
  → 识别表格结构
  → 输出: Markdown 表格格式

Step 4: 图片提取
  → 提取嵌入图片
  → 分析: 图表/照片/示意图

Step 5: 结构化输出
  → 保留层级: H1→H2→H3
  → 保留引用: blockquote
  → 保留列表: ul/ol
  → 输出格式: Markdown
```

---

## markitdown 精华融入 — 万物皆可 Markdown

从微软 markitdown 汲取的转换哲学：

```
一切格式 → Markdown (通用中间格式)

PDF → Markdown  [Read 内置]
DOCX → Markdown [pandoc]
XLSX → Markdown [pandoc 或 Read CSV]
PPTX → Markdown [pandoc]
HTML → Markdown [Read 直接]
图片 → Markdown (描述文本) [Read 视觉]
网页 → Markdown [WebFetch]
```

**为什么 Markdown?**
- LLM 最擅长理解的格式
- 保留结构信息（标题/列表/表格）
- 跨平台通用
- 可以直接嵌入 prompt

---

## PaddleOCR 精华融入 — 多语言识别

从 PaddleOCR(76K stars) 汲取的 OCR 能力映射：

| 场景 | 原始能力 | OpenGod 替代 |
|------|---------|-------------|
| 中文文档 | PaddleOCR 中英文 | Read (WorkBuddy 多模态) |
| 90+语言 | PaddleOCR 多语 | Read (自动检测) |
| 表格识别 | PaddleOCR 结构分析 | Read (视觉理解) |
| 版面分析 | PaddleOCR 布局检测 | Read (PDF解析) |
| 手写体 | PaddleOCR 手写识别 | Read (视觉理解) |

---

## 知识提取模板

处理文档后，按此模板输出：

```markdown
# 文档分析报告

## 基本信息
- 文件名: [name]
- 格式: [pdf/docx/图片/网页]
- 页数/大小: [n页 / X MB]
- 主要语言: [中文/英文/混合]

## 内容摘要
[3-5句话概括核心内容]

## 关键发现
1. [发现1] (来源: 第X页/段落Y)
2. [发现2]
...

## 数据结构
[如有表格/数据 → 提取为 Markdown 表格]

## 行动建议
1. [基于文档内容的下一步]
...

## 原始文件
[文件路径]
```

---

## 在 OpenGod 中的执行方式

```
用户说"看下这个文档" / "分析这个PDF" / "这图里写了什么"
  │
  ├─ 给了文件路径?
  │   └─ Read(file_path) → 自动解析 → 按知识提取模板输出
  │
  ├─ 给了URL?
  │   └─ WebFetch(URL) → 提取内容 → 结构化输出
  │
  ├─ 给了截图?
  │   └─ Read(screenshot_path) → 视觉理解 → 输出分析
  │
  └─ 问"能做OCR吗"?
      └─ YES → Read 已内置多模态理解，直接处理
```

---

_版本: v1.0 (2026-07-02) — 融合 MinerU + markitdown + PaddleOCR 文档智能解析_
