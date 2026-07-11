#!/bin/bash
# OpenGod v10.3 依赖安装器（诚实版）
# 尝试安装可选真依赖；最终按"实际状态"生成 deps.yaml，绝不虚标 🟢
# 用法: bash setup.sh

set -e
OPENGOD_DIR="${OPENGOD_DIR:-$HOME/.workbuddy/skills/opengod}"
DEPS_YAML="$OPENGOD_DIR/deps.yaml"

echo "╔══════════════════════════════════════╗"
echo "║  OpenGod v10.3 依赖安装器（诚实版）   ║"
echo "║  尝试安装真依赖 → 按实际状态写 deps   ║"
echo "╚══════════════════════════════════════╝"
echo ""

# 检测环境
PIP_CMD=""
for c in pip3 pip; do command -v $c &>/dev/null && PIP_CMD=$c && break; done
NPM_CMD=""
for c in npm; do command -v $c &>/dev/null && NPM_CMD=$c && break; done
GIT_CMD=""
command -v git &>/dev/null && GIT_CMD="git"
NPX_CMD=""
command -v npx &>/dev/null && NPX_CMD="npx"

echo "检测到: pip=$( [ -n "$PIP_CMD" ] && echo '✅' || echo '❌' ) npm=$( [ -n "$NPM_CMD" ] && echo '✅' || echo '❌' ) git=$( [ -n "$GIT_CMD" ] && echo '✅' || echo '❌' ) npx=$( [ -n "$NPX_CMD" ] && echo '✅' || echo '❌' )"
echo ""

SUCCESS=0
FAIL=0
SKIP=0

try_install() {
  local name="$1" desc="$2" verifier="$3"
  shift 3
  echo -n "  ⏳ $name ($desc)... "
  if eval "$verifier" &>/dev/null; then
    echo "✅ 已安装"
    SUCCESS=$((SUCCESS+1))
    return 0
  fi
  echo ""
  "$@" 2>&1 | tail -3
  if eval "$verifier" &>/dev/null; then
    echo "  ✅ $name 安装成功"
    SUCCESS=$((SUCCESS+1))
  else
    echo "  ⚠️  $name 安装失败（可手动安装，不影响 🟡 方法论路径）"
    FAIL=$((FAIL+1))
  fi
}

echo "======== 1/3: pip 包 ========"

if [ -n "$PIP_CMD" ]; then
  try_install "scrapling[ai]" "自适应爬虫 → agent-reach 升级为🟢" "pip show scrapling &>/dev/null" \
    $PIP_CMD install -q scrapling[ai]

  try_install "skillopt" "技能自训练 → hermes-agent 升级为🟢" "pip show skillopt &>/dev/null" \
    $PIP_CMD install -q skillopt

  try_install "pydantic-ai" "结构化Agent → agent-loop 升级为🟢" "pip show pydantic-ai &>/dev/null" \
    $PIP_CMD install -q pydantic-ai

  try_install "knowledge-storm" "知识整理(STORM) → content-factory 升级为🟢" "pip show knowledge-storm &>/dev/null" \
    $PIP_CMD install -q knowledge-storm
else
  echo "  ⏭️  跳过pip包（未检测到pip）"
  SKIP=$((SKIP+4))
fi

echo ""
echo "======== 2/3: git clone（仅作架构参考，不自动接管模块） ========"

SKILLS_DIR="$HOME/.workbuddy/skills"
mkdir -p "$SKILLS_DIR"

clone_if_needed() {
  local name="$1" url="$2"
  if [ ! -d "$SKILLS_DIR/$name" ]; then
    echo -n "  ⏳ $name (架构参考)... "
    git clone --depth 1 "$url" "$SKILLS_DIR/$name" 2>/dev/null && echo "✅" && SUCCESS=$((SUCCESS+1)) || echo "⚠️ 失败" && FAIL=$((FAIL+1))
  else
    echo "  ✅ $name 已存在"
    SUCCESS=$((SUCCESS+1))
  fi
}

if [ -n "$GIT_CMD" ]; then
  clone_if_needed "superpowers"   "https://github.com/obra/superpowers.git"
  clone_if_needed "kali-pentest"  "https://github.com/x-glacier/kali-pentest.git"
  clone_if_needed "TrendRadar"    "https://github.com/sansan0/TrendRadar.git"
  clone_if_needed "BettaFish"     "https://github.com/666ghj/BettaFish.git"
  clone_if_needed "dexter"        "https://github.com/virattt/dexter.git"
  clone_if_needed "last30days-skill" "https://github.com/mvanhorn/last30days-skill.git"
  clone_if_needed "caveman"       "https://github.com/JuliusBrussee/caveman.git"
else
  echo "  ⏭️  跳过git clone（未检测到git）"
  SKIP=$((SKIP+7))
fi

echo ""
echo "======== 3/3: npm/npx 包（按需下载，非预装） ========"

if [ -n "$NPX_CMD" ]; then
  echo "  🔧 chrome-devtools-mcp / playwright-mcp → npx 按需调用（非持久安装）"
  SUCCESS=$((SUCCESS+2))
else
  echo "  ⏭️  跳过npx包（未检测到npx）"
  SKIP=$((SKIP+2))
fi

echo ""
echo "======== 更新 deps.yaml（按实际状态，不虚标） ========"

cat > "$DEPS_YAML" << EOF
# OpenGod v10.3 依赖清单 — 由 setup.sh 自动生成（实际状态）
# 🟢 已装(可调用) | 🟡 未装(走方法论) | 按需 = npx 可下载但非预装

dependencies:
  scrapling: $(pip show scrapling &>/dev/null && echo true || echo false)
  skillopt: $(pip show skillopt &>/dev/null && echo true || echo false)
  pydantic-ai: $(pip show pydantic-ai &>/dev/null && echo true || echo false)
  knowledge-storm: $(pip show knowledge-storm &>/dev/null && echo true || echo false)
  superpowers: $( [ -d "$SKILLS_DIR/superpowers" ] && echo true || echo false)
  kali-pentest: $( [ -d "$SKILLS_DIR/kali-pentest" ] && echo true || echo false)
  TrendRadar: $( [ -d "$SKILLS_DIR/TrendRadar" ] && echo true || echo false)
  BettaFish: $( [ -d "$SKILLS_DIR/BettaFish" ] && echo true || echo false)
  dexter: $( [ -d "$SKILLS_DIR/dexter" ] && echo true || echo false)
  last30days: $( [ -d "$SKILLS_DIR/last30days-skill" ] && echo true || echo false)
  caveman: $( [ -d "$SKILLS_DIR/caveman" ] && echo true || echo false)
  chrome-devtools-mcp: $( [ -n "$NPX_CMD" ] && echo "on-demand" || echo false)
  playwright-mcp: $( [ -n "$NPX_CMD" ] && echo "on-demand" || echo false)
EOF

echo "  ✅ deps.yaml 已更新（反映真实安装状态）"
echo ""
echo "╔══════════════════════════════════════╗"
echo "║  安装完成                            ║"
echo "║  成功: $SUCCESS  失败: $FAIL  跳过: $SKIP  ║"
echo "║  已装项 → 🟢 宿主已装(需宿主提供)        ║"
echo "║  未装项 → 🟡 方法论(宿主能力复刻)     ║"
echo "╚══════════════════════════════════════╝"
echo ""
echo "说明: 未成功安装的项不会变成🟢；它们仍按 🟡 方法论运行（用宿主原生能力复刻思路）。"
