#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""技枢包十二 · 识别轮产出落盘完整性 ＋ 投递长度校验

校验「每日热点选题识别」某一日产出的四件是否齐全：
  C1 正文      archive/选题库-YYYY-MM-DD.md 存在、够大、含「选题正文」节
  C2 三题      正文内 `### #N` 恰好 3 条；索引表有当日行
  C3 派单登记  「派单登记」节 task_id >= 3，且每个 task ID 都回填进 HEARTBEAT_STATUS.md
  C4 门禁自检  「闸门自检」节存在，且含「闸门1」「闸门2」
  C5 投递长度  （可选）待发正文字符数 <= --max

退出码：
  0  全部通过
  1  有件缺失 / 不一致 / 超限（逐条打印缺哪件）
  2  参数或路径错误

用法：
  python3 check_ident_deliverable.py 2026-11-23
  python3 check_ident_deliverable.py 2026-11-23 --deliverable /tmp/ident-final.txt --max 4000
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ARCHIVE_DIR = Path("/app/working/shared/knowledge/memory/archive")
INDEX_FILE = Path("/app/working/shared/knowledge/memory/选题库.md")
HEARTBEAT_FILE = Path("/app/working/workspaces/default/HEARTBEAT_STATUS.md")

RE_TOPIC = re.compile(r"^### #\d+", re.M)
RE_TASK = re.compile(r"task_id\s*=\s*`?(task-[0-9a-f]{8,})`?", re.I)
RE_TASK_ANY = re.compile(r"\b(task-[0-9a-f]{8,})\b", re.I)


def fail(msg: str) -> None:
    print(f"  [FAIL] {msg}")


def ok(msg: str) -> None:
    print(f"  [ OK ] {msg}")


def check(date: str, deliverable: Path | None, max_len: int) -> int:
    problems = 0
    archive = ARCHIVE_DIR / f"选题库-{date}.md"

    print(f"== 识别轮产出校验 {date} ==")

    # ---- C1 正文 ----
    text = ""
    if not archive.is_file():
        fail(f"C1 正文：文件不存在 {archive}")
        problems += 1
    else:
        raw = archive.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        if len(raw) < 3000:
            fail(f"C1 正文：仅 {len(raw)} B，小于下限 3000 B")
            problems += 1
        elif "## 🎯 选题正文" not in text:
            fail("C1 正文：缺少「## 🎯 选题正文」节")
            problems += 1
        else:
            ok(f"C1 正文：{archive.name} {len(raw)} B")

    # ---- C2 三题 ----
    if text:
        topics = RE_TOPIC.findall(text)
        if len(topics) != 3:
            fail(f"C2 三题：正文命中 {len(topics)} 条 `### #N`，应为 3")
            problems += 1
        else:
            ok(f"C2 三题：正文 3 题（{'、'.join(t.replace('### ', '') for t in topics)}）")

        if INDEX_FILE.is_file():
            idx = INDEX_FILE.read_text(encoding="utf-8", errors="replace")
            if re.search(rf"^\|\s*{re.escape(date)}\s*\|", idx, re.M):
                ok("C2 索引：选题库.md 有当日索引行")
            else:
                fail(f"C2 索引：选题库.md 缺 {date} 索引行")
                problems += 1
        else:
            fail(f"C2 索引：文件不存在 {INDEX_FILE}")
            problems += 1

    # ---- C3 派单登记 ----
    task_ids: list[str] = []
    if text:
        m = re.search(r"^##\s*📋\s*派单登记\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
        if not m:
            fail("C3 派单登记：缺少「## 📋 派单登记」节")
            problems += 1
        else:
            task_ids = RE_TASK.findall(m.group(1))
            if len(task_ids) < 3:
                fail(f"C3 派单登记：task_id 只有 {len(task_ids)} 条，应 >= 3")
                problems += 1
            else:
                ok(f"C3 派单登记：{len(task_ids)} 条 task_id")

        if task_ids:
            if not HEARTBEAT_FILE.is_file():
                fail(f"C3 状态回填：文件不存在 {HEARTBEAT_FILE}")
                problems += 1
            else:
                hb = HEARTBEAT_FILE.read_text(encoding="utf-8", errors="replace")
                missing = [t for t in task_ids if t not in hb]
                if missing:
                    fail(f"C3 状态回填：HEARTBEAT_STATUS.md 缺 {', '.join(missing)}")
                    problems += 1
                else:
                    ok(f"C3 状态回填：{len(task_ids)} 个 task_id 全部在 HEARTBEAT_STATUS.md")

    # ---- C4 门禁自检 ----
    if text:
        m = re.search(r"^##\s*✅\s*闸门自检.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
        if not m:
            fail("C4 门禁自检：缺少「## ✅ 闸门自检」节")
            problems += 1
        else:
            body = m.group(1)
            miss = [g for g in ("闸门1", "闸门2") if g not in body]
            if miss:
                fail(f"C4 门禁自检：缺 {'、'.join(miss)}")
                problems += 1
            else:
                ok("C4 门禁自检：闸门1、闸门2 均在")

    # ---- C5 投递长度 ----
    if deliverable is not None:
        if not deliverable.is_file():
            fail(f"C5 投递长度：文件不存在 {deliverable}")
            problems += 1
        else:
            body = deliverable.read_text(encoding="utf-8", errors="replace")
            n = len(body)
            nbytes = len(body.encode("utf-8"))
            if n > max_len:
                fail(
                    f"C5 投递长度：{n} 字符（{nbytes} B）> 上限 {max_len} —— "
                    "按契约降级：删「摘要」段，只留「派单表」＋「门禁自检」"
                )
                problems += 1
            else:
                ok(f"C5 投递长度：{n} 字符（{nbytes} B）<= {max_len}")
            # 派单表保护：超限时不得缺 Task ID
            if task_ids and not all(t in body for t in task_ids):
                missing = [t for t in task_ids if t not in body]
                fail(f"C5 派单表：投递正文缺 task_id {', '.join(missing)} —— 选题链载荷不得丢")
                problems += 1
            elif task_ids:
                ok("C5 派单表：投递正文含全部 task_id")

    print(f"== 结果：{'通过' if problems == 0 else f'{problems} 项未通过'} ==")
    return 0 if problems == 0 else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="识别轮产出四件完整性 ＋ 投递长度校验")
    ap.add_argument("date", help="识别日 YYYY-MM-DD")
    ap.add_argument("--deliverable", type=Path, default=None,
                    help="待投递正文文件路径（提供则校验长度与 task_id）")
    ap.add_argument("--max", type=int, default=4000,
                    help="投递长度硬上限（字符），默认 4000")
    a = ap.parse_args(argv)

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date):
        print(f"日期格式错误：{a.date}（应为 YYYY-MM-DD）", file=sys.stderr)
        return 2

    for p in (ARCHIVE_DIR, INDEX_FILE, HEARTBEAT_FILE):
        if not p.exists():
            print(f"路径不存在：{p}", file=sys.stderr)
            return 2

    return check(a.date, a.deliverable, a.max)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
