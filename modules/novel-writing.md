# 小说创作引擎 (Novel Writing) — OpenGod 真集成模块

来源融合: **vibe-noveling (GitHub wwt87)** + 自研质量核心三件套
集成深度: 🟢 **真集成** — 6 个 Python 脚本常驻 `scripts/novel/`，可被直接调用，产出立即可用（非仅方法论借鉴）

> 把"AI 写小说"从灵感型聊天升级为**工程化写作流程**：结构化、可质检、可迭代、有知识图谱兜底。

---

## 何时使用（触发场景）

```
用户说:
  "写小说 / 写网文 / 帮我写本小说 / 写一本修仙文"
  "规划第X章 / 设计世界观 / 角色起名 / 门派起名"
  "剧情太温了，爆破一下 / 单章加戏"
  "写一章正文 / 看看进度 / 做个快照 / 管人物关系"
  → 命中 → 加载本模块 (novel-writing.md)
```

题材覆盖：男频 / 女频 / 悬疑 / 科幻 / 修仙 / 都市 / 种田 / 重生 等。

---

## 核心原则

1. **先定边界再讲故事**：每章先明确"起始状态"和"结束目标"，再写大纲。
2. **双风格撰写 + 择优合并**：正文固定切 20 个剧情点，先用「会说话的肘子」风出底稿（快节奏、临场决断），再用「大仲马」风出高光稿（精密布局、戏剧交锋），逐点择优合并为纯文字终稿。
3. **AI 味必须检测**：规划期做 7 项大纲 AI 味检测，正文期做 28 项 AI 味检测 + 虚词密度校准。
4. **知识图谱兜底**：角色 / 地点 / 势力 / 物品 / 概念全部入库，写作前后同步，杜绝人设崩塌。
5. **强制返修闭环**：用户用标记（加粗=扩写、删除线=简写、斜体=润色）反馈，每处给 3 个改写候选。

---

## 项目结构

新建小说时，在用户指定目录（默认当前工作目录）下创建：

```
<小说名>/
├── CLAUDE.md                 # 风格基线（用 modules/novel/templates/CLAUDE.md 复制并填充）
├── memory/
│   ├── _graph.json           # 知识图谱（scripts/novel/knowledge.py 维护）
│   ├── _index.json           # 索引
│   ├── entities/
│   │   ├── characters/  locations/  factions/  items/  concepts/
│   ├── past.md               # 已完成剧情摘要
│   └── future/
│       ├── 00-index.md  10-book.md  20-threads.md
│       ├── 30-volumes/  40-events/
├── chapters/
│   └── vol-01/ch-0001/
│       ├── 大纲.md  故事梗概.md  上下文.md  审阅.html
│       ├── 肘子稿.md  大仲马稿.md  正文.md
└── .snapshots/
```

---

## 工作流（按阶段执行，用户在对话中指定阶段）

加载本模块后，根据用户指令执行对应阶段。每个阶段的具体方法见对应 references 文件。每阶段结束主动展示成果，等用户确认再进下一阶段。

### 阶段 1 · 初始化 `/novel-init`
创建上面的目录结构，复制 `modules/novel/templates/CLAUDE.md` 到项目根，询问题材 / 受众（男频 / 女频）、基调、目标字数，写入 CLAUDE.md。

### 阶段 2 · 设定讨论 `/novel-discuss`
用苏格拉底式提问设计世界观、角色、物品、势力、力量体系。结论写入 `memory/entities/*` 与 `memory/future/*`，并用 `scripts/novel/knowledge.py` 入库。可调用 `/booming` 或 `/fuck-it` 分支。详细方法见 `modules/novel/references/world_design.md`。

### 阶段 3 · 全书架构 `/novel-bookplan`
用 Save the Cat 15 节拍做全书 / 分卷架构（不预设章节数）。方法见 `modules/novel/references/save_the_cat.md`，输出到 `memory/future/10-book.md`。

### 阶段 4 · 章节规划 `/novel-plan`
对某章：先定起始状态 / 结束目标 → 故事梗概（3-8 段因果链，写入 `故事梗概.md`）→ 双层大纲（剧情思路卡 + 叙述式可写场景纲要，写入 `大纲.md`，**每个场景用 `### 场景N：标题` 分隔**）→ 7 项大纲 AI 味检测 → 运行 `scripts/novel/review.py --vol <卷> --ch <章>` 生成 `审阅.html`（因果链流程图 + 纵向场景卡片）让用户确认。方法见 `modules/novel/references/ai_smell_checklist.md` 的"大纲 AI 味 7 项"。

### 阶段 5 · 撰写正文 `/novel-write`
加载 `modules/novel/references/writer_zhouzi.md` 与 `modules/novel/references/writer_dazhongma.md` 两个独立人设，按 20 剧情点细切：先以「肘子人设」生成 `肘子稿.md`（快节奏底稿），再以「大仲马人设」生成 `大仲马稿.md`（戏剧高光），逐点择优合并为 `正文.md` → 运行 `scripts/novel/consistency.py` 对照知识图谱做一致性校验 → 28 项 AI 味检测 → 虚词密度校准 → 润色。详见 `modules/novel/references/ai_smell_checklist.md`。

> 追求极致时，可将两种人设作为独立 WorkBuddy Agent（`writer-zhouzi` / `writer-dazhongma`）分别生成两份稿，再合并。

