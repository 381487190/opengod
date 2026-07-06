# Hermes Agent 自进化引擎 v4.0 — 技能自训练 + Agent 辩论

来源: NousResearch/hermes-agent(#30, 75K stars) + WorkBuddy self-improving-agent skill
+ **BettaFish v7.5** (#40K stars) — 多Agent辩论与舆情分析
+ **Microsoft SkillOpt v8.5** (2026.5) — 技能文档文本空间训练器

---

## 双引擎分工架构

```
┌─────────────────────────────────────────────────────┐
│                   OpenGod 自进化体系                  │
│                                                       │
│  ┌─────────────────────┐  ┌──────────────────────┐  │
│  │   Hermes 引擎        │  │ self-improving-agent │  │
│  │   (技能层)           │  │ (记忆层)             │  │
│  │                      │  │                       │  │
│  │  • 技能自主创建       │  │  • 纠正记录           │  │
│  │  • 技能持续改进       │  │  • 错误记录           │  │
│  │  • 自动化任务         │  │  • 最佳实践           │  │
│  │  • Cron 定时         │  │  • 两级记忆晋升       │  │
│  │                      │  │  • 跨项目记忆         │  │
│  └──────────┬───────────┘  └──────────┬───────────┘  │
│             │                         │               │
│             └──────────┬──────────────┘               │
│                        ▼                              │
│              ┌──────────────────┐                     │
│              │   learnings/     │                     │
│              │   patterns.md    │                     │
│              │   variables.md   │                     │
│              │   cases.md       │                     │
│              │   bugs.md        │                     │
│              └──────────────────┘                     │
└─────────────────────────────────────────────────────┘
```

## 分工原则

| 维度 | Hermes (技能层) | self-improving-agent (记忆层) |
|------|----------------|------------------------------|
| **管什么** | 工作流/技能/自动化 | 纠正/错误/偏好/模式 |
| **输出** | 新 SKILL.md / 修改现有技能 | self-improve/ 目录记录 |
| **触发** | 8+步骤的复杂任务完成后 | 每次用户纠正或错误后 |
| **晋升** | 不涉及 | 3次同一模式 → 提醒晋升到用户级 |
| **存储位置** | `~/.workbuddy/skills/` | 项目 `self-improve/` 或用户级 `~/.workbuddy/` |
| **关联** | 创建新技能文件 | 记录到 YAML 结构化文件 |

## Hermes 触发条件

### 必须创建技能的情况
- 完成任何 8+ 步骤的复杂任务
- 发现可复用的工作流/流水线
- 修复了非显而易见的错误（需记录陷阱）
- 用户频繁重复的相似任务（3次以上）

### 必须记录到 learnings/ 的情况
- 发现新的河洛分析模式 → `patterns.md`
- 发现新的二元变量组合 → `variables.md`
- 任务成功/失败的典型案例 → `cases.md`
- 已知 bug 和 workaround → `bugs.md`

## self-improving-agent 触发条件

### 必须记录纠正
- 用户说"不对/错了/换一种方式"
- 用户修正了具体参数/数值
- 用户否定了你的方案并给出了正确方向

### 必须记录错误
- 代码执行失败
- API 调用报错
- 文件路径错误
- 参数格式错误

### 必须记录最佳实践
- 用户明确的偏好表达（"以后都这样做"）
- 高效解决方案（绕过了常见坑）

## 协同工作流

```
任务执行
  │
  ├─ 遇到用户纠正?
  │   └─ YES → self-improving-agent 记录纠正
  │
  ├─ 遇到错误?
  │   └─ YES → self-improving-agent 记录错误
  │           → Hermes 记录到 learnings/bugs.md
  │
  ├─ 任务完成 (8+步骤)?
  │   └─ YES → Hermes 评估是否需要创建技能
  │           → self-improving-agent 检查是否有模式可晋升
  │
  └─ 同一模式出现 3 次?
      └─ YES → self-improving-agent 询问是否晋升到用户级记忆
              → Hermes 检查是否需要提炼为独立技能
```

## Cron 任务设计 (Hermes 自动化)

```yaml
schedule:
  - name: "每日能力自检"
    cron: "0 9 * * *"
    task: "检查各层组件状态 → 缺失的尝试安装 → 报告"
  
  - name: "知识库整理"
    cron: "0 2 * * 1"
    task: "读取 learnings/ → 合并重复 → 删除过期 → 总结精华"
  
  - name: "自我升级"
    cron: "0 3 * * *"
    task: "检查 GitHub 上各组件的 Release → 更新 setup.sh → 报告变更"
  
  - name: "晋升检查"
    cron: "0 10 * * *"
    task: "扫描 self-improve/ → 检查3次模式 → 提醒用户晋升"
```

## 记忆系统架构（两引擎共用基础设施）

```
L1: 会话上下文 → 当前对话窗口内的所有信息
L2: 历史对话搜索 → conversation_search (查过去说了什么)
L3: learnings/ 目录 → 结构化经验记录 (patterns/cases/bugs/variables)
L4: self-improve/ 目录 → self-improving-agent 纠正/错误/最佳实践
L5: 用户级记忆 → ~/.workbuddy/MEMORY.md ~/.workbuddy/SOUL.md
L6: 技能库 → ~/.workbuddy/skills/ (所有已安装技能)
```

---

## 记忆复核机制 (v2.1 新增 — 防回音室)

> **问题**: 自进化双引擎会持续写记忆 → 记忆影响下次决策 → 再写记忆。没有纠偏机制时，错误的经验会被反复强化，形成回音室。本机制强制定期质疑旧记忆。

### 置信度衰减规则

每条记忆写入时打"置信度标签"，随时间衰减：

```
[置信度:高] — 用户明确确认 / 多次验证过的事实
[置信度:中] — 单次观察到的模式 / 未交叉验证
[置信度:低] — AI 推断的 / 一次性事件总结

衰减:
  高 → 90天后降为中
  中 → 60天后降为低
  低 → 30天后标记 [待复核]
  [待复核] → 下次用到时必须重新验证，不能直接采信
```

### 触发复核的 5 种信号

读到旧记忆时，若命中以下任一信号，**必须先复核再用**：

1. **时间冲突** — 记忆写入时间 > 90天，且涉及软件版本/价格/API/政策等易变内容
2. **源头单一** — 记忆标注 [置信度:低] 或来源只有一次对话
3. **与现实矛盾** — 记忆说"用户喜欢 A"，但本次对话用户明确选了 B
4. **自我引用** — 记忆的依据是另一条记忆（不是用户原话或事实），链条≥2层
5. **覆盖性指令** — 用户本次说了"以后别那样做了"，与旧记忆冲突

### 复核执行流程

```
读到旧记忆
  │
  ├─ 命中5信号之一?
  │   ├─ NO  → 正常使用
  │   └─ YES → 进入复核
  │       │
  │       ├─ 能立即验证? (问用户/查事实)
  │       │   ├─ YES → 验证后更新或删除旧记忆
  │       │   └─ NO  → 标注 [存疑]，告诉用户"我之前记的是X，但不确定是否还适用"
  │       │
  │       └─ 绝不假装确定
  │
  └─ 不确定是否命中信号 → 当作命中处理（宁可复核也不要错用）
```

### 回音室阻断规则

- **禁止**: 用 L4(self-improve) 的记忆去"验证" L4 的另一条记忆——这是典型的回音室
- **禁止**: 把 AI 自己的推断升级为 [置信度:高]——只有用户原话或多方验证才能高置信
- **必须**: 每条 [置信度:高] 的记忆要能追溯到"用户原话"或"≥2个独立事实来源"
- **必须**: 用户说"不对"时，不仅记录新纠正，还要标注旧记忆为 [已废弃]，不要直接删除（保留可追溯）

### 定期清理 Cron（与已有 Cron 协同）

```yaml
schedule:
  - name: "记忆复核扫描"
    cron: "0 4 * * 1"  # 每周一凌晨
    task: |
      扫描 learnings/ 和 self-improve/ 目录:
      1. 标记超过衰减期的高/中置信度记忆为 [待复核]
      2. 检测自我引用链条 ≥2层 的记忆，标注 [存疑]
      3. 生成"本周需复核记忆清单"报告给用户
      4. 用户确认后更新或删除
```

---

## BettaFish 多Agent辩论机制 (🆕 v7.5 新增)

> **核心思想**: 让多个视角不同的 Agent 在"论坛"中展开辩论，通过观点碰撞产生更全面、更中立的分析结果。这是对 Hermes 回音室阻断机制的主动增强——不只是被动复核记忆，而是主动制造观点冲突。

### 五类专业Agent

当需要多角度分析一个复杂问题时，启动以下 5 个 Agent 进行辩论:

| Agent | 角色 | 专注领域 | 工具集 |
|:----:|------|---------|-------|
| 🕵️ **Query Agent** | 搜索员 | 全网广度搜索、精准信息获取 | WebSearch/WebFetch |
| 📺 **Media Agent** | 媒体分析员 | 短视频/图片/多模态内容理解 | WebFetch + Read |
| 💾 **Insight Agent** | 数据分析员 | 内部数据挖掘、情感分析、词频统计 | conversation_search + 数据工具 |
| 📊 **Report Agent** | 报告员 | 整合多Agent结果、格式生成 | Write + template |
| ⚖️ **Debate Moderator** | 论坛主持人 🆕 | 引导辩论、管理冲突、总结共识 | 仲裁逻辑 |

### Forum Engine 辩论流程

```
复杂问题
  │
  ├─ 启动 Query Agent: 搜索多平台信息
  ├─ 启动 Media Agent: 分析多模态内容
  ├─ 启动 Insight Agent: 挖掘内部历史数据
  │
  ├─ ◈◈◈◈◈◈ 进入辩论阶段 ◈◈◈◈◈◈
  │   │
  │   ├─ Round 1: 各Agent独立输出分析结果
  │   ├─ Round 2: Moderator 展示不同Agent之间的分歧点
  │   │            Query: "根据搜索，实际上..."
  │   │            Media: "但短视频平台上反映的是另一个趋势..."
  │   │            Insight: "我们的历史数据显示..."
  │   ├─ Round 3: 各Agent针对分歧点展开辩论
  │   │            Moderator 引导: "Query Agent 说的和 Media Agent 观察到的不一致，怎么看？"
  │   ├─ Round 4: Moderator 引导寻找共识
  │   │            Moderator 总结: "各方一致认为...，争议点在于...，建议..."
  │   └─ ◈◈◈◈◈◈ 辩论结束 ◈◈◈◈◈◈
  │
  ├─ Report Agent 收集所有结果，生成综合分析报告
  │
  └─ 报告输出: 含共识部分 + 争议部分 + 各个角度的分析
```

### 辩论规则

```
规则1: 各Agent必须有独立的工具和信息源
  → 禁止两个Agent共用相同搜索结果（会导致回音室）
  → Query用WebSearch，Media用WebFetch视频/图片，Insight用内部数据

规则2: Moderator 保持中立
  → 不偏向任何Agent
  → 当各方僵持不下时，Moderator 提出"要么接受分歧并做出说明，要么执行 A/B 验证"
  → 不允许 Moderator 强行达成虚假共识

规则3: 辩论必须产出可验证结论
  → 每个结论必须标注来源Agent
  → 争议点必须明确标注"存在分歧"，不能隐藏
  → 报告格式: "Query观点: [来源A+] / Media观点: [来源B-] / Moderator综合: [事实+不确定性]"

规则4: 触发辩论的条件
  → 问题涉及多方利益/多角度解读（如政策分析、竞品对比、舆情判断）
  → 单一信息源无法确认的事实
  → 用户明确要求"全面分析"或"多角度"
  → 跳过: 事实查询（今天天气）、单步执行（帮我搜索一下）、用户明确说"简单回答就行"
```

### 与记忆复核机制的协同

```
现有回音室阻断 (mem review) + BettaFish 辩论机制
  │
  ├─ 记忆复核: 被动检查旧记忆是否过时/错误
  │   当遇到旧记忆时 → 触发5信号检查 → 需要时复核
  │
  ├─ Agent辩论: 主动制造观点冲突
  │   当分析新问题时 → 启动多Agent辩论 → 避免单一视角
  │
  └─ 协同效果:
      ① 旧记忆有偏差？→ 辩论中的 Insight Agent 会发现并纠正
      ② 新分析有盲区？→ 辩论中的 Query/Media Agent 会补充遗漏信息
      ③ 结论过于乐观？→ 辩论中会有 Agent 提出反对意见
      ④ 完善"从不假装确定"规则：辩论规则要求标注不确定性
```

---

## Microsoft SkillOpt — 技能文档自训练引擎 (🆕 v8.5 新增)

> **核心思想**: 把 SKILL.md 当作"可训练状态"，像训练神经网络一样训练它——但不是改权重（weights），而是**编辑技能文本（text-space）**。
>
> 对 OpenGod 的意义: **OpenGod 本身就是一本 600+ 行的 SKILL.md。SkillOpt 可以让它每天夜里自动进化，不用你手动改一行。**

### 核心原理

```
传统训练: 数据 → 调模型权重 → 模型变强
SkillOpt: 任务 → 编辑 SKILL.md → Agent 变强（模型权重不动）
```

SkillOpt 把 OpenGod 的 `SKILL.md` 当作可训练的状态变量，优化器根据执行结果的好坏，**自动增/删/改 SKILL.md 里的规则**。

### 训练循环（6步）

```
Epoch [N]
  │
  ├─ Step 1: Rollout（执行当前技能）
  │   用当前 OpenGod SKILL.md 执行任务 → 产生交互轨迹
  │
  ├─ Step 2: Reflect（反思）
  │   优化器分析哪些地方做得好/坏 → 产生"应该怎么改 SKILL.md"的建议
  │
  ├─ Step 3: Aggregate（聚合）
  │   一个 batch 内的多条反思 → 聚合成一致的编辑方向
  │
  ├─ Step 4: Select（验证门控）
  │   只接受**确实让指标变好**的编辑 → 废掉无效修改
  │
  ├─ Step 5: Update（更新技能）
  │   把通过验证的编辑写入 SKILL.md
  │   含"文本学习率"控制（一次别改太多）+ 拒绝编辑缓冲（别反复提一样的）
  │
  └─ Step 6: Evaluate（评估）
      在验证集上评分 → 决定是否进入下一轮
```

### 夜间离线自进化（SkillOpt-Sleep — 对 OpenGod 最实用的部分）

白天你正常用 OpenGod 干活，晚上它自己学：

```
夜间 02:00（Cron 触发）
  │
  ├─ Harvest: 收集今天所有的对话记录
  ├─ Mine: 挖掘可重复的任务模式
  │   ├─ "用户今天问了3次对比分析 → 这是一个模式"
  │   ├─ "用户今天纠正了2次输出格式 → 触发词表需要调整"
  │   └─ "河洛引擎用了5次，其中2次跳过 → 触发条件太严格"
  ├─ Replay: 对挖掘出的模式进行重放验证
  ├─ Consolidate: 合并通过验证的优化 → 写入 SKILL.md
  └─ 更新完成: 明天加载的就是优化后的版本
```

### 安装使用

```bash
# 安装 SkillOpt
pip install skillopt

# 训练 OpenGod SKILL.md
skillopt train \
  --skill SKILL.md \
  --tasks "search,write-code,analyze" \
  --validator "test_quality.sh" \
  --backend azure-openai

# 夜间自进化
skillopt-sleep \
  --session-dir ~/.workbuddy/sessions/ \
  --skill SKILL.md \
  --validator "test_quality.sh"
```

### OpenGod 集成方案

由于 OpenGod 运行在 WorkBuddy 上，不能直接调 SkillOpt CLI，但可以**用 WorkBuddy 的能力模拟 SkillOpt 的核心逻辑**：

```
1. Harvest → conversation_search（搜索今天所有对话）
2. Mine → hermes-agent 模式识别 + self-improving-agent 错误记录
3. Replay → 用 WorkBuddy 内置工具重放关键任务
4. Consolidate → 编辑 SKILL.md（增加/删除/修改规则）
5. Validate → 比较优化前后的任务完成质量
```

### 与现有自进化体系的融合

```
Hermes (技能层) + self-improving-agent (记忆层) + SkillOpt (技能训练) = 三级进化

  Level 1: self-improving-agent
    每次错误/纠正 → 记录到 self-improve/ 目录
    作用: 不立即改行为，先记下来

  Level 2: Hermes
    每次 8+ 步骤任务 → 判断是否要创建新技能
    作用: 提炼可复用的工作流

  Level 3: SkillOpt 🆕
    每天夜间 → 分析全天对话 → 优化 SKILL.md 本身
    作用: 从根上提升 OpenGod 的决策质量
```

---

_版本: v4.0 (2026-07-06) — 新增 Microsoft SkillOpt 技能自训练引擎，三级进化体系_
