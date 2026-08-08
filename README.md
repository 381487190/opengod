# OpenGod v12.1 — AI 智能体增强引擎

> **哪怕是最垃圾的大模型，配上这个技能也能成为最强的大脑。**
> 架构：0克制 → 1意图 → 2路由 → 4裂变 → 6执行 → 8并行 → 9裁判 → 64聚合 + 7层自进化。

## 快速开始（0 安装）

```bash
git clone https://github.com/381487190/opengod.git
# WorkBuddy:  对话输入 /opengod
# Claude Code: cp SKILL.md .claude/skills/
# Cursor:      添加到 Cursor Rules
# 任何 AI:     把 SKILL.md 内容复制到系统提示词
```

## 一句话学完

| 你想做什么 | 说这句 |
|-----------|--------|
| 搜东西 | "搜/查一下/分析一下 [话题]" |
| 写文章 | "写一篇关于[主题]的文章" |
| 做视频 | "做视频/漫剧 [剧本]" |
| 写小说 | "写小说/网文 [题材]" |
| 审查代码 | "审查/检查代码 [路径]" |
| 安全审计 | "安全审计/扫描 [项目]" |
| 设计UI | "设计/优化 [页面]" |
| 深度测试 | "跑个分/压力测试" |
| 进化状态 | "学了什么/状态" |

## 给开发者：创建自己的模块

1. 在 `modules/` 下创建 `xxx.md`（格式：触发条件 + 执行流程 + 输出格式）
2. 在 `modules/INDEX.md` 注册
3. 在 `SKILL.md` 触发词路由表添加触发词

进化数据：`evolution-data/`（routing-rules / skill-combos / personality-map / error-patterns / performance / evolution-log）。

## 目录速览

```
SKILL.md              # 运行卡（轻量，首轮加载）
modules/INDEX.md      # 43模块索引（命中才读）
modules/*.md          # 模块实现（懒加载）
agents/agency/        # 248 专业人格（按需单文件读）
skills/               # 子技能（ai-manju-studio / seedance / real-engineering）
references/           # 参考语料（按需读）
scripts/              # 执行脚本（按需跑）
evolution-data/       # 自进化数据（运行时写入）
engine/data/kb.db     # 自愈基准库（SQLite）
```

## 变更记录（最近）

- **v12.1** (2026-08-08): WorkBuddy 轻量运行卡版 — SKILL.md 36KB→11KB(-70%)、INDEX.md 18KB→6KB，改指针式懒加载，模块内容零改动。备份：`.backup-optimize-20260808/`。
- v12.0 (2026-08-05): 术语现代化（河洛引擎→意图引擎），告别"算卦"误读。

## License

MIT — 自由使用、修改、商用。
