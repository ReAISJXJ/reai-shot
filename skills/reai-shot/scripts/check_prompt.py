#!/usr/bin/env python3
# ReAI Shot by Reai_qj (https://github.com/ReAISJXJ)
# SPDX-FileCopyrightText: 2026 ReAISJXJ (Reai_qj)
# SPDX-License-Identifier: MIT
"""Check one timed prompt offline. Does not generate a video or call an API."""
import argparse
import re
import sys
from decimal import Decimal
from pathlib import Path

# Manual output length for a single generation, checked 2026-12-20.
DURATIONS = {"seedance": (4, 30), "kling": (3, 45), "pixverse": (3, 60),
             "happywan": (2, 45)}
WAN_MEDIA = re.compile(r"@(图|图片|视频|音频|Image|Video|Audio)(\d+)", re.I)
WAN_LIMITS = {"图": 50, "图片": 50, "image": 50, "视频": 10, "video": 10,
              "音频": 10, "audio": 10}
STAMP = r"(?:\d+:)?\d+(?:\.\d+)?"
SPAN = re.compile(
    rf"^\s*(?:[-*]\s+)?(?:\*{{2}})?(?:"
    rf"(?P<kind>SHOT|镜头|阶段|PHASE)\s*(?P<num>\d+)\s*[:：|｜—–-]?\s*|"
    rf"(?P<index>\d+)\s*[|｜]\s*)?"
    rf"[\[【(（]?\s*(?P<start>{STAMP})\s*(?:s|秒)?\s*[-–—~～至]\s*"
    rf"(?P<end>{STAMP})\s*(?:s|秒)?(?=$|[\s\]】)）|｜:：,，。*])", re.I
)
TIMED_PREFIX = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*{2})?(?:(?:SHOT|镜头|PHASE|阶段)\s*\d+\b|"
    r"\d+\s*[|｜]\s*\d|[\[【(（]?\s*\d[\d.:]*\s*(?:s|秒)?\s*[-–—~～至])", re.I
)
QUOTED = re.compile(r'“([^”\n]*)”|「([^」\n]*)」|‘([^’\n]*)’|"([^"\n]*)"')
TAG = re.compile(r"@(?:(?:图片|视频|音频|图|声音)\d+|[a-zA-Z0-9_][a-zA-Z0-9_-]*)")
POINT_CUE = re.compile(r"@\d+(?:[.]\d+)?s(?![a-z0-9_-])", re.I)
CUT = re.compile(
    r"(?:^|[｜|，,。.!?！？：:\s])(?:切至|切到|硬切至|转切至|切入特写|切回|"
    r"(?:hard\s+|match\s+)?cut\s+to\b)", re.I
)


def as_seconds(s):
    if ":" not in s:
        return Decimal(s)
    minutes, seconds = s.split(":")
    if len(seconds.split(".")[0]) != 2 or Decimal(seconds) >= 60:
        raise ValueError("时间码用 分:秒，秒为 00–59，可带小数")
    return Decimal(minutes) * 60 + Decimal(seconds)


def timeline(text, total, one_take):
    """Read only primary ranges at the start of a line, never inline cues."""
    errors, count, shots = [], 0, 0
    tail = Decimal(0)
    shot_start = None
    rows = text.splitlines()
    for row, line in enumerate(rows, 1):
        m = SPAN.match(line)
        direction = re.sub(r"\b(?:no|never|do not|don't)\s+(?:hard\s+)?cut\s+to\b",
                           "", QUOTED.sub("", line), flags=re.I)
        if one_take and CUT.search(direction):
            errors.append(f"第 {row} 行出现切镜指令，请核对一镜到底")
        if not m:
            if TIMED_PREFIX.match(line):
                errors.append(f"第 {row} 行时间格式无法识别")
            continue
        try:
            start, end = as_seconds(m["start"]), as_seconds(m["end"])
        except ValueError as exc:
            errors.append(f"第 {row} 行{exc}")
            continue
        # A prose cue inside a numbered shot can itself start with a time
        # range. It must fit that shot and must not advance the main clock.
        numbered = bool(m["kind"] or m["index"])
        if (not numbered and shot_start is not None and start < tail
                and line[m.end():].lstrip().startswith(("，", ","))):
            if not shot_start <= start < end <= tail:
                errors.append(f"第 {row} 行动作区间超出当前镜头或时间倒序")
            continue
        if m["index"] or (m["kind"] or "").lower() in ("shot", "镜头"):
            shots += 1
        shot_start = start if numbered else None
        count += 1
        body = line[m.end():].strip(" \t:：|｜,，。()（）[]【】*-—")
        following = rows[row].strip() if row < len(rows) else ""
        if not body and (not following or TIMED_PREFIX.match(following)):
            errors.append(f"第 {row} 行时间范围后缺少内容")
        if start != tail:
            why = "空档" if start > tail else "重叠或倒序"
            errors.append(f"第 {row} 行{why}，应从 {tail}s 开始，实际为 {start}s")
        if end <= start:
            errors.append(f"第 {row} 行结束时间必须晚于开始时间")
        tail = end
    if not count:
        errors.append("未找到分行的主时间范围")
    elif tail != total:
        errors.append(f"时间轴结束于 {tail}s，预期为 {total}s")
    if one_take and shots > 1:
        errors.append(f"一镜到底出现 {shots} 个编号镜头，连续动作请标为阶段")
    return count, errors


