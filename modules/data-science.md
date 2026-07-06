# Data Science 数据分析 — 原生模块

来源融合: Streamlit + Pandas + Matplotlib + WorkBuddy 内置可视化能力

> 从原始数据到可视化报告，一条指令完成。

---

## 数据分析流水线

```
数据加载 → 清洗处理 → 探索分析 → 可视化 → 报告输出
   │           │          │          │         │
   ▼           ▼          ▼          ▼         ▼
  Read       Python    Python     show_widget Write
 (CSV/JSON) (pandas)  (numpy)   (Chart.js)  (HTML/MD)
```

---

## 场景路由

```
用户说"分析数据" / "画个图"
  │
  ├─ 给了数据文件?
  │   └─ Read(file) → 自动识别格式 → 加载到分析引擎
  │
  ├─ 需要获取数据?
  │   ├─ 金融数据 → westock-data / neodata
  │   ├─ 舆情数据 → WebSearch
  │   └─ 知识库数据 → ima-mcp / lexiang
  │
  ├─ 需要什么分析?
  │   ├─ 描述统计 (均值/中位数/分布)
  │   ├─ 趋势分析 (时间序列)
  │   ├─ 对比分析 (分组/差异)
  │   ├─ 相关性 (变量关系)
  │   └─ 预测 (简单回归)
  │
  └─ 需要什么图表?
      ├─ 折线图 (趋势)
      ├─ 柱状图 (对比)
      ├─ 饼图 (占比)
      ├─ 散点图 (相关性)
      ├─ 热力图 (矩阵)
      └─ 仪表盘 (综合)
```

---

## 内置分析能力

### 数据分析脚本模板

```python
import pandas as pd
import numpy as np

# 1. 加载数据
df = pd.read_csv("data.csv")

# 2. 数据概览
print(f"行数: {len(df)}")
print(f"列数: {len(df.columns)}")
print(f"缺失值: {df.isnull().sum().sum()}")
print(df.describe())

# 3. 分组分析
result = df.groupby("category").agg({
    "sales": ["sum", "mean", "count"],
    "profit": "mean"
})

# 4. 趋势分析
df["month"] = pd.to_datetime(df["date"]).dt.month
trend = df.groupby("month")["sales"].sum()

# 5. 异常检测
q1 = df["sales"].quantile(0.25)
q3 = df["sales"].quantile(0.75)
iqr = q3 - q1
outliers = df[(df["sales"] < q1 - 1.5*iqr) | (df["sales"] > q3 + 1.5*iqr)]
```

---

## 可视化图表速查

| 想表达什么 | 用什么图 | 工具 |
|-----------|---------|------|
| 变化趋势 | 折线图 | show_widget(chart) |
| 数值对比 | 柱状图 | show_widget(chart) |
| 占比分布 | 饼图/环形图 | show_widget(chart) |
| 变量关系 | 散点图 | show_widget(chart) |
| 多维关系 | 热力图 | show_widget(chart) |
| 流程/架构 | 流程图 | show_widget(diagram) |
| 层次结构 | 结构图 | show_widget(diagram) |
| 地理分布 | 地图 | Write(HTML+Leaflet) |

---

## 行业分析模板

### 电商数据分析

```markdown
# 电商日报 - [日期]

## 核心指标
- GMV: ¥XXX (环比 +X%)
- 订单量: XXX单
- 客单价: ¥XXX
- 转化率: X.X%

## 品类排行
| 品类 | 销售额 | 占比 | 环比 |
|------|--------|:--:|:--:|
| 服饰 | ¥XXX | 35% | ↑5% |
| 数码 | ¥XXX | 28% | ↓2% |

## 异常预警
- [品类A] 退货率突增 → 检查产品质量
- [地区B] 物流延迟 → 联系仓库
```

### 内容数据分析

```markdown
# 内容周报 - wanzhan.fun

## 收录率
- 本周新增: XXX篇
- 百度收录: XXX篇 (收录率 X%)
- Google收录: XXX篇

## 流量分析
- UV: XXX (环比 +X%)
- PV: XXX
- 平均停留: X分X秒
- 跳出率: X%

## 热门文章
1. [标题] — XXX PV (来源: SEO/直访/社交)
2. ...

## GEO 优化建议
- 关键词[A] 排名#3→#1，持续优化
- 关键词[B] 下降，需要更新内容
```

---

## 数据安全规则

```
处理用户数据时:
  ✓ 数据仅在内存中处理，不写入磁盘
  ✓ 分析完成后立即清除中间文件
  ✓ 不存储原始数据
  ✓ 输出报告不包含个人隐私信息
  ✓ 用户上传的CSV/Excel分析完后删除
```

---

## 在 OpenGod 中的执行方式

```
用户说"分析这个数据" → 按以下流程:

  1. Read 加载数据 → 识别格式和结构
  2. 自动生成统计概览
  3. 根据数据特征推荐分析角度
  4. 用户选择 → 执行分析
  5. show_widget 输出图表
  6. Write 输出分析报告
```

---

_版本: v1.0 (2026-07-02) — 利用 WorkBuddy 内置数据分析 + 可视化能力_
