#!/bin/sh
# 看门狗的**独立看护进程**（2026-12-24 第 23 期例会裁定 · 技枢运维单）
#
# 为什么必须有「另一个进程」（背景见总指挥 12-24 02:0x 实测）：
#   看门狗进程**自己**死了 → 没人拉守护 → 守护读数停在 2026-12-22T19:03:42
#   （距今 31 小时，期间守护未写任何巡检结果）。
#   前四次的教训是「改了 tools/ 守护脚本后没重启」，这次是**看门狗本身死亡**。
#   保活脚本只被 cron/人工触发，没有自监控 —— 于是拉起链整条断掉。
#
# 本脚本与看门狗**互不依赖**：它只看两样判据，任一超阈值就把看门狗拉回来。
#   ① 心跳文件 logs/auto_maintain_watchdog.heartbeat 的 mtime
#      （看门狗每轮刷新一次；超时 → 看门狗没在跑或卡住）
#   ② 看门狗日志 logs/auto_maintain_watchdog.log **最后一行**的时间戳
#      （看门狗每轮写一条含自身 pid 的心跳行）
#
# 用法：
#   sh tools/watchdog_guard.sh                     → 常驻运行（看护）
#   sh tools/watchdog_guard.sh --restart-watchdog  → 只重启看门狗，然后退出
#   sh tools/watchdog_guard.sh --restart-guard     → 把看护进程换成跑新脚本的实例，然后退出
#   sh tools/watchdog_guard.sh --check             → 打印当前判据读数，不动作
#   sh tools/watchdog_guard.sh --selftest          → 回归①：停掉看门狗，验证能被拉起
#
# ⚠ 两条踩过的坑（12-24 实测），改这个脚本时别改回去：
#   1) flock 描述符（fd 9）必须在起子进程时用 `9>&-` 关掉：锁挂在「打开文件描述」上，
#      子进程会继承 fd 9 —— 不关的话看门狗/守护会一直替本脚本握着锁，
#      本脚本一被换掉，新实例拿不到锁直接退出（03:10 / 03:22 两次实测）。
#   2) 进程匹配必须按「命令行以 `sh ` 开头」过滤：裸 grep 会把执行
#      `ps | grep | awk` 的**管线自身**算进来（03:29 实测 guard_pids 多出 3 个假 pid），
#      既会误判存活，也会让 --restart-guard 误杀调用方 shell。
#
LOG=/app/working/shared/showcase/logs/auto_maintain_watchdog.log
HBFILE=/app/working/shared/showcase/logs/auto_maintain_watchdog.heartbeat
WD_PIDFILE=/app/working/shared/showcase/logs/auto_maintain_watchdog.pid
GUARD_PIDFILE=/app/working/shared/showcase/logs/auto_maintain_watchdog_guard.pid
GUARD_LOCK=/app/working/shared/showcase/logs/auto_maintain_watchdog_guard.lock
SCRIPTS=/app/working/workspaces/default/scripts
OUT=/app/working/shared/showcase/logs/auto_maintain_watchdog.out
STALE_MIN=30

mkdir -p /app/working/shared/showcase/logs

now() { TZ=Asia/Shanghai date '+%F %T'; }
logg() { echo "$(now) $*" >> "$LOG"; }

# ── 进程匹配（按命令行前缀过滤，排除管线自身与调用方 shell）────
# 看门狗由 `sh ./auto_maintain_watchdog.sh` 起，看护由 `sh <path>/watchdog_guard.sh` 起，
# 两者命令行都以 `sh ` 开头且**不含 ` -c `**；
# ps/grep/awk 不以 `sh ` 开头，`sh -c '<整条命令>'` 的调用方包装壳含 ` -c `
# （12-24 实测：--check 自己报出 3 个假 pid，其中 2 个是调用方的 sh -c 壳）→ 一并排除。
# ⚠ awk 的 pattern 必须写成**一行**：换行会直接 syntax error（12-24 03:36 实测：
#   多行写法让 watchdog_pids 全程返回空 → 看护每 60 秒误判「看门狗未运行」）。
watchdog_pids() {
    ps -eo pid,args | awk -v me="$$" -v ppid="$PPID" '($1 != me) && ($1 != ppid) && ($0 ~ /^ *[0-9]+ sh /) && ($0 !~ / -c /) && ($0 ~ /auto_maintain_watchdog\.sh/) {print $1}'
}

