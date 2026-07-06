# MCP Server 构建器 v1.0 — 站长专属 (v8.0)

> **定位**: 让 OpenGod 不仅能使用 MCP 服务器，还能**构建和发布** MCP 服务器
> **背景**: MCP 生态已超 2000+ 服务器，是 AI Agent 能力和 WorkBuddy 平台的核心扩展方式
> **目标**: 10分钟内从零构建一个可用的 MCP 服务器，发布到 GitHub/npm/PyPI

---

## 一、MCP 协议核心概念

### MCP 架构

```
AI Agent (客户端)
    │
    ├─ MCP 协议 (JSON-RPC 2.0)
    │
    ▼
MCP Server
    ├─ Tools (工具) → 可被 AI 调用的函数
    ├─ Resources (资源) → 可被 AI 读取的数据
    └─ Prompts (提示词) → 可复用的模板
```

### 三种资源类型

| 类型 | 类比 | 用途 |
|------|------|------|
| **Tools** | API 端点 | **AI主动调用**，执行操作（发邮件/查数据/写文件） |
| **Resources** | REST 资源 | **AI按需读取**，获取数据（读文件/查数据库） |
| **Prompts** | 模板 | **AI按需加载**，复用提示词（代码审查/翻译模板） |

### 快速鉴别: Tools vs Resources

```
🧰 Tool: "我想给我的模型添加一个能让它发送邮件的功能"
  → 用 Tool (AI主动发起的操作)

📄 Resource: "我想给模型读某个文件的内容"
  → 用 Resource (AI按需读取的数据)

💡 Prompt: "我想给模型一个代码审查的模板"
  → 用 Prompt (复用的提示词模板)
```

---

## 二、构建 MCP 服务器

### 方法1: Python FastMCP（推荐，最快上手）

```python
# server.py — 一个完整的 MCP 服务器示例
from mcp.server.fastmcp import FastMCP

# 创建服务器实例
mcp = FastMCP("my-tools")

# ===== Tools (AI主动调用) =====

@mcp.tool()
def calculate_gcd(a: int, b: int) -> int:
    """计算两个整数的最大公约数"""
    import math
    return math.gcd(a, b)

@mcp.tool()
def search_local_docs(query: str) -> str:
    """在本地文档中搜索关键词
    
    Args:
        query: 搜索关键词
    Returns:
        匹配的文档路径和摘要
    """
    # 实现搜索逻辑
    return f"搜索 '{query}' 的结果..."

# ===== Resources (AI按需读取) =====

@mcp.resource("file:///logs/app.log")
def get_app_log() -> str:
    """读取应用日志文件"""
    with open("/var/log/app.log", "r") as f:
        return f.read()

# ===== Prompts (可复用模板) =====

@mcp.prompt()
def review_code(code: str) -> str:
    """代码审查模板"""
    return f"""请审查以下代码:
{code}

检查:
1. 安全漏洞
2. 性能问题
3. 代码质量
"""

# 启动服务器
if __name__ == "__main__":
    mcp.run()
```

### 方法2: TypeScript (适合 npm 生态)

```typescript
// server.ts
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

const server = new Server({
  name: "my-tools",
  version: "1.0.0",
}, {
  capabilities: { tools: {} }
});

// 定义 Tool
server.setRequestHandler('tools/call', async (request) => {
  const { name, arguments: args } = request.params;
  
  switch (name) {
    case 'calculate_gcd':
      const { a, b } = z.object({
        a: z.number(),
        b: z.number()
      }).parse(args);
      return { content: [{ type: 'text', text: String(gcd(a, b)) }] };
    default:
      throw new Error(`Unknown tool: ${name}`);
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
```

---

## 三、MCP 服务器发布流程

### 发布到 npm (JavaScript/TypeScript)

```bash
# 1. 初始化项目
npm init -y
npm install @modelcontextprotocol/sdk

# 2. 构建
npx tsc

# 3. 发布到 npm
npm publish

# 4. 用户安装
npx your-mcp-server@latest
```

### 发布到 PyPI (Python)

```bash
# 1. 安装构建工具
pip install build twine

# 2. 创建 pyproject.toml
cat > pyproject.toml << EOF
[build-system]
requires = ["setuptools", "wheel"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "your-mcp-server"
version = "0.1.0"
description = "Your MCP Server Description"
requires-python = ">=3.10"
dependencies = ["mcp"]
EOF

# 3. 构建和发布
python -m build
python -m twine upload dist/*

# 4. 用户安装
pip install your-mcp-server

# 5. 用户运行
your-mcp-server
```

