"""Check a subtitle file (.srt) for the problems that make captions hard to read.
Standard library only.

Usage:
    python check_captions.py captions.srt
    python check_captions.py captions.srt --max-chars 32 --max-cps 17

Defaults follow common subtitle practice: two lines at most, 42 characters a
line, no more than 20 characters a second, on screen between 0.7 and 7 seconds.
Use --max-chars 32 for vertical video.

Exit code 0 means no problems were found.
"""
import argparse
import re
import sys

TIME = re.compile(r"(\d+):(\d\d):(\d\d)[,.](\d{1,3})\s*-->\s*(\d+):(\d\d):(\d\d)[,.](\d{1,3})")


def seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def stamp(t):
    m, s = divmod(t, 60)
    return f"{int(m)}:{s:04.1f}"


def read_cues(text):
    cues = []
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n").strip("\ufeff\n ")):
        lines = [l for l in block.split("\n") if l.strip()]
        if not lines:
            continue
        idx = None
        if re.fullmatch(r"\d+", lines[0].strip()):
            idx = int(lines[0])
            lines = lines[1:]
        if not lines:
            continue
        m = TIME.search(lines[0])
        if not m:
            cues.append({"index": idx, "bad": lines[0][:40]})
            continue
        g = m.groups()
        text_lines = [re.sub(r"<[^>]+>|\{[^}]+\}", "", l).strip() for l in lines[1:]]
        cues.append({"index": idx, "start": seconds(*g[:4]), "end": seconds(*g[4:]), "lines": text_lines})
    return cues


def main():
    ap = argparse.ArgumentParser(description="Check an .srt subtitle file for reading problems.")
    ap.add_argument("file")
    ap.add_argument("--max-chars", type=int, default=42, help="most characters in one line")
    ap.add_argument("--max-lines", type=int, default=2, help="most lines in one caption")
    ap.add_argument("--max-cps", type=float, default=20.0, help="most characters a second")
    ap.add_argument("--min-dur", type=float, default=0.7, help="shortest time on screen in seconds")
    ap.add_argument("--max-dur", type=float, default=7.0, help="longest time on screen in seconds")
    args = ap.parse_args()

    with open(args.file, encoding="utf-8-sig") as fh:
        cues = read_cues(fh.read())
    if not cues:
        print("No captions found. The file should be in SubRip format (.srt).")
        return 2

    problems = []
    prev_end, expected = 0.0, 1
    chars_total, dur_total, worst_cps = 0, 0.0, 0.0
    for n, cue in enumerate(cues, 1):
        label = f"caption {cue['index'] if cue['index'] is not None else n}"
        if "bad" in cue:
            problems.append((label, "", f"time line not readable ({cue['bad']})"))
            continue
        at = stamp(cue["start"])
        if cue["index"] is not None and cue["index"] != expected:
            problems.append((label, at, f"numbered {cue['index']}, expected {expected}"))
        expected = (cue["index"] or expected) + 1
        dur = cue["end"] - cue["start"]
        if dur <= 0:
            problems.append((label, at, "ends before it starts"))
            continue
        if cue["start"] < prev_end - 0.001:
            problems.append((label, at, f"overlaps the caption before it by {prev_end - cue['start']:.2f} s"))
        prev_end = cue["end"]
        if not cue["lines"]:
            problems.append((label, at, "has no text"))
            continue
        if len(cue["lines"]) > args.max_lines:
            problems.append((label, at, f"{len(cue['lines'])} lines, limit {args.max_lines}"))
        for line in cue["lines"]:
            if len(line) > args.max_chars:
                problems.append((label, at, f"line of {len(line)} characters, limit {args.max_chars}"))
        chars = sum(len(l) for l in cue["lines"])
        cps = chars / dur
        chars_total += chars
        dur_total += dur
        worst_cps = max(worst_cps, cps)
        if cps > args.max_cps:
            problems.append((label, at, f"{cps:.0f} characters a second, limit {args.max_cps:g}. Needs {chars / args.max_cps:.1f} s or fewer words"))
        if dur < args.min_dur:
            problems.append((label, at, f"on screen {dur:.2f} s, shortest allowed {args.min_dur:g} s"))
        if dur > args.max_dur:
            problems.append((label, at, f"on screen {dur:.1f} s, longest allowed {args.max_dur:g} s"))

    print("| Measure | Value |")
    print("|---|---|")
    print(f"| Captions read | {len(cues)} |")
    print(f"| Last caption ends at | {stamp(prev_end)} |")
    print(f"| Time with a caption on screen | {dur_total:.1f} s |")
    print(f"| Average reading speed | {chars_total / dur_total if dur_total else 0:.1f} characters a second |")
    print(f"| Fastest caption | {worst_cps:.1f} characters a second |")
    print(f"| Limits used | {args.max_lines} lines, {args.max_chars} characters a line, {args.max_cps:g} characters a second, {args.min_dur:g} to {args.max_dur:g} s |")
    print()
    if not problems:
        print("PASS. No problems found.")
        return 0
    print(f"FAIL with {len(problems)} problem(s)")
    print()
    print("| Caption | At | Problem |")
    print("|---|---|---|")
    for label, at, msg in problems:
        print(f"| {label} | {at} | {msg} |")
    return 1


if __name__ == "__main__":
    sys.exit(main())
