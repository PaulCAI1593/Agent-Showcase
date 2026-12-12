#!/usr/bin/env bash
# 第二轮收敛：证明「回填在最后一次注入之后执行」不会在下一轮被改回去。
# 静默判定口径与 autopublish 阶段 0 一致：只看作品目录与根目录（不含 notes/）。
set -uo pipefail
cd /app/working/shared/showcase || exit 2
OUT="works/2026-12-08/notes/验收-4-第二轮收敛-autopublish.txt"
NEEDED=240
attempt=0
for i in $(seq 1 100); do
  now=$(date +%s)
  newest=$(find . -path ./works -prune -o -path './works/*/notes' -prune -o -path ./thumbs -prune \
             -o -path ./_archive -prune -o -path ./_private -prune -o -path ./tools -prune \
             -o -path ./logs -prune -o -type f -printf '%T@\n' 2>/dev/null \
           | sort -n | tail -1 | cut -d. -f1)
  [ -z "${newest:-}" ] && newest=0
  age=$((now - newest))
  if [ "$age" -ge "$NEEDED" ]; then
    attempt=$((attempt+1))
    echo "[wait2] 已静默 ${age}s（第 ${attempt} 次尝试），执行第二轮验收命令"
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
      echo "[wait2] 第二轮退出码 0，已写入 $OUT"
      exit 0
    fi
    echo "[wait2] 退出码 ${rc:-?}，继续等待"
    sleep 30
  else
    sleep 15
  fi
done
echo "[wait2] 25 分钟内未跑到静默窗口，第二轮未执行" >&2
exit 1
