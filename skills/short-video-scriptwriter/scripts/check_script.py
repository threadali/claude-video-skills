"""Check a short video script written as timed rows. Standard library only.

The script file is markdown. Each option is one table with these columns
(extra columns are ignored, order does not matter):

    | Beat | Time | Spoken line | On-screen text | Shot keywords |

Time is "0 to 2", "0-2" or "0 to 2 s", in seconds.

Usage:
    python check_script.py script.md
    python check_script.py script.md --length 20 --max-wps 3.0

Exit code 0 means every option passed.
"""
import argparse
import re
import sys

NEEDED = ("beat", "time", "spoken", "screen")


def words(text):
    text = re.sub(r"\[needs source\]", " ", text, flags=re.I)
    return re.findall(r"[A-Za-z0-9%$']+", text)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def read_tables(text):
    """Return a list of tables. Each table is a list of dicts keyed by column."""
    tables, header, rows = [], None, []
    for line in text.splitlines() + [""]:
        if line.lstrip().startswith("|"):
            row = cells(line)
            if header is None:
                keys = []
                for c in row:
                    low = c.lower()
                    key = next((k for k in NEEDED if k in low), low)
                    keys.append(key)
                header = keys
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in row if c):
                continue
            else:
                rows.append(dict(zip(header, row)))
        else:
            if header and all(k in header for k in NEEDED) and rows:
                tables.append(rows)
            header, rows = None, []
    return tables


def parse_time(cell):
    nums = re.findall(r"\d+(?:\.\d+)?", cell)
    if len(nums) < 2:
        return None
    return float(nums[0]), float(nums[1])


def fmt(n):
    return f"{n:g}"


def check_option(rows, args):
    problems, notes, lines = [], [], []
    prev_end = 0.0
    total_words = 0
    payoff_start = None
    for i, row in enumerate(rows):
        beat = row.get("beat", "")
        span = parse_time(row.get("time", ""))
        spoken = row.get("spoken", "")
        screen = row.get("screen", "")
        if span is None:
            problems.append(f"{beat or 'row ' + str(i + 1)} has no readable time")
            continue
        start, end = span
        dur = end - start
        if dur <= 0:
            problems.append(f"{beat} ends before it starts")
            continue
        if abs(start - prev_end) > 0.01:
            problems.append(f"{beat} starts at {fmt(start)} s but the beat before ends at {fmt(prev_end)} s")
        prev_end = end
        n = len(words(spoken)) if spoken.lower() not in ("none", "") else 0
        total_words += n
        wps = n / dur
        flags = []
        if wps > args.max_wps:
            flags.append(f"too fast, {n} words need {n / args.max_wps:.1f} s")
        sw = [w for w in words(screen)] if screen.lower() not in ("none", "") else []
        if len(sw) > args.max_screen_words:
            flags.append(f"on-screen text is {len(sw)} words, limit {args.max_screen_words}")
        if sw and n and [w.lower() for w in sw] == [w.lower() for w in words(spoken)]:
            flags.append("on-screen text repeats the spoken line")
        if re.search(r"\d", screen) and "[needs source]" in (spoken + screen).lower():
            notes.append(f"{beat} shows a number that still needs a source")
        elif re.search(r"\d", screen):
            notes.append(f"{beat} shows a number, confirm it is an instruction or has a source")
        if i == 0:
            if end > args.hook_end:
                flags.append(f"ends at {fmt(end)} s, a hook must end by {fmt(args.hook_end)} s")
            if n > args.hook_words:
                flags.append(f"{n} spoken words, a hook has {args.hook_words} at most")
            if n == 0:
                flags.append("has no spoken line")
        if "payoff" in beat.lower() and payoff_start is None:
            payoff_start = start
        if i == len(rows) - 1:
            if n:
                flags.append("last beat should be an end card with no words")
            if abs(dur - 2) > 0.01:
                flags.append(f"end card is {fmt(dur)} s, it should be 2 s")
        lines.append((beat, f"{fmt(start)} to {fmt(end)}", fmt(dur), str(n), f"{wps:.1f}", " and ".join(flags) or "ok"))
        problems += [f"{beat} {f}" for f in flags]
    if args.length and abs(prev_end - args.length) > 0.01:
        problems.append(f"total is {fmt(prev_end)} s, asked for {fmt(args.length)} s")
    if payoff_start is None:
        notes.append("no beat is named payoff, so the payoff time was not checked")
    elif payoff_start > args.payoff_by:
        problems.append(f"payoff starts at {fmt(payoff_start)} s, it should start by {fmt(args.payoff_by)} s")
    return lines, problems, notes, prev_end, total_words


def main():
    ap = argparse.ArgumentParser(description="Check a short video script written as timed rows.")
    ap.add_argument("file")
    ap.add_argument("--length", type=float, default=0, help="requested length in seconds, end card included")
    ap.add_argument("--max-wps", type=float, default=3.0, help="most spoken words per second in any beat")
    ap.add_argument("--hook-end", type=float, default=2.0, help="second by which the hook beat must end")
    ap.add_argument("--hook-words", type=int, default=6, help="most spoken words in the hook")
    ap.add_argument("--payoff-by", type=float, default=15.0, help="second by which the payoff must start")
    ap.add_argument("--max-screen-words", type=int, default=7, help="most words of on-screen text in a beat")
    args = ap.parse_args()

    with open(args.file, encoding="utf-8") as fh:
        tables = read_tables(fh.read())
    if not tables:
        print("No script table found. A table needs the columns Beat, Time, Spoken line and On-screen text.")
        return 2

    failed = 0
    for n, rows in enumerate(tables, 1):
        lines, problems, notes, total, total_words = check_option(rows, args)
        print(f"## Option {n}")
        print()
        print("| Beat | Time | Seconds | Spoken words | Words per second | Result |")
        print("|---|---|---|---|---|---|")
        for line in lines:
            print("| " + " | ".join(line) + " |")
        print()
        spoken_s = sum(float(l[2]) for l in lines if l[3] != "0") or 1
        print(f"Length {fmt(total)} s. Spoken words {total_words}. Average pace {total_words / spoken_s:.1f} words per second over the spoken beats.")
        for note in notes:
            print(f"Note. {note}.")
        if problems:
            failed += 1
            print(f"FAIL with {len(problems)} problem(s)")
            for p in problems:
                print(f" - {p}")
        else:
            print("PASS")
        print()
    print(f"{len(tables)} option(s) checked, {len(tables) - failed} passed, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