def check(text, model, seconds, *, one_take=False, lines=None, refs=None, fusion=False):
    """Return (number of recognized ranges, list of problems)."""
    count, errors = timeline(text, seconds, one_take)
    low, high = DURATIONS[model]
    if not low <= seconds <= high:
        errors.append(f"{model} 常规单条需 {low}–{high} 整秒")
    if lines is not None:
        actual = [next(s for s in m.groups() if s is not None) for m in QUOTED.finditer(text)]
        if actual != list(lines):
            first = next((i for i, pair in enumerate(zip(actual, lines), 1)
                          if pair[0] != pair[1]), min(len(actual), len(lines)) + 1)
            errors.append(f"引文顺序或原文不符，从第 {first} 句核对，"
                          f"期望 {len(lines)} 句，读到 {len(actual)} 句")
    # Literal handles in spoken lines or quoted screen text do not bind media.
    tag_text = QUOTED.sub("", text) if model == "happywan" else text
    tags = [m for m in TAG.finditer(tag_text) if not POINT_CUE.match(tag_text, m.start())]
    used = {m[0] for m in tags}
    if model == "happywan":
        if len(text) > 25_000:
            errors.append("HappyWan 百炼提示词超过 25,000 字符，可能被截断")
        for tag in sorted(used):
            media = WAN_MEDIA.fullmatch(tag)
            if media:
                limit = WAN_LIMITS[media[1].lower()]
                if not 1 <= Decimal(media[2]) <= limit:
                    errors.append(f"{tag} 超出 HappyWan 参考编号范围 1–{limit}")
    if model == "kling" and used:
        errors.append("可灵 4.5 Preview 网页只用文字或首尾槽，请检查正文里的 @ 绑定")
    if refs is not None:
        expected = set(refs)
        for name in sorted(expected - used):
            errors.append(f"未引用 {name}")
        for name in sorted(used - expected):
            errors.append(f"未声明的标签 {name}")
    if fusion:
        if model != "pixverse":
            errors.append("--fusion 只适用于 PixVerse")
        for tag in tags:
            if text[tag.end():tag.end() + 1] != " ":
                errors.append(f"{tag[0]} 后缺少半角空格")
    return count, errors


def main(argv=None):
    p = argparse.ArgumentParser(description="离线核对单条视频提示词的完整主时间轴")
    p.add_argument("file", help="UTF-8 纯正文文件，- 表示从标准输入读取")
    p.add_argument("--model", choices=DURATIONS, required=True)
    p.add_argument("--seconds", type=int, required=True, help="整条目标秒数")
    p.add_argument("--one-take", action="store_true", help="查找显式切镜和多个编号镜头")
    p.add_argument("--line", action="append", help="按顺序传入每句引文，不含外层引号，可重复")
    tags = p.add_mutually_exclusive_group()
    tags.add_argument("--ref", action="append", help="预期的 @标签，可重复")
    tags.add_argument("--no-refs", action="store_true", help="不应出现任何 @标签")
    p.add_argument("--fusion", action="store_true", help="PixVerse API 的标签后需留半角空格")
    a = p.parse_args(argv)
    if a.ref and any(not TAG.fullmatch(name) for name in a.ref):
        p.error("--ref 需含 @，仅识别编号素材或英文、数字、下划线和连字符组成的名称")
    try:
        raw = sys.stdin.buffer.read() if a.file == "-" else Path(a.file).read_bytes()
        text = raw.decode("utf-8-sig")
    except (OSError, UnicodeError) as exc:
        p.error(str(exc))
    count, errors = check(text, a.model, a.seconds, one_take=a.one_take,
                          lines=a.line, refs=[] if a.no_refs else a.ref, fusion=a.fusion)
    for error in errors:
        print(f"• {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"通过 | {a.model} | {a.seconds}s | {count} 个时间范围 | 仅检查文本")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
