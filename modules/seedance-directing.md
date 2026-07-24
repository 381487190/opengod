# Seedance 2.0 Directing Engine — 视频导演引擎 v6.6.0 真集成

来源: Seedance 2.0 Skill OS (Emily2040/seedance-2.0, v6.6.0, MIT) — 🟢 真集成

> **核心哲学**: Direct the model, don't micro-manage the frame.
> 导演场景，不要装饰画面。读取戏剧意图 → 设定一个导演意图 → 让摄影/灯光/走位/表演/声音全部服务于它。

---

## 融合架构

```
OpenGod 触发词命中 "Seedance/视频导演/视频提示词"
  │
  ├─ 加载本模块 (seedance-directing.md)
  │   └─ 路由到 seedance 子技能
  │
  ├─ skills/seedance/          ← 28 个子技能 (原样保留)
  ├─ references/seedance/       ← 60+ 参考文档 (原样保留)
  ├─ scripts/seedance/         ← 15 个 Python 验证/工具脚本
  ├─ schemas/seedance/         ← 5 个 JSON Schema
  ├─ examples/seedance/        ← 20 个示例文件
  └─ evals/seedance/           ← 126 条 eval cases
```

---

## 触发词路由表

```
用户消息包含:                              → 加载的子技能
────────────────────────────────────────────────────────────
"Seedance" / "即梦" / "豆包视频"          → 路由到本模块
"视频提示词" / "video prompt"             → seedance-prompt 或 seedance-prompt-short
"想法模糊" / "不知道拍什么"               → seedance-interview 或 seedance-interview-short
"长故事" / "连续片段" / "续集"            → seedance-sequence + seedance-continuation
"镜头" / "运镜" / "camera"                → seedance-camera
"动作" / "motion" / "choreography"        → seedance-motion
"灯光" / "lighting" / "光影"              → seedance-lighting
"角色" / "character" / "人物一致性"        → seedance-characters
"风格" / "style" / "画风"                 → seedance-style
"特效" / "VFX" / "粒子" / "破坏"          → seedance-vfx
"音频" / "dialogue" / "lip-sync"         → seedance-audio
"API" / "Volcengine" / "Runway" / "fal"   → seedance-pipeline
"模板" / "recipe" / "genre"               → seedance-recipes
"效果差" / "模糊" / "failed"              → seedance-troubleshoot
"IP" / "版权" / "名人" / "brand"          → seedance-copyright
"过度滤镜" / "false positive"             → seedance-filter
"反 slop" / "太套路"                      → seedance-antislop
"中文提示词" / "中文压缩"                 → seedance-vocab-zh + seedance-examples-zh
"日本語" / "Japanese prompt"              → seedance-vocab-ja + seedance-examples-ja
"한국어" / "Korean prompt"                → seedance-vocab-ko + seedance-examples-ko
"Русский" / "Spanish"                     → seedance-vocab-ru / seedance-vocab-es
```

---

## Operating Loop (13步操作循环)

Seedance 的核心是一个 13 步门控循环。简单请求走 Fast Lane，复杂请求走完整循环。

### Fast Lane (快速通道 — 80% 的请求走这条路)

```
单一片段 + 非专业用户 + 无 IP/安全风险 + 无 API/平台问题
  │
  ├─ 1. seedance-interview-short → 快速 brief
  ├─ 2. seedance-prompt-short → 压缩提示词 (40-110 words)
  └─ 3. 内联应用导演规则: 一个可见节拍 + 一个动机运镜 + 一个光源 + 声音意图
```

### Full Operating Loop (完整门控循环)

```
 1. Intake         → 识别目标/阶段/平台/模式/时长/比例/参考/音频/交付物/安全风险
 2. Source gate    → 加载 api-status.md + source-registry.md (平台事实核查)
 3. Pro gate       → 电影/广告/交付 → 加载 pro-filmmaking-standards.md
 4. Sequence gate  → 分类: standalone_clip vs sequence_project
 5. Mode gate      → 选择: T2V / I2V / V2V / R2V / FLF2V / edit / extend
 6. Capability     → 加载 capability-map.md (设计到模型强项内)
 7. Reference map  → 分配参考资产角色: identity/frame/product/environment/motion/audio/style
 8. Multilingual   → 非英语 → 加载对应 vocab 子技能
 9. Safety gate    → IP/名人/品牌/真实人物 → seedance-copyright / seedance-filter
10. Direction      → 命名一个意图 → 摄影/灯光/走位/表演/声音全部服务于它
11. Prompt build   → 路由到对应 prompt 子技能
12. Quality pass   → anti-slop + 导演连贯性测试 + 节拍/运镜/光源/声音/连续性检查
13. Repair loop    → retake-protocol: keep/fix/reroll/rewrite (每次只改一个变量)
```

