# Academic Writing 学术写作 — 原生模块

来源融合: 学术写作最佳实践 + autoresearch + content-factory

> 从选题到投稿，全流程 AI 辅助学术写作。

---

## 学术写作流水线

```
选题调研 → 文献综述 → 论文撰写 → 格式排版 → 查重优化
   │          │          │          │          │
   ▼          ▼          ▼          ▼          ▼
Agent-Reach  content-factory academic academic academic
(搜索文献)   (综述写作)   (正文撰写)  (排版)    (降重)
```

---

## 场景路由

```
用户说"写论文" / "文献综述" / "学术文章"
  │
  ├─ 选题阶段
  │   └─ Agent-Reach → 搜索研究现状 → 识别研究空白
  │
  ├─ 文献综述
  │   ├─ WebSearch → 搜集相关文献
  │   ├─ WebFetch → 提取关键信息
  │   └─ content-factory → 生成综述文章
  │
  ├─ 正文撰写
  │   ├─ content-factory → 按学术结构生成
  │   └─ academic-writing → 学术规范约束
  │
  ├─ 格式排版
  │   ├─ APA / MLA / Chicago → 自动格式化
  │   └─ 参考文献 → 自动生成
  │
  └─ 查重优化
      └─ 同义改写 → 保持原意但降低重复率
```

---

## 论文章节结构模板

```markdown
# [论文标题]

## 摘要 (Abstract)
- 研究背景(1-2句)
- 研究目的(1句)
- 研究方法(1-2句)
- 主要发现(2-3句)
- 研究意义(1句)
- 关键词: 3-5个

## 1. 引言 (Introduction)
- 研究背景与问题提出
- 文献回顾与现存缺口
- 研究目的与意义
- 论文结构概述

## 2. 文献综述 (Literature Review)
- 主题1: 现有研究梳理
- 主题2: 研究的演变
- 主题3: 存在的争议
- 研究空白总结

## 3. 研究方法 (Methodology)
- 研究设计
- 数据来源与样本
- 分析方法
- 研究局限性

## 4. 结果与分析 (Results)
- 描述性统计
- 主要发现
- 图表展示
- 结果解读

## 5. 讨论 (Discussion)
- 与文献对比
- 理论贡献
- 实践意义
- 研究局限

## 6. 结论 (Conclusion)
- 研究总结
- 核心贡献
- 未来研究方向

## 参考文献 (References)
[自动按APA/MLA/Chicago格式生成]
```

---

## 文献引用管理

### 引用格式自动转换

```
输入: "张三在2025年的研究中发现..."
  ↓
  APA:    (Zhang, 2025)
  MLA:    (Zhang 25)
  Chicago: Zhang (2025)
```

### 参考文献自动生成

```markdown
## References

[1] Author, A. A., & Author, B. B. (Year). Title of article. 
    Journal Name, Volume(Issue), pages. DOI

[2] Author, C. C. (Year). Title of book. Publisher. 

[3] Organization. (Year). Title of report (Report No. XXX). URL
```

---

## 学术规范约束

### 写作规范检查

```
AI 生成学术内容时自动检查:
  ✓ 无主观臆断 → 所有观点需有引用支持
  ✓ 无夸大表述 → "革命性"、"前所未有" 等禁用
  ✓ 数据准确性 → 数字需标注来源
  ✓ 逻辑连贯性 → 段落间有过渡句
  ✓ 术语一致性 → 同一概念用同一术语
  ✓ 避免AI味 → 去除"首先其次最后"等模板句式
```

### 学术诚信声明

```
每条AI生成内容附带:
  ⚠️ 本文由AI辅助生成，建议:
    1. 核实所有引用来源
    2. 根据具体研究数据调整分析和结论
    3. 在最终提交前进行人工审校
    4. 按所在机构要求添加AI使用声明
```

---

## 不同学科模板

### 自然科学 (理工科)

```
结构: IMRaD (Introduction-Methods-Results-Discussion)
重点: 实验设计、数据准确、可复现性
图表: 流程图、折线图、柱状图、散点图
引用: APA / IEEE
```

### 社会科学 (人文社科)

```
结构: 理论框架-文献综述-案例分析-讨论
重点: 理论建构、案例深度、逻辑论证
图表: 概念框架图、对比表、关系图
引用: APA / Chicago
```

### 商业管理 (MBA/商科)

```
结构: 问题-分析-方案-实施-评估
重点: 实用性、数据驱动、可操作性
图表: 波特五力、SWOT、平衡计分卡
引用: APA / Harvard
```

---

## 常见学术写作场景

| 场景 | 工具链 | 产出 |
|------|--------|------|
| 文献综述 | Agent-Reach + WebFetch + content-factory | 5000字综述 |
| 开题报告 | 以上 + 方法设计 | 完整开题报告 |
| 期刊论文 | academic-writing 全流程 | 8000字论文 |
| 学位论文 | 分章节迭代 | 3-5万字 |
| 会议摘要 | academic-writing 精简 | 300字摘要 |
| 研究计划 | 模板 + 预算表 | 完整计划书 |
| 学术PPT | content-factory + ui-ux-skill | 学术演讲PPT |

---

## 与已有模块的分工

| 文献搜索 | agent-reach.md (WebSearch/学术topic) |
| 深度阅读 | document-intelligence.md (论文PDF解析) |
| 内容生成 | content-factory.md (长文写作) |
| 学术规范 | academic-writing.md 🆕 (引用/格式/降重) |
| 数据分析 | data-science.md (图表/统计) |
| 可视化 | show_widget (图表/关系图) |

---

_版本: v1.0 (2026-07-02) — AI辅助学术写作全流程_
