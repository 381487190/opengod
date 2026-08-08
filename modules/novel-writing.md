# 小说创作引擎 (Novel Writing) — OpenGod 真集成模块

来源融合: **vibe-noveling (GitHub wwt87)** + 自研质量核心三件套 + **novel-writing (WorkBuddy 技能市场 v1.2.1)** 的伏笔/反馈/脚手架三板斧
集成深度: 🟢 **真集成** — 9 个 Python 脚本常驻 `scripts/novel/`，可被直接调用，产出立即可用（非仅方法论借鉴）

> 把"AI 写小说"从灵感型聊天升级为**工程化写作流程**：结构化、可质检、可迭代、有知识图谱兜底。

---

## 何时使用（触发场景）

```
用户说:
  "写小说 / 写网文 / 帮我写本小说 / 写一本修仙文"
  "规划第X章 / 设计世界观 / 角色起名 / 门派起名"
  "剧情太温了，爆破一下 / 单章加戏"
  "写一章正文 / 看看进度 / 做个快照 / 管人物关系"
  "登记个伏笔 / 这章该回收伏笔了吗 / 读者说节奏慢怎么改 / 先快速开个本子"
  "吸收这本小说 / 精读这本爆款 / 分析这本书的套路 / 把这本小说的写法学过来"
  "对话不像真人 / 对话像念稿 / 学学怎么说话 / 真实对话语料"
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
创建上面的目录结构，询问题材 / 受众（男频 / 女频）、基调、目标字数。
- **类型=种田**：复制 `modules/novel/templates/CLAUDE.zhongtian.md` 到项目根并填充，加载 `references/genre_zhongtian.md`（种田专属爽点节奏/世界观人物/金手指/AI味陷阱 + 首卷 plot-beat 模板）。
- **其他类型**：复制 `modules/novel/templates/CLAUDE.md`。
写完后写入 CLAUDE.md，种田类须填「种田专属设定」5 项（单位层级/技术树/关系网/外压源/金手指）。

### 阶段 2 · 设定讨论 `/novel-discuss`
用苏格拉底式提问设计世界观、角色、物品、势力、力量体系。结论写入 `memory/entities/*` 与 `memory/future/*`，并用 `scripts/novel/knowledge.py` 入库。可调用 `/booming` 或 `/fuck-it` 分支。详细方法见 `modules/novel/references/world_design.md`。

### 阶段 3 · 全书架构 `/novel-bookplan`
用 Save the Cat 15 节拍做全书 / 分卷架构（不预设章节数）。方法见 `modules/novel/references/save_the_cat.md`，输出到 `memory/future/10-book.md`。

### 阶段 4 · 章节规划 `/novel-plan`
对某章：先定起始状态 / 结束目标 → 故事梗概（3-8 段因果链，写入 `故事梗概.md`）→ 双层大纲（剧情思路卡 + 叙述式可写场景纲要，写入 `大纲.md`，**每个场景用 `### 场景N：标题` 分隔**）→ 7 项大纲 AI 味检测 → 运行 `scripts/novel/review.py --vol <卷> --ch <章>` 生成 `审阅.html`（因果链流程图 + 纵向场景卡片）让用户确认。方法见 `modules/novel/references/ai_smell_checklist.md` 的"大纲 AI 味 7 项"。

### 阶段 5 · 撰写正文 `/novel-write`
加载 `modules/novel/references/writer_zhouzi.md` 与 `modules/novel/references/writer_dazhongma.md` 两个独立人设，按 20 剧情点细切：先以「肘子人设」生成 `肘子稿.md`（快节奏底稿），再以「大仲马人设」生成 `大仲马稿.md`（戏剧高光），逐点择优合并为 `正文.md` → 运行 `scripts/novel/consistency.py` 对照知识图谱做一致性校验 → 28 项 AI 味检测 → 虚词密度校准 → 润色。详见 `modules/novel/references/ai_smell_checklist.md`。
- **类型=种田**时，动笔前先按 `references/wenbi_style.md` 选定「句式选型 + 主感官锚点 + 对话风格」，章末按钩子三型收；写完对照文笔清单自查。
- **对话真实性硬约束**（写任何对话前必读 `references/dialogue_realism.md`）：每个重要角色先做「人设对话卡」（口头禅/句式习惯/情绪模式/3组示例对话），写台词前默念卡片；全章对话占比 ≥30%；情绪靠句式表达不靠形容词；重要信息藏潜台词。**对话像念稿 = 返工**。
- **对话质检必跑**：合并正文后运行 `scripts/novel/dialogue_check.py --file <正文.md>`，检测对话占比/平均字数/AI味信号（升华宣言/书面语/标准情绪标签）。任一未达标 → 按 dialogue_realism.md 返工后再跑，直到全绿。

> 追求极致时，可将两种人设作为独立 WorkBuddy Agent（`writer-zhouzi` / `writer-dazhongma`）分别生成两份稿，再合并。

### 阶段 6 · 返修 `/novel-revise`
解析用户在 `正文.md` 上的标记（加粗=扩写、删除线=简写、斜体=润色），每处生成 3 个改写候选，由用户选定后写入。

### 阶段 7 · 同步 `/novel-sync`
返修后调用 `scripts/novel/knowledge.py` 更新知识图谱、`past.md`、`future/`。

### 阶段 8 · 伏笔追踪 `/novel-foreshadow`（来自 novel-writing 技能市场版）
长线叙事的钩子管理。写关键章时登记伏笔（种植章 / 预期回收章 / 关联角色），写后续章前用 `check` 查"本章该回收哪几条"，回收后 `resolve`。杜绝伏笔烂尾。
- 登记：`scripts/novel/foreshadowing.py --project <目录> add --plant-ch 1 --payoff-ch 12 --desc "祖传玉佩暗藏地图" --related 沈知微`
- 查待回收：`scripts/novel/foreshadowing.py --project <目录> check --ch 11`
- 标记回收：`scripts/novel/foreshadowing.py --project <目录> resolve --id fs-1 --ch 12`

### 阶段 9 · 读者反馈内化 `/novel-feedback`（来自 novel-writing 技能市场版）
把读者/用户的吐槽结构化入库，续写前 `digest` 拉出待内化清单优先处理，改完 `resolve`。让"差评→下章修正"形成闭环。
- 入库：`scripts/novel/feedback.py --project <目录> add --ch 1 --type negative --text "开篇节奏偏慢"`
- 拉清单：`scripts/novel/feedback.py --project <目录> digest`
- 标记内化：`scripts/novel/feedback.py --project <目录> resolve --id fb-1 --ch 12`

### 阶段 10 · 新书吸收 `/novel-absorb`（自进化闭环，🆕 v2.0）
用户给一本**外部小说全文/长片断**（爆款拆解、对标书、参考资料），把它"吃进"本模块，让类型手册持续进化。**这是真集成区别于蒸馏的自我更新机制**。

> ⚠️ **生产级判定**：吸收不是"读完了就算"。**一本书吸收完成后必须产出《吸收报告》**（见步骤 5），无报告 = 吸收未完成；报告里"新规律"为 0 条且无冲突修正 = 该书本模块不吸收（纯核实），如实向用户说明"这本书没有带来新东西"。

**流程（吸收一本书的固定协议）**：

1. **原文落地**：把全文保存到 `<用户指定目录>/distill/<书名>/`（无指定则 `Desktop/SoNovel/distill/`），用 `snapshot.py` 留存快照。

2. **全书级精读**：派 3–6 个子代理（Explore / general-purpose）并行精读，各自产出拆解报告，**按固定 8 大维度清单逐项填表**（不是自由发挥）：
   - **D1 爽点引擎**：主循环节奏（建设→危机→收获→扩大）/ 反差爽点类型 / 单元剧长度 / 兑奖戏安排
   - **D2 金手指范式**：类型（空间/异能/预知/系统/降维/记忆）/ 边界三铁律落实情况 / 揭晓时机 / 升级节奏
   - **D3 世界观装置**：种田单位层级 / 技术树（≥2 条，关键节点）/ 外压源类型与升级路径
   - **D4 人物关系网**：角色位（家人/极品/贵人/对家/跟班）/ 人物弧光 / 称呼系统 / 家庭线-事业线编排
   - **D5 文笔特征**：句式选型 / 主感官锚点 / 对话腔调 / 方言锚点 / 单章字数与配比 / 章末钩子型 / 转场手法
   - **D6 结构数据**：单章字数、大升级频率、循环周期、兑奖戏频率、绝境-翻身路径长度等可量化指标
   - **D7 陷阱库**：本书避免了哪些 AI 味陷阱 / 哪些写法读者会骂（对应 ai_smell_checklist）
   - **D8 反常识点**：本书做对了但常识直觉相反的规律（如"金手指中后期退场""章越写越短"）——这类最值钱

3. **对照回填**：把 D1–D8 逐项与现有手册对照，每条发现打标签：
   - **🆕 新规律** → 追加到 `references/genre_zhongtian.md`（或对应题材手册）对应小节，注明来源书名+章节证据
   - **⚡ 冲突** → 写入手册"存疑区"，不覆盖旧规律
   - **✅ 已覆盖** → 不重复写入，在吸收报告里标记"已核实"
   - **📊 数据点** → 追加到 wenbi_style.md 数据速记表（扩充样本量）

4. **质量门（每条新规律必须同时过 3 项）**：
   - **可证伪**：规律能被具体章节情节反驳/支持（有原文证据锚点，不是"感觉上像"）
   - **可操作**：规律能翻译成写作指令（"章末必须留盼头"✓ / "写得更好"✗）
   - **非偶然**：同一规律至少在本书 ≥3 处独立情节出现（或跨书互证 ≥2 本）才晋升正式规律；单点现象只进"存疑区"
   - 未过质量门的发现**禁止**写入正式手册区。

5. **产出《吸收报告》**（必交付物，存 `<distill>/<书名>/吸收报告.md`）：
   ```
   # <书名> 吸收报告
   - 精读范围：全书 N 章 / 前 N 章 / 代表章（注明）
   - 子代理数：N（各负责维度）
   - D1-D8 每维度：新规律 N 条 / 冲突 N 条 / 已覆盖 N 条
   - 新规律清单（每条：规律 + 证据章节 + 是否过质量门）
   - 冲突清单（旧规律 vs 新发现，谁待验证）
   - 建议动作：手册升级 / 仅核实 / 不吸收（写明理由）
   ```

6. **手册版本升级**：过质量门的新规律写入手册后，更新 `genre_zhongtian.md` 版本号 + 变更说明（`vX.Y → vX.Y+1`，写明吸收了什么书、新增/修正了什么规律）。吸收报告链接附在版本说明后。

7. **落库**：新书的关键设定（若作为对标模板）可用 `knowledge.py` 入项目图谱，供后续写作引用。

**吸收范围判定**：
- ✅ 吸收：结构规律 / 节奏模型 / 金手指范式 / 陷阱清单 / 文笔特征 / 数据指标（不含原文）
- ❌ 不吸收：**原文复制**（红线，只提炼 craft 不复制文字）、单本书偶然情节（无普适性不收录）、与现有手册冲突且无多书佐证的新规律
- ⚠️ 版权红线：只能精读**用户合法提供的全文**（用户上传/已购/公版），不主动联网抓取盗版全文；仅书评/梗概类信息走 WebSearch。

**与蒸馏模块的分工**：用户给"一本小说" → 走本阶段（吸收 craft 进手册）；用户给"一本方法论/知识书" → 走 `knowledge-distillation.md`（蒸馏成可调用 skill）。小说吸收的是**写作规律**，蒸馏产出的是**执行 skill**，两者不混淆。

### 轻量快速开本 `/novel-scaffold`（来自 novel-writing 技能市场版）
不想走完整 7 阶段工程流时，一键生成轻量骨架（CLAUDE.md + `memory/_graph.json` + `chapters/vol-01/ch-0001/`），后续可随时升级为完整工程流。适合"先写两章看看"的轻量场景。
- 开本：`scripts/novel/scaffold.py init <书名> --dir <父目录> [--template <CLAUDE.md路径>]`
- 存章：`scripts/novel/scaffold.py --project <目录> write --vol vol-01 --ch ch-0001 --file <正文.txt>`
- 状态：`scripts/novel/scaffold.py --project <目录> status`

### 辅助命令
- `/novel-knowledge`：知识图谱搜索 / 创建 / 更新（用 `scripts/novel/knowledge.py`）
- `/novel-name`：起名（用 `scripts/novel/naming.py`，8 类，带稀有度）
- `/novel-snapshot`：快照（用 `scripts/novel/snapshot.py`）
- `/novel-progress`：进度可视化（用 `scripts/novel/progress.py` 生成 HTML 饼图）
- `/novel-foreshadow`：伏笔追踪（用 `scripts/novel/foreshadowing.py`）
- `/novel-feedback`：读者反馈内化（用 `scripts/novel/feedback.py`）
- `/novel-scaffold`：轻量快速开本（用 `scripts/novel/scaffold.py`）
- `/novel-absorb`：新书吸收 / 爆款精读（阶段 10，自进化闭环）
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

对话质检 (写完单章必跑，AI 味对话检测):
  python ~/.workbuddy/skills/opengod/scripts/novel/dialogue_check.py --file <章节>/正文.md
  → 输出: 对话占比 / 平均对话字数 / AI味信号(升华宣言/书面语/标准情绪标签)，任一未达标返工

规划审阅 (规划阶段生成确认用 HTML):
  python ~/.workbuddy/skills/opengod/scripts/novel/review.py --project <小说目录> --vol vol-01 --ch ch-0001
  → 生成 <章节目录>/审阅.html (因果链流程图 + 纵向场景卡片)

轻量开本 (不跑完整工程流时):
  python ~/.workbuddy/skills/opengod/scripts/novel/scaffold.py init <书名> --dir <父目录> [--template <CLAUDE.md>]
  python ~/.workbuddy/skills/opengod/scripts/novel/scaffold.py --project <目录> write --vol vol-01 --ch ch-0001 --file 正文.txt
  python ~/.workbuddy/skills/opengod/scripts/novel/scaffold.py --project <目录> status
  → 生成 CLAUDE.md + memory/(_graph.json) + chapters/vol-01/ch-0001/正文.md

伏笔追踪 (长线钩子管理):
  python ~/.workbuddy/skills/opengod/scripts/novel/foreshadowing.py --project <目录> add --plant-ch 1 --payoff-ch 12 --desc "玉佩藏图" --related 沈知微
  python ~/.workbuddy/skills/opengod/scripts/novel/foreshadowing.py --project <目录> check --ch 11
  python ~/.workbuddy/skills/opengod/scripts/novel/foreshadowing.py --project <目录> resolve --id fs-1 --ch 12

读者反馈内化:
  python ~/.workbuddy/skills/opengod/scripts/novel/feedback.py --project <目录> add --ch 1 --type negative --text "节奏慢"
  python ~/.workbuddy/skills/opengod/scripts/novel/feedback.py --project <目录> digest
  python ~/.workbuddy/skills/opengod/scripts/novel/feedback.py --project <目录> resolve --id fb-1 --ch 12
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
  ├─ 意图=伏笔登记/回收检查?
  │   └─ YES → foreshadowing.py (add/check/resolve)
  │
  ├─ 意图=读者反馈要内化?
  │   └─ YES → feedback.py (add/digest/resolve)
  │
  ├─ 意图=读者反馈要内化?
  │   └─ YES → feedback.py (add/digest/resolve)
  │
  ├─ 意图=轻量快速开本?
  │   └─ YES → scaffold.py init → write → status
  │
  ├─ 意图=吸收一本外部小说/爆款精读?
  │   └─ YES → 阶段10(novel-absorb): 原文落地 → 子代理全书精读 → 对照回填手册 → 版本升级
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

1. 阶段之间必须等用户确认，**不要一口气跑完所有阶段**。
2. 写正文前必须加载两个 writer 人设，保证双风格分离。
3. 写完正文**必须跑 consistency.py**，有冲突先修再交付。
4. 每阶段成果主动展示（大纲 / 正文 / HTML 审阅），用户没说完别抢话。
5. **类型=种田**时：阶段 1 套用 CLAUDE.zhongtian.md 预设，全程加载 genre_zhongtian.md，按该手册 §5「与 OpenGod 工作流的接法」在阶段 2-9 逐级落地（技术树入库 / 增长锚点标注 / 种田 10 陷阱检测 / 金手指升级入伏笔）。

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
| `modules/novel/references/genre_zhongtian.md` | **种田文类型 Craft 手册**（类型=种田时必读）：爽点节奏模型 / 世界观人物模板 / 金手指范式三铁律 / 生产剧情五步法 / 女频翻身流引擎 / AI 味 23 陷阱 / 全书精读新规律 / 首卷 plot-beat 模板 |
| `modules/novel/references/wenbi_style.md` | **种田文文笔特征清单**（11 本全文精读提炼）：句式选型 / 感官锚点 / 对话腔调 / 单章结构数据 / 章末钩子三型 / 转场手法。写正文时的文笔硬约束 |
| `modules/novel/templates/CLAUDE.md` | 项目风格基线模板（通用） |
| `modules/novel/templates/CLAUDE.zhongtian.md` | 项目风格基线模板（**种田专用**，含专属设定 5 项 + 质检三问） |
| `modules/novel/references/dialogue_realism.md` | **对话真实性学习手册**：爆款对话4特征（口语腔/潜台词/情绪句式/称呼温度计）+ 真实语料5渠道（AI陪伴产品/播客/论坛/语料库/聊天记录克隆）+ 人设对话卡制作法 + 对话自检6项 |

---

## 蒸馏 vs 真集成（写小说板块的定位）

| 维度 | 知识蒸馏 (`knowledge-distillation.md`) | 新书吸收 (`novel-absorb`) |
|---|---|---|
| 输入 | 方法论/知识书（《穷查理宝典》《孙子兵法》） | **小说/爆款全文**（种田、修仙、女频等） |
| 产出 | 可调用的 Skill（触发词+执行步骤+判停） | **手册 craft 规律（8 大维度清单，非 3 个）**：D1 爽点引擎 / D2 金手指范式 / D3 世界观装置 / D4 人物关系网 / D5 文笔特征 / D6 结构数据 / D7 陷阱库 / D8 反常识点 + 每书一份《吸收报告》 |
| 目标 | 让 agent 学会"按框架决策" | 让引擎"写出更像爆款的小说" |
| 判断标准 | 输入是"讲道理的书" → 蒸馏 | 输入是"讲故事的书" → 吸收 |
| 版权 | 公版自动抓取 / 用户提供 | 只精读用户合法提供的全文，不抓盗版 |

> **给站长的一句话**：种田小说走**真集成**（novel-writing 全链路 + 阶段 10 吸收进化），不走蒸馏——因为你要的是"产出更多更好的小说"，不是"拆出一个方法论 skill"。

---

_版本: v2.0 (2026-08-03) — v1.9 后派 6 个子代理对 11 本爆款做全书级精读（章节骨架100%覆盖+代表章精读，产出 11 份拆解报告存 Desktop\SoNovel\distill\）：新增 `references/wenbi_style.md`（文笔特征清单：句式选型/感官锚点/对话腔调/单章结构数据/章末钩子三型/转场手法——补齐文笔层缺口）；genre_zhongtian.md 新增 §7 全书精读新规律（账本结算体/情绪兑奖戏/打脸三模式/超长篇存活术/钱不够循环/两户并一户/温情阵营隐形金手指）_

v2.0 (2026-08-03): 新增**阶段 10 · 新书吸收 `/novel-absorb`**（自进化闭环：原文落地→子代理全书精读→对照回填手册→版本升级）+ 新增「蒸馏 vs 真集成」定位表（小说走吸收、方法论书走蒸馏，防止路由混淆）。

v2.0.1 (2026-08-03): 阶段 10 升级为**生产级**：① 精读强制按 **8 大维度清单 D1-D8** 逐项填表（爽点引擎/金手指范式/世界观装置/人物关系网/文笔特征/结构数据/陷阱库/反常识点），杜绝"自由发挥式精读"；② 新增**三重质量门**（可证伪/可操作/非偶然，多书互证才晋升）；③ 新增**《吸收报告》必交付物**——无报告=吸收未完成，新规律 0 条时如实声明"未吸收"。

v2.0.2 (2026-08-03): 实战吸收 2 本书并回填手册——①《空间在手：捡个王爷来种田》1873 章（金手指流）：genre_zhongtian v1.9→v1.10（§7.7 七条 + §7.8 金手指策略对比表）；②《气哭！穿到穷山沟沟还要种田》337 章（裸种田流/无金手指/无cp）：genre_zhongtian v1.10→v1.11（§7.9 裸种田流九条）。wenbi_style 数据速记扩充至 12 本。**重要流程教训：子代理精读前必须做"文件卫生校验"（防 txt 拼接污染），本书 source.txt 曾拼接第二本书致子代理结论失真，需切干净文件重做。**

v2.0.3 (2026-08-03): 新增 `references/dialogue_realism.md` 对话真实性学习手册——解决"AI 对话像念稿"：爆款对话 4 特征（口语腔/潜台词/情绪句式/称呼温度计）+ 真实语料 5 渠道（AI陪伴产品人设卡/播客访谈/论坛帖/语料库/聊天记录克隆）+ 人设对话卡制作法 + 对话自检 6 项。阶段 5 新增对话硬约束（每个角色先做对话卡、对话占比≥30%、像念稿即返工）；触发词新增"对话不像真人"。ai_smell_checklist 新增 §4「AI味 vs 人味三条铁律」（人反应不宣言/人发泄不讲道理/人具体不概括）。

v2.0.4 (2026-08-03): 真集成补全——新增**第 10 个脚本 `scripts/novel/dialogue_check.py` 对话质检器**（检测对话占比/平均字数/AI味信号：升华宣言/书面语/标准情绪标签），阶段 5 必跑，未达标返工。dialogue_realism.md 新增 §二·五「穿越主角怎么说话」（5特征：现代思维装古话/吐槽压住偶尔漏嘴/法律观怼人/教育者口吻/内心现代出口古代，比例 90/8/2，主角台词实测宋晨2106句/周琼1593句/王桃花808句/秦朗520句）。

v2.0.5 (2026-08-03): dialogue_realism.md 新增 §三·五「三线语料选型表」（站长业务三线：小说→漫剧→AI电子女友，语料分流）——小说选贴吧互怼+13本主角台词、漫剧选电视剧对白274W、电子女友选 my_virtualgirlfriend(71场景)/溪语Xiyu AI；收录 GitHub 开源语料库清单（chinese_chatbot_corpus 8类 + 清华LCCC + 电子女友专用3项目）；沉淀「真人感=减法」设计哲学（AI味根源是"太好了"）。