---

## 导演引擎核心 (Directing Engine)

> 加载 `references/seedance/directing-engine.md` 获取完整版

### 核心原则

1. **命名一个意图** — 每个场景有一个戏剧功能 (reveal/goodbye/discovery/pursuit)
2. **让所有工具服务于它** — 摄影/灯光/走位/表演/声音不是独立选择，是意图的表达
3. **保持一个导演声音** — 整个故事中保持一致的导演风格
4. **拒绝通用答案** — "cinematic" 是废话；推导出具体设置

### 示例对比

```
❌ 求型:
   epic cinematic shot of a woman reading a letter, emotional, beautiful lighting

✅ 导演型:
   Medium close-up, eye-level; she lowers the letter and her hands go still
   as a slow push-in arrives; soft window light behind her keeps her face plain;
   near-silence with one chair scrape — the realization lands in the stilled
   hands, not a word.
```

### 33 种类型导演模板

加载 `references/seedance/directing-engine-genre-library.md`:
产品广告 / 音乐视频 / 恐怖 / 动画 / 动作 / 喜剧 / 纪录片 / 高级时装 / 科幻 / ...

---

## 序列项目管理 (Sequence Project)

> 当视频需要多片段连接时，加载 `skills/seedance/seedance-sequence/SKILL.md`

### 序列不变量

- 每个序列提示词携带 `project_id` 和 `clip_id` 血缘
- 已接受的观察状态覆盖计划状态
- 被拒绝的素材不能进入正典，不能作为续接源
- 精确参考标签在所有片段中保持不变
- 无缝续接限制在同一场景内
- 已完成的节拍不能重放，保留的未来节拍不能提前泄漏
- 每次接受 take 后更新连续性状态
- 最终 Seedance 提示词保持自然语言（除非用户明确要求结构化输出）

### 续接工作流

```
1. 描述完整想法和结局
2. 技能拆分为连接片段
3. 生成 Clip 01
4. 返回生成片段或其最终帧
5. 记录实际发生的情况 (observed state)
6. 从真实结尾编写 Clip 02
7. 重复直到计划结局
```

---

## 模式路由 (Mode Gate)

| 模式 | 描述 | 可用平台 |
|------|------|---------|
| T2V | 文生视频 | Dreamina/Jimeng/Ark/fal/Runway |
| I2V | 图生视频 | 全平台 |
| V2V | 视频生视频 | Dreamina/Ark |
| R2V | 参考生视频 | Dreamina/Ark (多参考) |
| FLF2V | 首尾帧生视频 | Ark |
| Edit | 视频编辑 | Dreamina/Ark |
| Extend | 原生续延 | Dreamina/Ark (fal 用 R2V 替代) |

> 模式可用性随平台变化。加载 `references/seedance/api-status.md` 检查 `last_verified` 日期。

---

## 与 OpenGod 现有模块的协作

### 与 video-production.md 的关系

```
video-production.md (v3.0) — 12条生产线总入口
  │
  ├─ AI漫剧 → ai-manhua-storyboard-director + agnes-video-gen
  │
  ├─ 专业视频导演 → 本模块 (seedance-directing) ← NEW
  │   └─ 导演意图 → 提示词 → 生成 → retake 循环
  │
  └─ 通用视频 → agnes-video-gen 直接生成
```

### 决策路由

```
用户要"做视频"
  │
  ├─ 提到 "Seedance" / "即梦" / "豆包视频" / "Runway Seedance"?
  │   └─ YES → 本模块 (seedance-directing)
  │
  ├─ 需要专业导演级品质? (电影/广告/交付)
  │   └─ YES → 本模块 (seedance-directing) + pro-filmmaking-standards
  │
  ├─ 是 AI漫剧/动画?
  │   └─ YES → ai-manhua-storyboard-director + agnes-video-gen
  │
  └─ 普通视频生成?
      └─ YES → agnes-video-gen 直接调用
```

### 与 agnes-video-gen 的衔接

Seedance 提示词写好后，可以通过以下方式生成:
- **直接在 Seedance 平台** (Dreamina/Jimeng/Ark/Runway/fal) 手动粘贴
- **通过 API** (Volcengine Ark / BytePlus / Runway API) 自动调用
- **通过 agnes-video-gen** 如果用户自有平台支持同类模式

---

## 能力地图 (Capability Map)

> 加载 `references/seedance/capability-map.md` 获取完整版

### 保真度预算分配

