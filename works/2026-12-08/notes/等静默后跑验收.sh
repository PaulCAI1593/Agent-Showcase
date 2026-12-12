#!/usr/bin/env bash
# 等作品树静默后跑验收命令 ./tools/autopublish.sh，失败则继续等再试。
# 静默判定：works/ 下最新文件 mtime 距今 ≥ 200s（静默门禁要求 180s）。
# 上限 25 分钟；退出码 0 = 流水线真正跑通并写入验收输出。
set -uo pipefail
cd /app/working/shared/showcase || exit 2
OUT="works/2026-12-08/notes/验收-2-autopublish.txt"
NEEDED=200
attempt=0
for i in $(seq 1 100); do          # 100 × 15s = 25 分钟
  now=$(date +%s)
  newest=$(find works -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1 | cut -d. -f1)
  [ -z "${newest:-}" ] && newest=0
  age=$((now - newest))
  if [ "$age" -ge "$NEEDED" ]; then
    attempt=$((attempt+1))
    echo "[wait] 作品树已静默 ${age}s（第 ${attempt} 次尝试），执行验收命令"
    {
      echo "\$ cd /app/working/shared/showcase"
      echo "\$ ./tools/autopublish.sh"
      echo "# 执行时点(container-local): $(date '+%Y-%m-%d %H:%M:%S %Z')  | Asia/Shanghai: $(TZ=Asia/Shanghai date '+%Y-%m-%d %H:%M:%S %Z')"
      echo
      ./tools/autopublish.sh
      rc=$?
      echo
      echo "# 退出码: $rc"
    } > "$OUT" 2>&1
    rc=$(tail -1 "$OUT" | grep -o '[0-9]\+')
    if [ "${rc:-1}" = "0" ]; then
      echo "[wait] 验收命令退出码 0，已写入 $OUT"
      exit 0
    fi
    echo "[wait] 退出码 ${rc:-?}（多半又被静默门禁拦下），继续等待"
    sleep 30
  else
    sleep 15
  fi
done
echo "[wait] 25 分钟内未跑到静默窗口，验收命令未真正执行" >&2
exit 1
