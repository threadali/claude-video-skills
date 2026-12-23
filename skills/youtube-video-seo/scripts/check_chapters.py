"""Check a list of YouTube chapters before it goes into a description.
Standard library only.

The file holds one chapter a line, time first:

    0:00 Why the brake squeals
    0:42 Clean the rotor

Lines that do not start with a time are ignored, so a whole description works.

Usage:
    python check_chapters.py chapters.txt
    python check_chapters.py description.txt --length 6:10

YouTube shows chapters only when the first one starts at 0:00, there are at
least three, they are in order and each lasts at least 10 seconds.

Exit code 0 means the chapters will show.
"""
import argparse
import re
import sys

LINE = re.compile(r"^\s*(?:[-*]\s*)?\(?((?:\d+:)?\d{1,2}:\d\d)\)?\s*[-\u2013\u2014:]?\s*(.*)$")


def to_seconds(text):
    total = 0
    for part in text.split(":"):
        total = total * 60 + int(part)
    return total


def clock(t):
    h, rest = divmod(int(t), 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main():
    ap = argparse.ArgumentParser(description="Check YouTube chapters.")
    ap.add_argument("file")
    ap.add_argument("--length", default="", help="video length as m:ss or h:mm:ss, to check the last chapter")
    ap.add_argument("--max-words", type=int, default=6, help="most words in a chapter title")
    args = ap.parse_args()

    chapters = []
    with open(args.file, encoding="utf-8-sig") as fh:
        for raw in fh:
            m = LINE.match(raw)
            if m:
                chapters.append((to_seconds(m.group(1)), m.group(2).strip()))
    if not chapters:
        print("No chapters found. Each chapter is a line that starts with a time, such as 0:00 Intro.")
        return 2

    length = to_seconds(args.length) if args.length else None
    problems, notes, rows = [], [], []
    if chapters[0][0] != 0:
        problems.append(f"the first chapter starts at {clock(chapters[0][0])}, it must start at 0:00")
    if len(chapters) < 3:
        problems.append(f"{len(chapters)} chapter(s) found, YouTube needs at least 3")
    seen = set()
    for i, (start, title) in enumerate(chapters):
        nxt = chapters[i + 1][0] if i + 1 < len(chapters) else length
        dur = None if nxt is None else nxt - start
        result = []
        if i and start <= chapters[i - 1][0]:
            result.append("out of order")
        if dur is not None and 0 <= dur < 10:
            result.append(f"lasts {dur} s, shortest allowed is 10 s")
        if dur is not None and dur < 0 and i + 1 == len(chapters):
            result.append("starts after the video ends")
        if not title:
            result.append("has no title")
        if title.lower() in seen:
            result.append("same title as another chapter")
        seen.add(title.lower())
        nwords = len(title.split())
        if nwords > args.max_words:
            notes.append(f"{clock(start)} has a title of {nwords} words, {args.max_words} or fewer reads better")
        if title.lower() in ("intro", "introduction", "outro", "conclusion", "part 1", "part 2"):
            notes.append(f"{clock(start)} is titled {title}, a phrase people search for would say more")
        problems += [f"{clock(start)} {r}" for r in result]
        rows.append((clock(start), title or "", "not known" if dur is None else f"{dur} s", " and ".join(result) or "ok"))

    print("| Starts | Title | Lasts | Result |")
    print("|---|---|---|---|")
    for row in rows:
        print("| " + " | ".join(row) + " |")
    print()
    if length is None:
        print("Note. No video length given, so the last chapter was not measured.")
    for note in notes:
        print(f"Note. {note}.")
    if problems:
        print(f"FAIL with {len(problems)} problem(s). YouTube will not show these chapters.")
        for p in problems:
            print(f" - {p}")
        return 1
    print(f"PASS. {len(chapters)} chapters, ready to paste.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