### 阶段 6 · 返修 `/novel-revise`
解析用户在 `正文.md` 上的标记（加粗=扩写、删除线=简写、斜体=润色），每处生成 3 个改写候选，由用户选定后写入。

### 阶段 7 · 同步 `/novel-sync`
返修后调用 `scripts/novel/knowledge.py` 更新知识图谱、`past.md`、`future/`。

### 辅助命令
- `/novel-knowledge`：知识图谱搜索 / 创建 / 更新（用 `scripts/novel/knowledge.py`）
- `/novel-name`：起名（用 `scripts/novel/naming.py`，8 类，带稀有度）
- `/novel-snapshot`：快照（用 `scripts/novel/snapshot.py`）
- `/novel-progress`：进度可视化（用 `scripts/novel/progress.py` 生成 HTML 饼图）
- `/booming`：剧情爆破，默认 10 套高烈度走向，≥2 套真正掀桌
- `/fuck-it`：同终点单章加戏，先过 15 种加戏方向挑 3 套必带漫画感

详见 `modules/novel/references/booming_fuckit.md`。

---

## 脚本使用（均支持 `--project <路径>` 指向小说项目目录）

脚本位于 OpenGod 内置目录 `scripts/novel/`，用绝对路径调用（Python 3.13）：

```
命名:
  python ~/.workbuddy/skills/opengod/scripts/novel/naming.py --project <小说目录> --type 人名 --count 10

知识图谱:
  python ~/.workbuddy/skills/opengod/scripts/novel/knowledge.py --project <小说目录> add \
    --type characters --name 叶秋 --attrs "{'性别':'男'}" --rels "[{'to':'王虎','type':'仇敌'}]"

快照:
  python ~/.workbuddy/skills/opengod/scripts/novel/snapshot.py --project <小说目录> save

进度:
  python ~/.workbuddy/skills/opengod/scripts/novel/progress.py --project <小说目录>
  → 生成 <小说目录>/progress.html (章节进度饼图)

一致性校验 (写完正文后必跑):
  python ~/.workbuddy/skills/opengod/scripts/novel/consistency.py --project <小说目录>
  → 扫描所有正文 vs 知识图谱，输出: 悬空关系 / 孤儿实体 / 角色提及统计

规划审阅 (规划阶段生成确认用 HTML):
  python ~/.workbuddy/skills/opengod/scripts/novel/review.py --project <小说目录> --vol vol-01 --ch ch-0001
  → 生成 <章节目录>/审阅.html (因果链流程图 + 纵向场景卡片)
```

---

## 在 OpenGod 中的执行方式

```
用户说"写小说/写网文/规划章节/角色起名/剧情爆破"
  │
  ├─ 意图=从零开本?
  │   └─ YES → 阶段1(init) → 阶段2(discuss) → 阶段3(bookplan)
  │
  ├─ 意图=规划某章?
  │   └─ YES → 阶段4(plan) → review.py 生成审阅.html → 等用户确认
  │
  ├─ 意图=写某章正文?
  │   └─ YES → 阶段5(write) → 肘子稿+大仲马稿 → 合并 → consistency.py 校验 → 28项AI味检测
  │
  ├─ 意图=起名/快照/进度/知识库?
  │   └─ YES → 对应辅助命令脚本直接执行
  │
  └─ 意图=剧情太温?
      └─ YES → /booming 或 /fuck-it (modules/novel/references/booming_fuckit.md)
```

### 与 content-factory / academic-writing 的分工

| 需求 | 用哪个 | 不用哪个 | 区分依据 |
|------|--------|---------|---------|
| 长篇小说 / 网文 / 连载叙事 | **novel-writing** | content-factory | novel-writing 管**多章连贯叙事+人物弧光+知识图谱**；content-factory 管**独立短文批量生产** |
| 单篇精品文章 / SEO / GEO | content-factory | novel-writing | content-factory 管独立成文；novel-writing 管连载体 |
| 学术论文 / 综述 | academic-writing | novel-writing | academic-writing 管引用规范；novel-writing 管虚构叙事 |
| 小说改编漫画分镜 | novel-writing(正文) → video-production(分镜) | — | 先有小说文本，再走漫剧分镜工作流 |

### 执行要点

1. 阶段之间必须等用户确认，**不要一口气跑完 7 个阶段**。
2. 写正文前必须加载两个 writer 人设，保证双风格分离。
3. 写完正文**必须跑 consistency.py**，有冲突先修再交付。
4. 每阶段成果主动展示（大纲 / 正文 / HTML 审阅），用户没说完别抢话。

---

## 参考文档索引 (🟢 真集成，随模块附带)

| 文件 | 内容 |
|------|------|
| `modules/novel/references/save_the_cat.md` | Save the Cat 15 节拍全书架构法 |
| `modules/novel/references/ai_smell_checklist.md` | 大纲 AI 味 7 项 + 正文 AI 味 28 项 + 虚词密度校准 |
| `modules/novel/references/world_design.md` | 苏格拉底式世界/角色/势力设计法 |
| `modules/novel/references/booming_fuckit.md` | 剧情爆破 / 单章加戏方法论 |
| `modules/novel/references/writer_zhouzi.md` | 「会说话的肘子」风人设规范 |
| `modules/novel/references/writer_dazhongma.md` | 「大仲马」风人设规范 |
| `modules/novel/templates/CLAUDE.md` | 项目风格基线模板 |

---

_版本: v1.0 (2026-07-12) — 由 vibe-novel 技能真集成进 OpenGod，含 6 脚本 + 7 参考文档_