### 发布到 GitHub + WorkBuddy 配置

```bash
# 1. 推送到 GitHub
git init
git add .
git commit -m "feat: my MCP server"
git remote add origin https://github.com/你的账号/my-mcp-server.git
git push -u origin main

# 2. 用户配置到 WorkBuddy (~/.workbuddy/mcp.json)
# {
#   "mcpServers": {
#     "my-tools": {
#       "command": "npx",
#       "args": ["-y", "your-mcp-server@latest"]
#     }
#   }
# }
```

---

## 四、常见 MCP 服务器模板

### 模板1: 数据库查询服务器

```python
@mcp.tool()
def query_database(sql: str) -> list:
    """执行 SQL 查询并返回结果
    
    Args:
        sql: SQL 查询语句
    """
    import sqlite3
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()
    cursor.execute(sql)
    return cursor.fetchall()
```

### 模板2: 文件操作服务器

```python
@mcp.tool()
def read_file(path: str) -> str:
    """读取文件内容"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

@mcp.resource("file:///data/report.pdf")
def get_report() -> bytes:
    """读取报告文件"""
    with open("/data/report.pdf", "rb") as f:
        return f.read()
```

### 模板3: API 包装服务器

```python
@mcp.tool()
def fetch_weather(city: str) -> dict:
    """获取指定城市的天气
    
    Args:
        city: 城市名称
    """
    import requests
    resp = requests.get(f"https://api.weather.com/{city}")
    return resp.json()
```

---

## 五、MCP 服务器最佳实践

### 命名规范

```
工具命名: verb_noun 格式
  ✅ search_documents, send_email, calculate_price
  ❌ docSearch, emailSender, price_calc

参数命名: 全小写+下划线
  ✅ query, max_results, include_archived
  ❌ queryString, maxResults, includeArchived
```

### 描述规范

```
Tool 描述: 告诉 AI 什么时候用这个工具
  ✅ "搜索本地文档中的关键词。当你需要查找用户之前创建的笔记或文件时使用。"
  ❌ "一个搜索工具"

参数描述: 告诉 AI 每个参数的含义
  ✅ "搜索关键词。用用户原始问题中的关键词。"
  ❌ "query"
```

### 安全原则

```
✅ 必须做:
  - 对用户输入进行参数校验 (使用 Pydantic/Zod)
  - 限制文件访问范围 (沙箱路径)
  - 添加操作确认步骤 (涉及修改的操作先返回预览)
  - 记录所有操作日志

❌ 禁止做:
  - 自动执行系统级命令
  - 无限制的文件读写
  - 存储用户凭据
  - 自动提交修改类操作
```

### 必须实现的 Tools

| Tool | 用途 | 是否必须 |
|------|------|:-------:|
| `list_tools` | 列出所有可用工具 | ✅ 自动 |
| `greeting` / `hello` | 测试服务器是否在线 | ✅ 建议 |
| 核心业务 tool | 服务器的主要功能 | ✅ 必须 |

---

## 六、WorkBuddy 平台适配

### 配置方式

WorkBuddy 通过 `~/.workbuddy/mcp.json` 管理 MCP 服务器:

```json
{
  "mcpServers": {
    "my-server": {
      "command": "python",
      "args": ["-m", "my_mcp_server"],
      "env": {
        "API_KEY": "xxx"
      }
    },
    "web-server": {
      "url": "http://localhost:8080/mcp",
      "headers": {
        "Authorization": "Bearer xxx"
      }
    }
  }
}
```

### 适配要点

| 场景 | stdio 模式 | HTTP/SSE 模式 |
|------|:---------:|:------------:|
| 本地工具 | ✅ 推荐 | ❌ 没必要 |
| 远程服务 | ❌ | ✅ 推荐 |
| 无需额外依赖 | ✅ | ❌ 需要 Web 服务器 |
| 实时响应 | ✅ | ⚠️ 有网络延迟 |

---

## 七、与 OpenGod 其他模块协同

| 模块 | 协同方式 |
|------|---------|
| agent-reach.md | MCP 服务器扩展搜索能力 |
| portability.md | MCP 服务器分发部署 |
| subagent-dev.md | 使用子代理开发 MCP 服务器 |
| devops-deployment.md | MCP 服务器的发布流程 |
| content-factory.md | MCP 服务器可封装内容生产为可调用 API |

---

_版本: v1.0 (2026-07-06) — MCP 服务器构建器，2000+ MCP 生态扩展_
