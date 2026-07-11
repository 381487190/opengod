# Video Production 视频工厂 v2.0 — 融合版

来源: OpenMontage(#1, 29.8k stars) + agnes-video-gen + agnes-image-gen + ai-manhua-storyboard-director

---

## 12 条视频生产线

| # | 流水线 | 产出 | 最佳场景 | 引擎 |
|---|--------|------|---------|------|
| 1 | Animated Explainer | AI解说教育视频 | 教程/科普 | agnes-video-gen |
| 2 | Animation | 动态图形/文字动画 | 社媒/产品演示 | agnes-video-gen |
| 3 | Avatar Spokesperson | 虚拟人视频 | 企业/培训 | agnes-video-gen |
| 4 | Cinematic | 电影级预告片 | 品牌/推广 | agnes-video-gen |
| 5 | Clip Factory | 长视频→短视频批量 | 内容再利用 | agent-browser |
| 6 | Documentary Montage | 库存素材蒙太奇 | 视频论文/B-roll | agnes-video-gen |
| 7 | Hybrid | 素材+AI增强视觉 | 现有素材升级 | agnes-video-gen |
| 8 | Localization & Dub | 字幕/配音/翻译 | 多语分发 | TTS + 翻译 |
| 9 | Podcast Repurpose | 播客→视频 | 音频内容视频化 | agnes-video-gen |
| 10 | Screen Demo | 软件屏幕录制 | 产品演示 | agent-browser |
| 11 | Talking Head | 演讲者视频 | 演讲/Vlog | agnes-video-gen |
| 12 | AI Short Film | AI短片 | 创意叙事 | agnes-video-gen |

---

## 核心技能映射（不要重复造轮子）

### agnes-video-gen — Agnes AI 视频生成（用户已安装）

**覆盖所有视频生成场景**:

```
文生视频:
  场景: 用户描述 → AI 生成完整视频
  调用: agnes-video-gen (agnes-video-v2.0 模型)

图生视频:
  场景: 用户提供图片 → 图片转视频
  调用: agnes-video-gen (图生视频模式)

多图视频:
  场景: 多张图片 → 按顺序合成视频
  调用: agnes-video-gen (多图视频模式)

关键帧动画 (⭐⭐⭐ 重点):
  场景: 多张关键帧 → AI 插值生成平滑动画
  调用: agnes-video-gen (关键帧动画模式)
  适用: AI漫剧《重生之我在原始部落当女王》等关键帧动画项目
```

### ai-manhua-storyboard-director — 漫剧分镜导演（用户已安装）

**用于 AI漫剧/短片的故事板阶段**:

```
剧本 → 分镜导演 → 标准化分镜提示词 → 逐帧生成

12大核心模块:
  分镜基础/世界观画风/剧情叙事/角色标准化/空间场景/
  环境时空/光影布光/色彩影调/摄影镜深参数/情绪反差/
  画质标准/反向约束

典型流程 (AI漫剧):
  剧本 → ai-manhua-storyboard-director → 分镜提示词
      → agnes-video-gen(关键帧动画) → 成片
```

### agnes-image-gen — 配图/关键帧生成

```
场景: 视频需要静态画面/封面/关键帧
调用: agnes-image-gen (agnes-image-2.1-flash 文生图)
覆盖: Scene_Plan 阶段的每一帧配图
```

---

## AI漫剧专用工作流（《重生之我在原始部落当女王》）

```
Phase 1: 剧本创作
  工具: LLM + Content-Factory
  输出: 分场剧本 + 角色设定 + 世界观

Phase 2: 分镜设计
  工具: ai-manhua-storyboard-director skill ← 核心！
  输出: 每场戏的标准化分镜提示词
  (角色/场景/光影/色调/镜头参数 全覆盖)

Phase 3: 关键帧生成
  工具: agnes-image-gen
  输出: 每个关键帧的高质量图片

Phase 4: 关键帧动画
  工具: agnes-video-gen (关键帧动画模式) ← 核心！
  输出: AI插值生成的流畅动画视频

Phase 5: 后期合成
  工具: FFmpeg (如有)
  输出: 字幕 + BGM + 成片
```

---

## 标准生产流水线 (7阶段) — 工具映射

```
Research → Proposal → Script → Scene_Plan → Assets → Edit → Compose
  研究       提案       脚本       分镜        素材      剪辑     合成

Research:
  工具: WebSearch/WebFetch
  产出: 同类视频分析 + 趋势数据

Proposal:
  工具: LLM + workflow-engine
  产出: 视频提案(需用户确认)

Script:
  工具: LLM + (漫剧用 ai-manhua-storyboard-director)
  产出: 分镜脚本

Scene_Plan:
  工具: ai-manhua-storyboard-director (漫剧) 或 手动分镜
  产出: 每场戏的标准化提示词

Assets:
  工具: agnes-image-gen (图片) / agnes-video-gen (视频片段)
  产出: 所有视觉素材

Edit:
  工具: workflow-engine (编排顺序)
  产出: 素材时间线

Compose:
  工具: agnes-video-gen (多图视频/关键帧动画 合成)
  产出: 最终 MP4 视频
```

---

## 工具评分矩阵 (7维度) — 内置评估

| 维度 | 权重 | 说明 | 评估对象 |
|------|:--:|------|---------|
| 任务适配度 | 30% | 是否最适合该任务 | 流水线匹配 |
| 输出质量 | 20% | 画面/音频质量 | AI 模型 |
| 控制特性 | 15% | 可控参数数量 | prompt 精度的 |
| 可靠性 | 15% | 失败率/稳定性 | API 稳定性 |
| 成本效率 | 10% | API费用 | 费用预算 |
| 延迟 | 5% | 生成速度 | 等待时间 |
| 连续性 | 5% | 风格一致性 | 多帧连贯 |

---

## 在 OpenGod 中的执行方式

```
用户说"做视频/做动画/做短片"
  │
  ├─ 是 AI漫剧/动画?
  │   └─ YES → 加载 ai-manhua-storyboard-director + agnes-video-gen
  │             执行 AI漫剧专用工作流
  │
  ├─ 是图文转视频?
  │   └─ YES → agnes-video-gen (文生视频/图生视频/多图视频)
  │
  ├─ 需要关键帧动画?
  │   └─ YES → agnes-video-gen (关键帧动画模式)
  │             先 agnes-image-gen 出关键帧 → 再合成动画
  │
  └─ 是屏幕录制/长视频剪辑?
      └─ YES → agent-browser + FFmpeg
```

---

_版本: v2.0 (2026-07-02) — 融合 agnes-video-gen + ai-manhua-storyboard-director + agnes-image-gen 全套视频能力_