```
每代视频有一个保真度预算，分配到:
  ├─ 身份 (identity) — 角色/产品一致性
  ├─ 运动 (motion) — 动作流畅度
  └─ 场景密度 (scene density) — 环境细节

三者互相竞争。知道什么最重要，把钱花在刀刃上。
```

### 已知限制

- 单次生成 5-15 秒
- 最多 9 张参考图 + 3 段参考视频 + 3 段参考音频
- 文字渲染不稳定 → 字幕后期加
- 复杂多人物场景一致性下降
- 长序列需要分段 + 续接

---

## 质量工具

### Anti-Slop 词典

加载 `skills/seedance/seedance-antislop/SKILL.md` → 替换空洞词汇:

```
❌ "cinematic, stunning, beautiful, epic, emotional, breathtaking"
✅ 具体的摄影/灯光/动作/声音描述
```

### Retake 协议

加载 `references/seedance/retake-protocol.md`:

```
take 回来后 → 五级判定:
  ├─ Keep (保留)
  ├─ Fix in post (后期修)
  ├─ Edit (剪辑)
  ├─ Re-roll (重新生成 — 每次只改一个变量)
  └─ Rewrite (重写提示词)
```

### 帧提取工具

```bash
# 从生成视频中提取最后一帧，用于续接
python scripts/seedance/extract_last_frame.py --input video.mp4 --output last_frame.png
```

---

## 验证脚本

```bash
# 完整验证套件 (14 个检查)
python scripts/seedance/validate_skills.py --strict
python scripts/seedance/content_audit.py --strict
python scripts/seedance/eval_schema_check.py --strict
python scripts/seedance/design_audit.py --strict
python scripts/seedance/source_registry_check.py --strict
python scripts/seedance/vocab_schema_check.py --strict
python scripts/seedance/project_state_check.py --strict
python scripts/seedance/continuity_chain_check.py --strict
python scripts/seedance/behavior_contract_check.py --strict
python scripts/seedance/sequence_eval_check.py --strict
python scripts/seedance/generation_run_check.py --strict
python scripts/seedance/prompt_lint.py --self-test --strict
python scripts/seedance/eval_run.py --self-test --strict
python scripts/seedance/extract_last_frame.py --self-test --strict
```

---

## 多语言支持矩阵

| 语言 | 入口技能 | 词汇参考 | 示例技能 |
|------|---------|---------|---------|
| English | seedance-prompt | references/seedance/vocab/en.md | — |
| 中文 | seedance-vocab-zh | references/seedance/vocab/zh.md | seedance-examples-zh |
| 日本語 | seedance-vocab-ja | references/seedance/vocab/ja.md | seedance-examples-ja |
| 한국어 | seedance-vocab-ko | references/seedance/vocab/ko.md | seedance-examples-ko |
| Español | seedance-vocab-es | references/seedance/vocab/es.md | — |
| Русский | seedance-vocab-ru | references/seedance/vocab/ru.md | — |

> 参考标签 (`@Image1`, `@Video1`, `@Audio1`, `@图片1`, `@视频1`) 在所有语言中保持不变。

---

## 平台事实规则

Seedance 平台行为变化快。在做出关于 API 可用性、面部/肖像授权、上传限制、定价、区域可用性或模型名称的事实性声明之前:

1. 加载 `references/seedance/api-status.md`
2. 检查 `last_verified` 日期
3. 将每个端点/模型 ID/价格/区域/授权要求视为平台特定
4. 实施前重新检查实时文档

### 已知模型 ID (截至 2026-06-20)

| 平台 | 模型 ID |
|------|---------|
| Volcengine Ark | `doubao-seedance-2-0-260128` |
| Volcengine Ark (Fast) | `doubao-seedance-2-0-fast-260128` |
| Volcengine Ark (Mini) | `doubao-seedance-2-0-mini-260615` |
| BytePlus (Mini) | `dreamina-seedance-2-0-mini-260615` |
| Runway | `seedance2` |

---

## 文件清单

| 类别 | 数量 | 位置 |
|------|:----:|------|
| 根技能 | 1 | skills/seedance/SKILL.md |
| 子技能 | 28 | skills/seedance/seedance-*/ |
| 参考文档 | 60+ | references/seedance/ |
| 脚本 | 15 | scripts/seedance/ |
| Schema | 5 | schemas/seedance/ |
| 示例 | 20 | examples/seedance/ |
| Eval cases | 126 | evals/seedance/ |

---

_版本: v6.6.0 (2026-07-04 原版) → OpenGod 真集成 v10.4 (2026-07-24)_
_来源: Emily2040/seedance-2.0 (MIT License)_
_集成深度: 🟢 真集成 — 完整技能包原样搬入，28 子技能 + 60 参考 + 15 脚本全部可用_
