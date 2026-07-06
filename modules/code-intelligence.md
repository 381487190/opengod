# Code Intelligence 代码智能 — 原生模块

来源融合: superpowers + spec-kit(#21, 88K) + 通用代码质量最佳实践

> 写完代码只是第一步。Code Review、测试、安全、性能——把代码从"能跑"变成"能用"。

---

## 代码智能四阶段

```
编写代码 → Code Review → 测试生成 → 优化建议
   │           │            │           │
   ▼           ▼            ▼           ▼
security-audit code-intelligence code-intelligence code-intelligence
(安全检查)    (质量检查)      (自动测试)    (性能/规范)
```

---

## 阶段1: Code Review（代码审查）

### 自动审查维度

AI 读完代码后自动检查：

```
✓ 安全漏洞 (注入/泄露/权限)
✓ 代码规范 (命名/格式/注释)
✓ 错误处理 (try-catch/边界条件)
✓ 性能问题 (N+1查询/循环嵌套/内存泄露)
✓ 可维护性 (函数长度/重复代码/耦合度)
✓ 兼容性 (浏览器/Node版本/Python版本)
✓ 类型安全 (TypeScript类型/类型注解)
```

### Review 报告模板

```markdown
# Code Review - [文件名]

## 总体评分: 7.5/10

## 问题清单

| 等级 | 位置 | 问题 | 建议修复 |
|:--:|------|------|---------|
| 🔴 严重 | L45 | SQL注入风险 | 使用参数化查询 |
| 🔴 严重 | L128 | 硬编码密钥 | 移到 .env |
| 🟡 警告 | L67 | 未处理异常 | 添加 try-catch |
| 🟡 警告 | L200 | 函数过长(80行) | 拆分为3个函数 |
| 🟢 建议 | L15 | 变量命名不规范 | 改为 camelCase |
| 🟢 建议 | L89 | 缺少注释 | 添加函数说明 |

## 修复后的代码

[具体的修复代码]
```

---

## 阶段2: 测试生成

### 测试策略路由

```
代码类型 → 测试方案:

  API接口 → 集成测试 (请求/响应/状态码)
  工具函数 → 单元测试 (输入/输出/边界)
  前端组件 → 组件测试 (渲染/交互/状态)
  数据库 → 数据测试 (CRUD/事务/约束)
  定时任务 → 定时测试 (cron触发/结果验证)
```

### 自动测试生成模板

```python
# 用户写了这个函数:
def calculate_discount(price, user_level):
    if user_level == "vip":
        return price * 0.8
    elif user_level == "gold":
        return price * 0.9
    else:
        return price

# AI 自动生成测试:
def test_calculate_discount_vip():
    assert calculate_discount(100, "vip") == 80

def test_calculate_discount_gold():
    assert calculate_discount(100, "gold") == 90

def test_calculate_discount_normal():
    assert calculate_discount(100, "normal") == 100

def test_calculate_discount_edge():
    assert calculate_discount(0, "vip") == 0
    assert calculate_discount(-100, "gold") == -90

def test_calculate_discount_invalid():
    with pytest.raises(Exception):
        calculate_discount(100, None)
```

---

## 阶段3: 性能优化

### 常见性能模式

```
问题 → 方案:

  重复计算 → 缓存(memoize)/预计算
  N+1查询 → 批量查询/join
  大循环 → 分页/流式处理
  同步阻塞 → 异步(async/await)
  内存泄露 → 闭包清理/事件解绑
  大文件 → 分块读取/stream
  CSS阻塞 → 懒加载/代码分割
  API慢 → 并发请求(Promise.all)/缓存
```

### 优化报告模板

```markdown
# 性能分析 - [项目名]

## 瓶颈发现
1. [函数A] 数据库N+1查询 → 每条记录触发一次SQL → 100条=100次查询
2. [函数B] 同步文件读取 → 阻塞事件循环 → 页面卡顿3秒
3. [组件C] 不必要的重渲染 → 每次状态变化重绘全树

## 优化方案

### 修复1: 批量查询
- Before: 100次SQL查询
- After: 1次JOIN查询
- 预计提升: 50x

### 修复2: 异步读取
- Before: 3秒阻塞
- After: 0ms阻塞(后台读取)
- 预计提升: 页面不卡顿

### 修复3: React.memo
- Before: 每次重渲染100个组件
- After: 仅重渲染变化的1个
- 预计提升: 100x
```

---

## 阶段4: 重构建议

### 何时建议重构

```
触发条件:
  □ 函数超过50行
  □ 重复代码超过3处
  □ 嵌套超过4层
  □ 参数超过5个
  □ 文件超过500行
  □ 混合关注点(UI+逻辑+数据)
```

---

## 编程语言支持矩阵

| 语言 | Review | 测试 | 优化 | 重构 |
|------|:--:|:--:|:--:|:--:|
| Python | ✅ | ✅ pytest | ✅ | ✅ |
| JavaScript/TS | ✅ | ✅ jest | ✅ | ✅ |
| PHP | ✅ | ✅ PHPUnit | ✅ | ✅ |
| HTML/CSS | ✅ | ⚠️ | ✅ | ✅ |
| Lua (DST Mod) | ✅ | ⚠️ | ✅ | ✅ |
| SQL | ✅ | ✅ | ✅ | ✅ |
| Shell/Bash | ✅ | ⚠️ | ✅ | ⚠️ |
| YAML/JSON | ✅ | ⚠️ | — | — |

---

## 与已有模块的分工

| 场景 | 用哪个模块 |
|------|-----------|
| 代码安全漏洞 | **security-audit.md** (XSS/SQL注入/命令注入) |
| 代码质量/规范 | **code-intelligence.md** 🆕 (Review/重构/可维护性) |
| 自动测试 | **code-intelligence.md** 🆕 (单元/集成/边界) |
| 性能优化 | **code-intelligence.md** 🆕 (查询/缓存/异步) |
| Claude Code源码研究 | **cc-haha-codex skill** |
| 代码库索引 | **codebase-memory MCP** |

---

## 在 OpenGod 中的执行方式

```
用户写完代码后 / 说"帮我Review"
  │
  ├─ 有安全风险?
  │   └─ 同时触发 security-audit.md + code-intelligence.md
  │
  ├─ 需要测试?
  │   └─ code-intelligence.md 阶段2 → 生成测试文件
  │
  ├─ 代码太慢?
  │   └─ code-intelligence.md 阶段3 → 性能分析
  │
  └─ 代码太乱?
      └─ code-intelligence.md 阶段4 → 重构建议
```

---

---

## 阶段5: 子代理驱动开发审查 (v7.0 新增 — 融合 obra/superpowers)

### 与 subagent-dev.md 协同

当使用 subagent-dev.md 进行子代理驱动开发时，本模块提供审查侧的技术实现。

### 审查请求流程

```
子代理完成任务
  │
  ├─ 阶段1: 规范合规性审查
  │     对照计划检查:
  │     [ ] 文件路径与计划一致？
  │     [ ] 接口/类型签名与计划一致？
  │     [ ] 所有功能点都实现了？
  │     [ ] 没有引入未计划的变更？
  │     └─ 不合规 → 退回修改
  │
  ├─ 阶段2: 代码质量审查  
  │     对照本模块的阶段1-4:
  │     [ ] 安全漏洞检查
  │     [ ] 代码规范检查
  │     [ ] 错误处理检查
  │     [ ] 性能问题检查
  │     [ ] TDD 流程正确执行 (RED→GREEN→REFACTOR)
  │     └─ 质量问题 → 生成修复建议
  │
  └─ 审查报告 → 通知 subagent-dev.md 继续/阻塞
```

### TDD 强制检查清单

审查子代理工作时，必须检查 TDD 合规性:

```
□ 是否先写了测试（RED）？
  → 如果测试不存在 → 严重违规，退回
  → 如果先写实现后写测试 → 严重违规，退回

□ 测试是否先失败（验证测试有效性）？
  → 如果测试一开始就通过 → 测试无效，需要重写

□ 实现代码是否为"恰好通过"的最小代码？
  → 如果实现过度设计了 → 警告，要求精简

□ 是否执行了 REFACTOR？
  → 如果代码质量不达标 → 警告

□ 最终测试是否全部通过？
  → 如果有失败 → 阻塞，直到修复
```

### 审查问题分级（obra/superpowers 风格）

```
🔴 CRITICAL — 阻塞流程
  功能不正确 / 安全漏洞 / 严重性能问题
  → 子代理必须修复后才能继续

🟡 MAJOR — 需要修复
  代码风格 / 可读性 / 不够简洁
  → 子代理需要修复，但不阻塞其他任务

⚪ MINOR — 建议优化
  最佳实践 / 可选改进
  → 记录在案，可后续处理
```

### 审查报告模板（精简版 — 配合 token-economy.md）

```
## Review: [文件名]

🔴 L45: SQL注入 → 用参数化查询
🔴 L128: 硬编码密钥 → 移到 .env
🟡 L67: 函数太长(80行) → 拆成3个
⚪ L15: 命名 → camelCase

TDD: ✅ RED→GREEN→REFACTOR 全部通过
测试: ✅ 6/6 通过
```

---

## 版本
- v2.0 (2026-07-06): 新增子代理审查流程、TDD强制检查、obra/superpowers 审查分级
- v1.0 (2026-07-02): 融合 superpowers + spec-kit 代码智能最佳实践_