guard_pids() {
    ps -eo pid,args | awk -v me="$$" -v ppid="$PPID" '($1 != me) && ($1 != ppid) && ($0 ~ /^ *[0-9]+ sh /) && ($0 !~ / -c /) && ($0 ~ /watchdog_guard\.sh/) {print $1}'
}

watchdog_alive() {
    wp=$(watchdog_pids | head -n 1)
    [ -n "$wp" ] || return 1
    kill -0 "$wp" 2>/dev/null || return 1
    ps -p "$wp" -o args= 2>/dev/null | grep -q 'auto_maint''ain_watchdog.sh'
}

kill_watchdog() {
    for p in $(watchdog_pids); do
        kill -9 "$p" 2>/dev/null
    done
    rm -f "$WD_PIDFILE"
    sleep 1
}

start_watchdog() {
    cd "$SCRIPTS" || return 1
    # 9>&- 关掉本进程持有的 flock 描述符（理由见文件头）
    setsid nohup sh ./auto_maintain_watchdog.sh 9>&- >> "$OUT" 2>&1 < /dev/null &
    sleep 2
    logg "看护：看门狗已拉起（pid=$(watchdog_pids | head -n 1)）"
}

# 看门狗日志最后一行的 epoch 秒（解析不出来返回 0）
last_log_epoch() {
    line=$(tail -n 1 "$LOG" 2>/dev/null)
    [ -n "$line" ] || { echo 0; return; }
    ts=$(printf '%s' "$line" | cut -c1-19)
    # 容器本地时区是 UTC，日志里的时间戳是北京时间 → 必须带 TZ 换算，
    # 否则会算出「未来 8 小时」→ 年龄为负（12-24 实测：-480 分钟）。
    TZ=Asia/Shanghai date -d "$ts" +%s 2>/dev/null || echo 0
}

# 当前判据读数（--check 用）
report() {
    now_e=$(date +%s)
    hb=$(stat -c %Y "$HBFILE" 2>/dev/null || echo 0)
    if [ "$hb" -gt 0 ]; then hb_age=$((now_e - hb)); else hb_age=-1; fi
    lg=$(last_log_epoch)
    if [ "$lg" -gt 0 ]; then lg_age=$((now_e - lg)); else lg_age=-1; fi
    echo "guard_pids=$(guard_pids | tr '\n' ' ')"
    echo "watchdog_alive=$(watchdog_alive && echo yes || echo no)"
    echo "watchdog_pids=$(watchdog_pids | tr '\n' ' ')"
    echo "heartbeat_mtime=$(TZ=Asia/Shanghai date -d @$hb '+%F %T' 2>/dev/null)"
    echo "heartbeat_age_min=$([ "$hb_age" -ge 0 ] && echo $((hb_age / 60)) || echo n/a)"
    echo "log_last_line_age_min=$([ "$lg_age" -ge 0 ] && echo $((lg_age / 60)) || echo n/a)"
    echo "threshold_min=$STALE_MIN"
}

# ── 一次性模式：把看护进程换成跑新脚本的实例 ──────────────
# 用途：本脚本被改过之后，把跑着旧逻辑的看护实例换掉
#   （POSIX sh 按字节偏移逐段读脚本，改写会让旧进程读取位置错位 —— 同 11-16 教训）。
if [ "$1" = "--restart-guard" ]; then
    me=$$
    for p in $(guard_pids); do
        [ "$p" = "$me" ] && continue
        kill -9 "$p" 2>/dev/null
    done
    sleep 1
    # 9>&- 同上：别让新看护继承本进程可能持有的锁描述符
    setsid nohup sh "$0" 9>&- >> "$OUT" 2>&1 < /dev/null &
    sleep 2
    logg "看护：已按新脚本重启（新 pid=$(cat "$GUARD_PIDFILE" 2>/dev/null)）"
    exit 0
