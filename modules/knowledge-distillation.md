---
name: knowledge-distillation
description: 把一本书/长视频/播客/课程/访谈蒸馏成一组"原子化、可被 agent 在真实场景下调用"的 skills。触发词：蒸馏 / 拆书 / 把XX做成skill / distill a book into skills。方法论：仓颉.Skill (cangjie-skill) 的 RIA-TV++ 六阶段流水线（前置阶段-1 合法原文获取：公版书自动联网抓全文、版权书提示用户提供或走轻蒸馏；Adler 整书理解 → 5 路并行提取 → 三重验证筛选 → RIA++ 构造 → Zettelkasten 链接 → 压力测试 → 交付）。
来源：github.com/kangarooking/cangjie-skill (MIT, ⭐1.3K)
融合深度：🟡 方法论借鉴（流水线已内化，不挂载原仓库运行时；不依赖飞书等外部中转）
---

# knowledge-distillation.md — 知识蒸馏模块（仓颉.Skill 内化）

## 一、使命与边界

- ✅ **做**：书中/长内容里沉淀的**方法论、决策框架、原则清单、概念体系**蒸馏成可执行 skill
- ❌ **不做**：书摘 / 读后感 / 作者人设角色扮演（后者归 content-factory / nuwa 类）
- ❌ **不做**：**小说/网文/虚构叙事的精读吸收**（归 `novel-writing.md` 阶段 10 `/novel-absorb`：小说吸收的是"爽点模型/金手指范式/文笔特征"等写作 craft，产出是手册规律升级，不是 Skill）
- "书"泛指：书籍 PDF/EPUB/TXT、长视频转写、播客文字稿、课程、访谈、长文资料集

**核心洞察**：现有读书法都是为人类读者蒸馏，不是为 agent 执行者蒸馏。给 agent 用的 skill，关键字段是 `trigger / 可执行步骤 / 判停标准`，不是故事/金句/情感钩子。

## 二、何时调用

用户说类似：
- "帮我拆《穷查理宝典》" / "把毛选蒸馏成 skill"
- "把这个 B站视频/播客/课程蒸馏成 skill"
- "distill this book into skills: <path>"
- "我想把这本书的方法论做成可用的 skill"
- "把《孙子兵法》蒸馏成 skill"（只给书名也能跑——阶段-1 会自动判断并获取公版全文）

## 三、输入确认（优先阶段-1 自动获取，拿不到再停下）

1. **内容文本来源**：本地 PDF/EPUB/TXT/字幕/转写稿路径，或可访问纯文本。
   - 若用户已给路径/文本 → 跳过阶段-1，原文落入 `books/<slug>/source/raw.txt`，进阶段0。
   - 若只给书名/视频名 → **先跑阶段-1 合法原文获取**（见第五节开头）；获取成功再进阶段0。
   - 阶段-1 仍拿不到合法全文 → 停下向用户要（版权书请用户提供，或同意轻蒸馏）。**严禁没合法文本凭记忆蒸馏**。
2. **元信息**：书名+作者+年（视频：标题+UP主+时间）。用于目录命名与审计。
3. **是否首次试点**：首次建议先蒸馏 1 份验证流程，再批量。

> 非书籍内容的字段映射：`source_chapter` 等"章节"字段，视频填时间戳/分P，播客填集数，课程填讲次——保证可追溯即可。

## 四、输出目录结构

```
books/<book-slug>/
├── source/                    # 阶段-1：落地的原始文本 raw.txt（含来源记录）
├── PIPELINE_STATE.md          # 流水线状态：当前阶段 + 各 skill 进度（断点续跑）
├── BOOK_OVERVIEW.md           # 阶段0：主旨/骨架/术语/批判
├── verified.md                # 阶段1.5：通过三重验证的单元 + 判定理由
├── INDEX.md                   # 阶段3：skill 总览 + 引用图(mermaid)
├── GLOSSARY.md                # 阶段3：全书共享术语词典
├── DIGEST.md                  # 阶段5：面向读者的精华长文
├── candidates/                # 阶段1：原始候选池（审计用）
├── rejected/                  # 阶段1.5：淘汰单元 + 原因（审计用）
├── <skill-slug-1>/
│   ├── SKILL.md
│   ├── test-prompts.json      # darwin 兼容格式
│   └── test-results.md        # 阶段4 通过率 + 失败分析
└── <skill-slug-2>/...
```

## 五、RIA-TV++ 六阶段（含前置阶段-1 合法原文获取，严格按顺序）

**断点续跑**：开始前先检查 `books/<slug>/PIPELINE_STATE.md`。存在则读取并从记录阶段续跑；每完成一阶段更新该文件（当前阶段/已完成产物/各 skill 状态/下一步），用 checklist markdown 即可。

