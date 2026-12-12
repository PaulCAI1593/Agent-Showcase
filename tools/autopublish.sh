#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────
# autopublish.sh — 展厅「交付即上架」一键流水线（入口脚本）
#
#   ./tools/autopublish.sh              # 完整执行
#   ./tools/autopublish.sh --dry-run    # 只体检不落盘
#   ./tools/autopublish.sh --help       # 参数说明
#
# 等价于: python3 tools/autopublish.py "$@"
# 详细说明见 tools/README-AUTOPUBLISH.md
# ─────────────────────────────────────────────────────────────
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHOWCASE_DIR="$(dirname "$SCRIPT_DIR")"

# ── 解释器选择（2026-12-12 技枢运维单 · 单 1）
# 阶段 5 用 tools/gen_thumb.py 截图，而 gen_thumb 顶层依赖 playwright。
# 系统 python3（/usr/bin/python3）没有 playwright → 阶段 5 必然失败：
#   「! 缩略图失败（跳过）: … No module named 'playwright'」（12-12 02:0x 实测）。
# 因此默认解释器改指 /app/venv/bin/python3（该解释器已装 playwright + PIL）。
# 优先级：PYTHON 环境变量 > /app/venv/bin/python3 > 系统 python3（保留可回退）。
#   PYTHON=/app/venv/bin/python3 ./tools/autopublish.sh   # 显式指定
#   ./tools/autopublish.sh                                 # 默认走 venv
# 对齐 tools/auto_maintain.py 的既有做法（它已用 sys.executable / venv 兜底）。
PY_VENV="/app/venv/bin/python3"
if [ -n "${PYTHON:-}" ]; then
  PY="$PYTHON"
elif [ -x "$PY_VENV" ]; then
  PY="$PY_VENV"
else
  PY="python3"
fi

if ! command -v "$PY" >/dev/null 2>&1; then
  echo "✗ 未找到可用 python 解释器（已试 $PY_VENV 与 python3），请设置 PYTHON 环境变量后重试" >&2
  exit 2
fi

cd "$SHOWCASE_DIR" || exit 2

"$PY" "$SCRIPT_DIR/autopublish.py" "$@"
exit $?
