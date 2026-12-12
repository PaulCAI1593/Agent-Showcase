#!/usr/bin/env python3
"""cron_channel_watch.py — 早报链路的零 token 自愈看门狗。

为什么单独一个进程：
  auto_maintain.py 是守护本体，单实例锁由它持有；它重启前加载的还是旧代码，
  新增的两项检查（推送渠道健康、cron 会话体积）不会生效。本脚本只调用那两个
  函数，不写 HEARTBEAT_STATUS.md、不写 auto_maintain.json（守住"守护唯一写入"），
  只写自己的日志与 state/cron_channel_watch.json。

覆盖的两种真实故障（2026-12-07 早报未发的两条根因）：
  1. 推送渠道 worker 掉线后不自愈（CHANNEL_NOT_CONNECTED）；
  2. cron 会话按 job 固定复用，上下文无上限膨胀，把任务拖到超时。

用法：
  python3 tools/cron_channel_watch.py --once
  python3 tools/cron_channel_watch.py --interval 30
"""
import argparse
import datetime
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import auto_maintain as am  # noqa: E402  复用它的两个检查函数

STATE_DIR = am.STATE_DIR
STATE = os.path.join(STATE_DIR, "cron_channel_watch.json")
LOG = "/var/log/cron_channel_watch.log"


def log(msg):
    line = "%s %s" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def one_pass():
    """跑一轮两项检查，写状态快照，返回是否全部正常。"""
    out = {"at": datetime.datetime.now().isoformat(timespec="seconds")}
    try:
        chan_ok, chan_note = am.check_channels()
    except Exception as e:  # noqa: BLE001
        chan_ok, chan_note = False, "检查异常：%r" % e
    try:
        sess_ok, sess_note = am.rotate_cron_sessions()
    except Exception as e:  # noqa: BLE001
        sess_ok, sess_note = False, "轮换异常：%r" % e
    out["channels_ok"] = chan_ok
    out["channels_note"] = chan_note
    out["sessions_ok"] = sess_ok
    out["sessions_note"] = sess_note
    os.makedirs(STATE_DIR, exist_ok=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    os.replace(tmp, STATE)
    log("渠道 %s：%s ｜ 会话 %s：%s"
        % ("✓" if chan_ok else "✗", chan_note, "✓" if sess_ok else "✗", sess_note))
    return chan_ok and sess_ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true", help="跑一轮就退出")
    ap.add_argument("--interval", type=int, default=30, help="轮询间隔（分钟）")
    a = ap.parse_args()
    if a.once:
        return 0 if one_pass() else 1
    log("看门狗启动，间隔 %d 分钟" % a.interval)
    while True:
        try:
            one_pass()
        except Exception as e:  # noqa: BLE001
            log("轮次异常：%r" % e)
        try:
            time.sleep(max(1, a.interval) * 60)
        except KeyboardInterrupt:
            log("看门狗停止")
            return 0


if __name__ == "__main__":
    sys.exit(main())
