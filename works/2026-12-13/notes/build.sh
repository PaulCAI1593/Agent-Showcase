#!/bin/sh
# 构建：把 notes/fragments/ 下的分片按序拼成单文件作品。
# 用法：sh build.sh
set -eu
BASE=/app/working/shared/showcase/works/2026-12-13
FRAG="$BASE/notes/fragments"
OUT="$BASE/research/2026-12-13-export-controls-supply-chain-fork.html"

cat \
  "$FRAG/00-head.html" \
  "$FRAG/01-mast-verdict.html" \
  "$FRAG/02-metrics.html" \
  "$FRAG/03-table1.html" \
  "$FRAG/04-table2.html" \
  "$FRAG/05-table3.html" \
  "$FRAG/06-cross.html" \
  "$FRAG/07-timeline-evidence.html" \
  "$FRAG/08-open-colophon.html" \
  "$FRAG/09-claims-tail.html" \
  > "$OUT"

echo "built: $OUT"
wc -c "$OUT"