### 阶段 -1 — 合法原文获取（前置，仅当未提供原文时）

**目的**：让用户"只给书名/视频名"也能直接启动蒸馏，且**全程只走合法渠道**。

**判定流程**：
1. **已有原文**（本地 PDF/EPUB/TXT/字幕/转写稿路径，或用户贴的纯文本）→ 跳过本阶段，原文落入 `books/<slug>/source/raw.txt`，进阶段0。
2. **只给书名/视频名** → 先判**公版性**：
   - 公版判定：作者逝世 ≥50 年（或法域明文公版）；中文古籍/经典通常公版；现代书（在版/作者在世）默认**非公版**。
3. **公版** → 自动联网获取全文：
   - 中文公版：中国哲学书电子化计划 `ctext.org` / 古诗文网 / 中文维基文库 `zh.wikisource.org`
   - 外文公版：Project Gutenberg `gutenberg.org` / Standard Ebooks / 英文维基文库 `en.wikisource.org`
   - GITenberg 类 GitHub 仓库：直接取仓库内的 `*.txt` 全文
   - 技术书：EbookFoundation/free-programming-books 清单中的合法授权链接
   - 获取方式：WebSearch 定位 → WebFetch 抓纯文本 → 存 `source/raw.txt`
4. **非公版（版权书）** → 不能抓全文，二选一：
   - 提示用户提供合法拥有的 PDF/EPUB/TXT → 阶段-1 结束进阶段0；
   - 或用户同意**轻蒸馏**：仅用官方摘要/书评/公开精华解读（明确标注"非全文"，阶段1.5 验证力度下调并在 verified.md 注明）。
5. **抓取失败/不全** → 诚实告知，不伪造、不凑合，转回"请用户提供"。

**输出**：原文存 `books/<slug>/source/raw.txt`；在 `PIPELINE_STATE.md` 记录"原文来源URL/方式 + 公版判定 + 获取时间"，保证全程可追溯。

**绝对红线**：禁止盗版聚合站（libgen / zlibrary / 微信读书破解等）；禁止任何绕过登录 Cookie / 付费墙的抓取；此红线高于"用户想要全文"的需求。

### 阶段0 — 整书理解（Adler 四步）
1. 读取阶段-1 已落地到 `books/<slug>/source/raw.txt` 的原文，或用户直接提供的文本（大文件分块读）。
2. 执行 Adler 四步：**结构 / 解释 / 批判 / 应用**。
3. 写入 `BOOK_OVERVIEW.md`。
4. **用户确认**★：展示骨架"我理解对了吗？有希望重点突出的方向吗？"——确认后才进阶段1。

### 阶段1 — 5 路并行提取
并行 spawn 5 个 sub-agent（不支持并行则串行，产出格式不变），各自独立读全文：

| 提取器 | 产出 |
|---|---|
| framework-extractor | 决策框架 / 思维模型 |
| principle-extractor | 原则 / 清单 / 规则 |
| case-extractor | 作者亲自用过的实例 |
| counter-example-extractor | 书中警告的失败模式 |
| glossary-extractor | 关键概念词典 |

各自输出到 `candidates/<type>.md`。

### 阶段1.5 — 三重验证筛选 ★（书摘工具 vs 蒸馏工具的核心质量门）
对每条候选单元跑 V1/V2/V3，全部通过才录取：
- **V1 跨域**：书中至少 2 个**独立**语境（不同章节+不同对象+不同结论）有佐证？
- **V2 预测力**：能用它推导书里没明说的某个新问题的答案？
- **V3 独特性**：抹掉作者名，聪明人自己说不出？不是常识？

通过写入 `verified.md`；不通过写入 `rejected/<id>.md` 并**写明没过哪项、原因**（审计价值）。
**用户轻确认**★：列出"通过的 N 个 + 淘汰的 M 个"问一句"有想捞回或砍掉的吗？"——阶段2–4 最耗时，这步能避免大量返工。

### 阶段2 — RIA++ 构造 skill
对每个通过单元，按 `templates/SKILL.md.template` 六段构造（源模板字段已内化，无需外部文件）：

- **R (Reading)**：原文引用 ≤150 字/段（英文 ≤100 词/段），必标出处。英文优先引原文+自译，不用现成译本。
- **I (Interpretation)**：用自己的话重写骨架 5–15 行，没读过原书的人能懂；禁照搬/堆修辞。
- **A1 (Past Application)**：作者书中亲自用的案例 1–3 条（问题→怎么用→结论→结果）。
- **A2 (Future Trigger)**★：用户什么情境需要它（3–5 条场景）+ 语言信号（中英双写 trigger 词）+ 与相邻 skill 区分。浓缩进 skill 的 `description` 字段。
- **E (Execution)**：1-2-3 可执行步骤，每步有完成标准，有判停点显式写出。
- **B (Boundary)**★：反场景 + 作者警告的失败模式 + 作者盲点 + 易混淆方法论。防止乱调用。

