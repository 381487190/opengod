# OpenGod 智商增强引擎（v12, engine/）

给任何大模型外挂"任务调度 + 智商增强"的工程实现。模型无关（OpenAI 兼容），
默认走 agnes-2.5-flash（SSH 隧道 → 服务器 8899 代理 → apihub.agnes-ai.com）。

## 五层架构落地状态

| 层 | 文件 | 状态 |
|---|---|---|
| L1 采样层 | `sampler.py` | ✅ best_of_n / self_consistency（默认 diverse=False） |
| L2 验证层 | `verifier.py` | ✅ 六种外部验证：exec_python/exact/contains/json_valid/regex/count |
| L3 搜索层 | — | ⏳ 未实施（复杂推理任务用，当前评测集不需要） |
| L4 知识库 | `kb.py` | ✅ SQLite FTS5：43 模块 → 428 知识块，BM25 按需检索注入 |
| L5 进化闭环 | `eval/evolve.py` | ✅ 评测历史 → 失败模式 → evolution-data 反哺 |

## 快速使用

```bash
# 1. 建知识库（模块文档 → FTS5）
python kb.py build
python kb.py query "股票分析"        # 检索测试
python kb.py inject "写一篇SEO文章"   # 输出注入块

# 2. 跑基准（三模式对比）
python eval/run_benchmark.py --mode all                # 全量 20 任务
python eval/run_benchmark.py --mode all --limit 8      # 冒烟
python eval/run_benchmark.py --ids math_dice,fmt_mysql # 聚焦指定任务
python eval/run_benchmark.py --mode sampling --diverse # 多样性采样实验

# 3. 进化闭环（分析 results/*.json → evolution-data/）
python eval/evolve.py
```

## 配置（config.json）

- `llm.base_url` — 模型端点。默认 `http://127.0.0.1:18899/v1`（本地 SSH 隧道）
- `llm.models` — 模型列表，失败自动回退
- `benchmark.max_retries` — 增强层最大重试次数（默认 3）
- `benchmark.temperature` — 生成温度

## 模型链路（重要）

```
本机 llm.py → http://127.0.0.1:18899（SSH 隧道）
             → 服务器 64.90.12.213:8899（agnes 代理，10 密钥轮询）
             → apihub.agnes-ai.com
```

- 隧道工具：`tools/tunnel.py`（paramiko，keepalive 30s + 自动重连）
- 启动隧道：`python tools/tunnel.py`（后台常驻）
- ⚠️ agnes 直连 apihub 会被 430 封禁；OmniRoute 容器链路不稳——**隧道直连 8899 是最稳路径**

## 实测成绩（agnes-2.5-flash，20 任务）

| 模式 | 正确率 | 机制 |
|---|---|---|
| 裸跑 | 85-90% | 单次生成 |
| 采样（Best-of-N,N=3） | 90% | 多路生成+验证器选优（对同质候选无增益） |
| 增强（验证-重试≤3） | **100%** | 生成→验证→反馈重试（最强单层） |

关键结论：验证-重试 > 纯采样；Best-of-N 的价值取决于候选多样性（适合推理/创意任务）。