fi

# ── 一次性模式：只重启看门狗 ─────────────────────────────
if [ "$1" = "--restart-watchdog" ]; then
    logg "看护：收到重启看门狗指令 → 换一个新看门狗实例"
    kill_watchdog
    start_watchdog
    exit 0
fi

# ── 只读模式：打印判据读数，不动作 ───────────────────────
if [ "$1" = "--check" ]; then
    report
    exit 0
fi

# ── 回归自检：看门狗被杀后能否被拉起 ─────────────────────
# （2026-12-24 第 23 期例会裁定 · 技枢运维单 · 回归第 ① 例）
# 动作全在本脚本内完成，外部只跑 `sh tools/watchdog_guard.sh --selftest`：
#   ① 记下当前看门狗 pid → 停掉它
#   ② 每 15 秒看一次，等**独立看护进程**把它拉回来（换一个新 pid）
#   ③ 90 秒内换新 pid = PASS；否则 FAIL，并贴出日志尾部
if [ "$1" = "--selftest" ]; then
    before=$(watchdog_pids | head -n 1)
    echo "selftest $(now): 停掉看门狗 pid=$before"
    kill_watchdog
    echo "selftest $(now): 已停。ps 视角看门狗=[$(watchdog_pids | tr '\n' ' ')]"
    i=0
    after=""
    while [ "$i" -lt 6 ]; do
        sleep 15
        i=$((i + 1))
        after=$(watchdog_pids | head -n 1)
        [ -n "$after" ] && [ "$after" != "$before" ] && break
    done
    if [ -n "$after" ] && [ "$after" != "$before" ]; then
        echo "selftest: PASS — 看门狗被独立看护进程拉起，新 pid=$after（用时 $((i * 15)) 秒）"
        echo "--- 日志尾部 ---"
        tail -n 4 "$LOG"
        exit 0
    fi
    echo "selftest: FAIL — 90 秒内看门狗未被拉起"
    echo "--- 日志尾部 ---"
    tail -n 6 "$LOG"
    exit 1
fi

# ── 常驻模式：单实例（flock）─────────────────────────────
exec 9>"$GUARD_LOCK" || exit 1
if ! flock -n 9; then
    logg "看护：已有看护实例在跑（锁 $GUARD_LOCK），本次退出"
    exit 0
fi
echo $$ > "$GUARD_PIDFILE"
guard_started=$(date +%s)
guard_script=$0
logg "看护：独立看护进程启动 pid=$$（阈值 ${STALE_MIN} 分钟）"

while true; do
    # 自监控：本脚本被改过 → 重新 exec 自己，别一直跑旧逻辑（改了没重启的同类教训）
    sm=$(stat -c %Y "$guard_script" 2>/dev/null || echo 0)
    if [ "$sm" -gt "$guard_started" ]; then
        logg "看护：本脚本已修改（mtime 晚于自身启动）→ 重新载入"
        exec sh "$guard_script"
    fi

    if ! watchdog_alive; then
        logg "看护：看门狗未运行 → 拉起"
        start_watchdog
    else
        now_e=$(date +%s)
        hb=$(stat -c %Y "$HBFILE" 2>/dev/null || echo 0)
        if [ "$hb" -gt 0 ]; then
            hb_age=$((now_e - hb))
        else
            # 心跳文件还不存在 → 看门狗刚起、还没写第一轮 → 本轮不判死
            hb_age=0
        fi
        lg=$(last_log_epoch)
        if [ "$lg" -gt 0 ]; then
            lg_age=$((now_e - lg))
        else
            lg_age=999999
        fi
        [ "$hb_age" -lt 0 ] && hb_age=0
        [ "$lg_age" -lt 0 ] && lg_age=0
        if [ "$hb_age" -gt $((STALE_MIN * 60)) ] || [ "$lg_age" -gt $((STALE_MIN * 60)) ]; then
            logg "看护：看门狗心跳已停 $((hb_age / 60)) 分钟（日志最后一行距今 $((lg_age / 60)) 分钟）→ 重启看门狗"
            kill_watchdog
            start_watchdog
        fi
    fi
    sleep 60
done
