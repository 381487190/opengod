# OpenGod 集成深度矩阵 (INTEGRATION.md)

> ⚠️ **宿主依赖声明（必读）**：OpenGod 本身**不捆绑任何工具**，全部是 markdown。
> 下表 🟢 标记的"可用"指"模块正确引用了**你宿主（WorkBuddy）已安装的技能 / MCP / 工具**，于是能路由过去运行"——
> 它**不是** opengod 内部集成的代码。
> 如果你把 opengod 装到一台**没有** agnes/westock/ima 等技能的宿主上，这些 🟢 模块会直接失效（变成死链）。
> 因此准确说法是 **🟢 宿主已装(需宿主提供)**，而非"真集成进 opengod"。

图例：
- 🟢 宿主已装 = 模块引用的工具**由你的宿主环境提供**（agnes/westock/ima 技能、WebSearch/Agent 内建等），opengod 自身不携带
- 🟡 方法论 = 借鉴开源项目思路，用宿主原生能力复刻，未安装该项目
- ⚪ 需安装 = 运行 setup.sh 后由真依赖支撑（仓库本身仍不捆绑）

---

## 感知层

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| agent-reach | 🟢 | WebSearch / WebFetch / ima-mcp / lexiang / westock / conversation_search | 路由表与宿主工具名对齐，默认可用 |
| intelligence | 🟡 | WebSearch + ima-mcp（舆情思路借鉴 TrendRadar/BettaFish/last30days） | 思路复刻，未装原项目 |
| rag-knowledge | 🟢 | ima-mcp / lexiang | 真 MCP |
| document-intelligence | 🟢 | Read(PDF/OCR) | 宿主读文件 |
| browser-automation | 🟢 | agent-browser(MCP) / WebFetch | 真浏览器 MCP 已接 |

## 认知层

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| 河洛引擎 (SKILL.md) | 🟢 | 宿主推理 + 强制文本产出 | 决策框架，靠模型本身 |
| deep-thinking | 🟡 | 宿主推理（无工具调用） | 纯方法论，合理 |
| claude-code-brain | 🟢 | Agent / Task / TaskOutput | 真子代理工具 |
| hermes-agent | 🟡→🟢 | 宿主记忆（setup 装 SkillOpt 后增强） | 自进化思路 |
| agent-loop | 🟡→🟢 | Agent / TeamCreate（setup 装 pydantic-ai 后增强） | 编排思路 |
| workflow-engine | 🟡 | 文档（无工具调用） | 纯方法论 |
| memory-fusion | 🟢 | 宿主 memory 文件 | 真记忆系统 |
| self-healing | 🟢 | 宿主 memory 写入 | 真记忆系统 |

## 行动层 · 工程

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| subagent-dev | 🟢 | Agent / TeamCreate / Task | 真子代理（借 obra/superpowers 思路） |
| token-economy | 🟡 | 宿主输出压缩（借 caveman 思路） | 纯方法论 |
| code-intelligence | 🟢 | Grep / Glob / Read / Bash | 真代码工具 |
| security-audit | ⚠️🟡 | 文档 + 建议 manual 调 kali | **旧版虚标🟢(kali-pentest)；实际模块内无真调用**，已更正为🟡 |
| game-dev | 🟢 | 文档 + 宿主写文件 | DST Mod 思路 |

## 行动层 · 站长专属

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| seo-geo-optimization | 🟡 | 文档（无工具调用） | 纯方法论 |
| devops-deployment | 🟢 | Bash / git | 真命令执行 |
| mcp-server-builder | 🟢 | Write / Bash | 真写文件 |

## 行动层 · 金融

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| stock-analysis | 🟢 | westock-data / westock-tool / neodata / wb-finance | 真金融技能（借 dexter 思路） |
| finance | 🟢 | wb-finance-skill / westock | 真金融总入口 |

## 行动层 · 内容

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| content-factory | 🟢 | agnes-cms-publisher / Write | 真生成技能 |
| industry-adapter | 🟡 | 文档（无工具调用） | 行业提示词模板 |
| video-production | 🟢 | agnes-video-gen / ai-manhua-storyboard-director | 真视频技能 |
| voice-audio | 🟡 | 文档（agnes 未含语音真依赖） | 思路为主 |
| academic-writing | 🟢 | Write / Read | 真写文件 |
| prompt-reverser | 🟢 | Read(图片) + 提示词反推 | 真读图 |
| knowledge-distillation | 🟢 | Read(原文) + Write(SKILL) | 真读写 |
| data-science | 🟢 | 宿主 Python(pandas/numpy) + 可视化组件 | **落地示范见下** |

### data-science 宿主可用示范

`data-science.md` 里的 pandas 脚本模板是**真能跑**的。宿主有 Python 执行环境时，流程为：

```
Read(数据文件) → 识别格式 → Bash/Python 执行 pandas 分析 → show_widget(chart) 出图 → Write(报告)
```

要让它"宿主可用"，确保宿主提供 Python 执行通道（WorkBuddy 的 Bash/Python 工具即可），脚本无需额外安装。

## 行动层 · 设计

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| website-cloner | 🟡 | 文档（克隆思路） | 纯方法论 |
| penpot | 🟡 | 文档（无工具调用） | 纯方法论 |
| ui-ux-skill | 🟡 | 文档（无工具调用） | 纯方法论 |

## 辅助层

| 模块 | 深度 | 真实工具链 | 备注 |
|------|:--:|-----------|------|
| portability | 🟡 | 文档（跨平台指南） | 纯方法论 |
| openhuman | 🟢 | 宿主记忆文件 | 真记忆 |

---

## 集成深度汇总（宿主依赖视角）

- **🟢 宿主已装（默认即用，靠你的宿主提供，opengod 不携带）**：agent-reach, rag-knowledge, document-intelligence, browser-automation, 河洛引擎, claude-code-brain, memory-fusion, self-healing, subagent-dev, code-intelligence, devops-deployment, mcp-server-builder, stock-analysis, finance, content-factory, video-production, academic-writing, prompt-reverser, knowledge-distillation, data-science, openhuman
- **🟡 方法论（默认即此，不装也能用）**：intelligence, deep-thinking, hermes-agent, agent-loop, workflow-engine, token-economy, security-audit, game-dev, seo-geo-optimization, industry-adapter, voice-audio, website-cloner, penpot, ui-ux-skill, portability
- **⚪→🟢（setup 后升级，仍由宿主/外部提供，非 opengod 捆绑）**：scrapling(agent-reach), skillopt(hermes), pydantic-ai(agent-loop), knowledge-storm(content-factory), chrome-devtools-mcp / playwright-mcp(browser-automation, npx 按需)

> 结论：本仓库**默认有 21 个模块引用了宿主已装工具**，所以你在自己的 WorkBuddy 上能直接用；
> 但它们**不是 opengod 内部集成的代码**，换台没装这些技能的宿主就失效。
> 所谓"12/13 真集成""融合 Top50"的旧标注不实——那些 git clone 下来的项目默认并未被模块真调用，且 opengod 自身零可执行文件。

### 本机实测可用性提醒（2026-07-11 核对）
- ✅ agnes-* 系列技能：已装于 `~/.workbuddy/skills/`
- ✅ westock-data / westock-tool / wb-finance-skill：宿主内建技能
- ✅ ima-mcp：connector 已连接
- ⚠️ lexiang：技能文件在，但 **connector 当前 disconnected** → 引用 lexiang 的模块（agent-reach / rag-knowledge）在本机实际调不通，需先连上乐享
- ✅ WebSearch / Agent / Grep / Glob / Read / Bash：宿主内建，恒可用
