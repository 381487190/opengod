# DevOps 工程部署引擎 v1.0 — 站长专属 (v8.0)

> **定位**: OpenGod 的工程部署中枢，负责自动安装、升级、跨平台分发、CI/CD
> **目标**: 让 OpenGod 能一键部署到任何平台，且自动保持最新

---

## 一、安装系统

### 一键安装脚本 (setup.sh 增强版)

```bash
#!/bin/bash
# OpenGod 通用安装器 v8.0
# 自动检测平台 + 安装 + 配置

set -e
OPENGOD_DIR="${OPENGOD_DIR:-$HOME/.workbuddy/skills/opengod}"

echo "⚡ OpenGod v8.0 安装器"
echo "========================="

# 1. 检测平台
detect_platform() {
  if [ -n "$WORKBUDDY_HOME" ]; then
    echo "workbuddy"
  elif command -v claude &>/dev/null; then
    echo "claude-code"
  elif [ -n "$CURSOR_HOME" ]; then
    echo "cursor"
  elif [ -n "$WINDSURF_HOME" ]; then
    echo "windsurf"
  elif [ -n "$GEMINI_HOME" ]; then
    echo "gemini-cli"
  else
    echo "unknown"
  fi
}

PLATFORM=$(detect_platform)
echo "📌 检测到平台: $PLATFORM"

# 2. 安装依赖
install_deps() {
  echo "[1/3] 安装基础依赖..."
  case "$(uname -s)" in
    Linux*)
      apt-get update && apt-get install -y git curl 2>/dev/null ||
      yum install -y git curl 2>/dev/null
      ;;
    Darwin*)
      brew install git curl 2>/dev/null
      ;;
    *)
      echo "⚠️  请手动安装 git 和 curl"
      ;;
  esac
}

# 3. 复制模块文件
install_modules() {
  echo "[2/3] 安装 OpenGod 模块..."
  case $PLATFORM in
    workbuddy)
      mkdir -p "$HOME/.workbuddy/skills/opengod"
      cp -r modules/ "$HOME/.workbuddy/skills/opengod/"
      echo "✅ 安装到 WorkBuddy"
      ;;
    claude-code)
      mkdir -p "$(pwd)/.claude/skills/opengod"
      cp -r modules/ "$(pwd)/.claude/skills/opengod/"
      echo "✅ 安装到 Claude Code"
      ;;
    cursor)
      mkdir -p "$HOME/.cursor/skills/opengod"
      cp -r modules/ "$HOME/.cursor/skills/opengod/"
      echo "✅ 安装到 Cursor"
      ;;
    *)
      echo "⚠️  未知平台，已复制到当前目录"
      cp -r modules/ ./opengod-modules/
      ;;
  esac
}

# 4. 配置完成
configure() {
  echo "[3/3] 配置完成!"
  echo "=========================="
  echo "🔧 使用方式:"
  case $PLATFORM in
    workbuddy)   echo "   对话中加载: @skill:opengod" ;;
    claude-code) echo "   项目根目录有 .claude/skills/opengod/" ;;
    cursor)      echo "   Cursor Rules 已配置" ;;
    *)           echo "   请手动加载 SKILL.md" ;;
  esac
}

install_deps
install_modules
configure
```

### Windows PowerShell 安装脚本 (setup.ps1)

```powershell
# OpenGod Windows 安装器 v8.0
$opengodDir = "$env:USERPROFILE\.workbuddy\skills\opengod"
Write-Host "⚡ OpenGod v8.0 Windows 安装器" -ForegroundColor Cyan

# 检测平台
if (Test-Path "$env:USERPROFILE\.workbuddy") {
    Write-Host "📌 平台: WorkBuddy" -ForegroundColor Green
    New-Item -ItemType Directory -Force -Path $opengodDir | Out-Null
    Copy-Item -Recurse -Force ".\modules\*" "$opengodDir\modules\"
    Write-Host "✅ 安装完成！对话中加载 @skill:opengod" -ForegroundColor Green
} else {
    Write-Host "⚠️ 未知平台，已复制到 .\opengod-modules\" -ForegroundColor Yellow
    Copy-Item -Recurse -Force ".\modules\" ".\opengod-modules\"
}
```

---

## 二、GitHub Actions CI/CD

### 自动发布工作流