### 阶段3 — Zettelkasten 链接
1. 找出 skill 间关系（depends-on / contrasts-with / composes-with）。
2. 每个 SKILL.md 末尾补"相关 skills"段，回填 A2 的"相邻区分"定稿。
3. 生成 `INDEX.md`（含 mermaid 引用图）。
4. 整理 `GLOSSARY.md`（共享词典，不埋在审计目录）。

### 阶段4 — 压力测试（darwin 兼容）
1. 每个 skill 设计 5–10 条测试 prompt（`test-prompts.json`），至少 3 类：**应调用 / 不应调用(诱饵) / 边界模糊**。
2. 诱饵至少 1 条必为"应触发同书另一个 skill"的场景（跨 skill 混淆测试，硬性）。
3. 优先用独立 sub-agent 盲测，主流程对照预期统计；**未过的回炉重做阶段2**，不做表面修补。
4. 结果写入 `<skill-dir>/test-results.md`。`minimum_pass_rate` 默认 0.8，且全部 should_not_trigger 必须通过（诱饵容错 0）。

### 阶段5 — 交付
1. 生成 `DIGEST.md` 精华长文（满足"不读全书只看精华"）。
2. 询问安装位置（用户级 `~/.workbuddy/skills/` 或项目级），把通过测试的 skill 复制/ symlink 过去——**没这步，skill 无法被真正调用**。
3. 告知用户可接入 darwin 类做自动进化（本模块产出格式已 darwin 兼容）。

## 六、质量红线（违反则阻止输出）

1. 每个 skill 必须通过**全部**三重验证。
2. 每个 skill 必须有完整 R / I / A1 / A2 / E / B 六段。
3. 原文引用 ≤150 字/段（英文 ≤100 词/段）。
4. 每个 skill 必须有 `test-prompts.json` 且含诱饵测试，诱饵至少 1 条是同书兄弟 skill 场景。
5. `description` 必须明确 trigger 条件，不能只是"一个关于 X 的 skill"。
6. **原文获取仅走合法渠道**：公版书只从公版库/用户提供/官方公开摘要获取；禁止盗版聚合站（libgen / zlibrary / 微信读书破解等）与任何绕过登录/付费墙的抓取。

## 七、不变量（任何迭代不得违反）

1. **原子性**：一个 skill 只做一个方法论单元。
2. **可追溯**：每个 skill 有原文引用指向源书章节（视频指时间戳）。
3. **可验证**：每个 skill 通过三重验证 + 压力测试。
4. **可进化**：附带 darwin 兼容 `test-prompts.json`。
5. **用户参与**：阶段0后确认骨架；阶段1.5后确认入选名单。
6. **可交付**：终点是"用户能调用"——装进 skills 目录；读者需求由 DIGEST.md 承接。
7. **来源合法可溯**：阶段-1 获取的原文须在 PIPELINE_STATE 记录"来源URL/方式 + 公版判定"；版权书只接受用户提供或公开摘要，盗版一律拒绝。

## 八、与 opengod 其他模块的协同

- **交付前强制安全审计**：新 skill 写入 `~/.workbuddy/skills/` 前，按 WorkBuddy 安装安全规则做审计（无任意代码执行/无凭据读取/无外联）后安装。
- **编码类 skill** → 过 `ponytail.md` 克制层，先爬 YAGNI 决策梯，避免"大而全"。
- **内容/DIGEST** → 可借 `content-factory.md` 排版与发布规范。
- **长文读者版** → DIGEST.md 与 content-factory 产出可统一风格。
- **自进化记忆** → 蒸馏出的"用户偏好型原则"可写入 hermes / 记忆层，避免重复蒸馏。
- **跨模块路由** → 触发词"蒸馏/拆书"命中本模块；与"写文章"(content-factory) 区分：本模块产出的是**可执行 skill 定义**，不是一篇文章。

## 九、调用惯例

- **永远先试点 1 本**，除非用户明确"批量"。
- **阶段之间主动汇报进度**，不静默跑完再 dump。
- **不凭记忆拆书**——没合法文本先跑阶段-1 自动获取公版原文；仍拿不到（版权书）才停下问，绝不凭记忆编造。
- **保留审计轨迹**——candidates/ 和 rejected/ 都留。
- **随时可续跑**——每阶段更新 PIPELINE_STATE.md，中断后从状态恢复。
