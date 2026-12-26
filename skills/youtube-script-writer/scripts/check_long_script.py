"""Check a long video script written as timed rows. Standard library only.

The script file is markdown with one or more tables that have these columns
(extra columns are ignored, order does not matter):

    | Beat | Letter | Time | Spoken line | On screen |

Time is "0:08 to 0:30". Letter is B, O, R or E. Put the word payoff in the
Beat cell of every beat that gives the viewer something, such as a step done,
a result shown or a question answered.

Usage:
    python check_long_script.py script.md --length 6:00

It adds up the spoken words and the runtime at 150 words a minute, then checks
that all four letters are there, that beats join up, that no beat is too fast
to say, that no stretch between payoffs is too long and that the first 30
seconds hold no greeting and no ask. It counts and points. It cannot tell
whether a payoff is worth having.

Exit code 0 means nothing was found, 1 means something was, 2 means the file
could not be read.
"""
import argparse
import re
import sys

NEEDED = ("beat", "letter", "time", "spoken", "screen")
GREETING = re.compile(r"\b(hey guys|hi everyone|hello everyone|what'?s up|welcome (back|to)|my name is|"
                      r"before we (start|begin|get started)|in (this|today'?s) video)\b", re.I)
ASK = re.compile(r"\b(subscribe|hit the bell|like button|smash|follow (me|us)|link in the description|sponsor)", re.I)


def seconds(text):
    total = 0
    for part in text.split(":"):
        total = total * 60 + int(part)
    return total


def stamp(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def words(text):
    text = re.sub(r"\[[^\]]*\]", " ", text)
    return 0 if text.strip().lower() in ("none", "") else len(re.findall(r"[A-Za-z0-9%$'’]+", text))


def read_rows(text):
    rows, header = [], None
    for line in text.splitlines() + [""]:
        if not line.lstrip().startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = [next((k for k in NEEDED if k in c.lower()), c.lower()) for c in cells]
        elif all(k in header for k in NEEDED) and not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            rows.append(dict(zip(header, cells)))
    return rows


def main():
    ap = argparse.ArgumentParser(description="Check a long video script written as timed rows.")
    ap.add_argument("file")
    ap.add_argument("--length", help="target length as m:ss")
    ap.add_argument("--wpm", type=float, default=150, help="spoken words a minute")
    ap.add_argument("--max-wpm", type=float, default=180, help="fastest pace allowed in one beat")
    ap.add_argument("--payoff-gap", type=float, default=45, help="longest stretch without a payoff, in seconds")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8-sig") as fh:
            rows = read_rows(fh.read())
    except OSError as exc:
        print(f"Cannot read {args.file}. {exc}")
        return 2
    if not rows:
        print("No script table found. A table needs the columns Beat, Letter, Time, Spoken line and On screen.")
        return 2

    problems, marks, payoffs, letters = [], [], [], []
    total, end = 0, 0
    print("| Beat | Letter | Time | Words | Words a minute | Result |")
    print("|---|---|---|---|---|---|")
    for row in rows:
        beat, letter, line = row["beat"], row["letter"].strip().upper()[:1], row["spoken"]
        times = re.findall(r"\d+:\d{2}(?::\d{2})?", row["time"])
        if len(times) < 2:
            problems.append(f"{beat} has no readable time")
            continue
        a, b = seconds(times[0]), seconds(times[1])
        flags = []
        n = words(line)
        total += n
        letters.append(letter)
        pace = n * 60 / (b - a) if b > a else 0
        if b <= a:
            flags.append("ends before it starts")
        if a != end:
            flags.append(f"starts at {stamp(a)} but the beat before ends at {stamp(end)}")
        if pace > args.max_wpm:
            flags.append(f"too fast, {n} words need {n * 60 / args.max_wpm:.0f} s")
        if not row["screen"] or row["screen"].lower() == "none":
            flags.append("nothing on screen")
        if a < 30 and GREETING.search(line):
            flags.append("greeting or intro in the first 30 seconds")
        if not payoffs and "payoff" not in beat.lower() and ASK.search(line):
            flags.append("ask before the first payoff")
        if "payoff" in beat.lower():
            payoffs.append((a, b))
        marks += [f"{beat} {m}" for m in re.findall(r"\[(?:needs source|presenter to supply)[^\]]*\]", " ".join(row.values()))]
        end = max(end, b)
        print(f"| {beat} | {letter} | {stamp(a)} to {stamp(b)} | {n} | {pace:.0f} | {' and '.join(flags) or 'ok'} |")
        problems += [f"{beat} {f}" for f in flags]

    missing = [x for x in "BORE" if x not in letters]
    if missing:
        problems.append(f"no beat is labelled {', '.join(missing)}")
    if not payoffs:
        problems.append("no beat has the word payoff in its name, so the payoff rhythm was not checked")
    for (_, b0), (a1, _) in zip(payoffs, payoffs[1:]):
        if a1 - b0 > args.payoff_gap:
            problems.append(f"{a1 - b0:.0f} s without a payoff, from {stamp(b0)} to {stamp(a1)}")

    runtime = total * 60 / args.wpm
    print()
    print(f"Spoken words {total}. Runtime at {args.wpm:g} words a minute {stamp(runtime)}. The rows run to {stamp(end)}.")
    if args.length:
        want = seconds(args.length)
        gap = (runtime - want) * 100 / want
        print(f"Target {stamp(want)}. The words are {abs(gap):.0f} percent {'over' if gap > 0 else 'under'}.")
        if abs(gap) > 10:
            problems.append(f"runtime is {abs(gap):.0f} percent {'over' if gap > 0 else 'under'} the target, 10 is the most")
    for m in marks:
        print(f"Open mark. {m}")
    if problems:
        print(f"FOUND {len(problems)} thing(s) to fix")
        for p in problems:
            print(f" - {p}")
        return 1
    print("Nothing found. Now read it aloud.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