```yaml
# .github/workflows/release.yml
name: Release OpenGod
on:
  push:
    tags:
      - 'v*'

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: 验证模块完整性
        run: |
          expected=31  # 模块数
          actual=$(ls modules/*.md | wc -l)
          if [ "$actual" -ne "$expected" ]; then
            echo "❌ 模块数不匹配: 期望 $expected, 实际 $actual"
            exit 1
          fi
          echo "✅ 模块完整性验证通过 ($actual 个模块)"
      
      - name: 生成发布包
        run: |
          mkdir -p dist/opengod
          cp -r SKILL.md modules/ setup.sh setup.ps1 README.md LICENSE dist/opengod/
          cd dist
          tar -czf opengod-${{ github.ref_name }}.tar.gz opengod/
          zip -r opengod-${{ github.ref_name }}.zip opengod/
      
      - name: 创建 Release
        uses: softprops/action-gh-release@v1
        with:
          files: |
            dist/opengod-*.tar.gz
            dist/opengod-*.zip
          body_path: CHANGELOG.md
          generate_release_notes: true
```

### 自动升级检测

```yaml
# .github/workflows/version-check.yml
name: Version Check
on:
  schedule:
    - cron: '0 6 * * *'  # 每天6点检查
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: 检查版本号
        run: |
          CURRENT=$(grep -oP 'OpenGod v\K[0-9.]+' SKILL.md | head -1)
          echo "当前版本: v$CURRENT"
          echo "current_version=v$CURRENT" >> $GITHUB_ENV
```

---

## 三、跨平台分发

### 支持的安装方式

| 方式 | 命令 | 适用平台 |
|------|------|---------|
| GitHub clone | `git clone ...` | 所有平台 |
| npm 发布 | `npm install -g opengod` | 所有平台 |
| Homebrew | `brew install opengod` | macOS |
| Scoop | `scoop install opengod` | Windows |
| 直接下载 | `curl -L ... \| bash` | Linux/macOS |

### GitHub Release 资产

每次发布时自动生成:
```
opengod-v8.0.tar.gz     # Linux/macOS
opengod-v8.0.zip        # Windows
opengod-v8.0-full.tar.gz # 含示例和文档
```

---

## 四、模块依赖图 (自动验证)

```yaml
# .opengod/deps.yml
dependencies:
  # 核心 — 无外部依赖
  core:
    - deep-thinking.md
    - claude-code-brain.md
    - hermes-agent.md
    - agent-loop.md
    - workflow-engine.md
    - memory-fusion.md
    - token-economy.md
    - seo-geo-optimization.md
    - ui-ux-skill.md
    - penpot.md
    - website-cloner.md
    - content-factory.md
    - voice-audio.md
    - academic-writing.md
    - prompt-reverser.md
    - subagent-dev.md
    - security-audit.md
    - game-dev.md
    - data-science.md
    - mcp-server-builder.md
  
  # 需要平台工具
  needs-platform-tools:
    - agent-reach.md        # WebSearch/WebFetch
    - intelligence.md       # WebSearch/WebFetch
    - browser-automation.md  # agent-browser skill
  
  # 需要外部技能
  needs-external-skills:
    - stock-analysis.md     # westock-data skill
    - finance.md            # westock-data skill
    - rag-knowledge.md      # MCP 连接器
    - devops-deployment.md  # Git/GitHub CLI

# 自动验证: 首次安装后检查依赖是否满足
```

---

## 五、OpenGod 自身 DevOps

### 版本号规则

```
主版本.次版本.补丁 (v7.5.0)

主版本: 重大架构变更 (新融合层/模块数变化>10%)
次版本: 新模块/新增融合项目 (v7.0→v7.5)
补丁: Bug修复/优化 (v7.0.0→v7.0.1)
```

### 发布流程

```
1. 完成开发和测试
2. 更新 SKILL.md 版本号
3. 更新 INDEX.md 版本号
4. 编辑 CHANGELOG.md
5. git tag vX.Y.Z
6. git push --tags
7. GitHub Actions 自动打包发布
8. (可选) npm/brew/scoop 更新
```

### CHANGELOG.md 模板

```markdown
# OpenGod Changelog

## v8.0 (2026-07-06) — 站长专属版

### 🆕 新增模块
- seo-geo-optimization.md — SEO/GEO 内容优化引擎
- devops-deployment.md — DevOps 工程部署
- mcp-server-builder.md — MCP 服务器构建器

### 🆙 增强模块
- content-factory.md → 接入 SEO/GEO 参数
- portability.md → GitHub 部署指南
- setup.sh → 跨平台自动检测安装

### 📦 发布
- 31 个模块
- 支持 WorkBuddy / Claude Code / Cursor / Windsurf
- GitHub Actions CI/CD 自动发布
```

---

## 六、与 OpenGod 其他模块协同

| 模块 | 协同方式 |
|------|---------|
| portability.md | 详细的分发部署指南（本模块是其技术实现） |
| subagent-dev.md | DevOps 任务（部署/升级）可走子代理流程 |
| token-economy.md | 安装脚本输出默认压缩 |
| self-improving-agent | 记录部署过程中的错误和最佳实践 |

---

_版本: v1.0 (2026-07-06) — OpenGod 自身 DevOps 体系_
