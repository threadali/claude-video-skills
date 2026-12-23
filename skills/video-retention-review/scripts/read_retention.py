"""Read an audience retention curve and list where viewers left.
Standard library only.

Usage:
    python read_retention.py retention.csv
    python read_retention.py retention.csv --usual 65,45,30
    python read_retention.py retention.csv --length 8:00

The file is a CSV with two columns. The first is the position in the video,
as seconds (90), as a time (1:30) or as a percent of the video (18.75, which
needs --length). The second is the share of viewers still watching, in percent.
A header row is allowed.

--usual takes the channel's own usual retention at 30 seconds, at the midpoint
and at the end, so the video is compared with the channel and nothing else.

Exit code 0 when the file was read, 2 when it could not be read.
"""
import argparse
import csv
import statistics
import sys


def to_seconds(text):
    text = text.strip().rstrip("%").strip()
    if ":" in text:
        total = 0
        for part in text.split(":"):
            total = total * 60 + float(part)
        return total
    return float(text)


def stamp(t):
    m, s = divmod(int(round(t)), 60)
    return f"{m}:{s:02d}"


def at(points, t):
    """Retention at time t, read between the two nearest points."""
    if t <= points[0][0]:
        return points[0][1]
    for (t0, r0), (t1, r1) in zip(points, points[1:]):
        if t0 <= t <= t1:
            return r0 + (r1 - r0) * (t - t0) / (t1 - t0) if t1 > t0 else r1
    return points[-1][1]


def main():
    ap = argparse.ArgumentParser(description="List where viewers left, from a retention CSV.")
    ap.add_argument("file")
    ap.add_argument("--length", help="video length as m:ss, needed when positions are percent of the video")
    ap.add_argument("--usual", help="the channel's usual retention at 30 s, midpoint and end, such as 65,45,30")
    ap.add_argument("--cliff", type=float, default=3.0, help="a step this many times the usual step is a cliff")
    args = ap.parse_args()

    points, header = [], None
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as fh:
            for row in csv.reader(fh):
                if len(row) < 2 or not row[0].strip():
                    continue
                try:
                    points.append((to_seconds(row[0]), float(row[1].strip().rstrip("%"))))
                except ValueError:
                    if header is None and not points:
                        header = row
    except OSError as exc:
        print(f"Cannot read {args.file}. {exc}")
        return 2
    if len(points) < 5:
        print("Fewer than 5 rows of numbers found. The file needs a position column and a retention column.")
        return 2

    percent = bool(header and "%" in header[0]) or (not header and args.length and points[-1][0] <= 100)
    if percent:
        if not args.length:
            print("Positions are percent of the video. Add --length m:ss so they can be turned into times.")
            return 2
        length = to_seconds(args.length)
        points = [(p * length / 100, r) for p, r in points]
    points.sort()
    length = to_seconds(args.length) if args.length else points[-1][0]
    if points[0][1] <= 1.5 and max(r for _, r in points) <= 1.5:
        points = [(t, r * 100) for t, r in points]  # shares written as 0.48 and not 48

    usual = [float(x) for x in args.usual.split(",")] if args.usual else None
    if usual and len(usual) != 3:
        print("--usual needs three numbers, for 30 seconds, the midpoint and the end.")
        return 2

    print("| Checkpoint | Time | This video | Channel usual | Gap |")
    print("|---|---|---|---|---|")
    marks = [("30 seconds", min(30, length)), ("Midpoint", length / 2), ("End", length)]
    for i, (name, t) in enumerate(marks):
        r = at(points, t)
        if usual:
            print(f"| {name} | {stamp(t)} | {r:.0f}% | {usual[i]:.0f}% | {r - usual[i]:+.0f} |")
        else:
            print(f"| {name} | {stamp(t)} | {r:.0f}% | not given | not given |")

    # Steps after the first 30 seconds. A cliff is a fall far steeper than this video's usual step.
    body = [(a, b) for a, b in zip(points, points[1:]) if a[0] >= 30]
    falls = [a[1] - b[1] for a, b in body if a[1] > b[1]]
    step = statistics.median(falls) if falls else 0
    events = []
    for a, b in body:
        change = b[1] - a[1]
        after_spike = events and events[-1][3].startswith("spike") and events[-1][1] == a[0]
        if after_spike and change < 0:
            events.append((a[0], b[0], change, "back down after the spike"))
        elif change <= -max(args.cliff * step, 2.0):
            events.append((a[0], b[0], change, "cliff"))
        elif change >= 1.0:
            events.append((a[0], b[0], change, "spike, viewers replayed or skipped to here"))
    print()
    print("| From | To | Change | What it is |")
    print("|---|---|---|---|")
    for t0, t1, change, kind in events:
        print(f"| {stamp(t0)} | {stamp(t1)} | {change:+.1f} points | {kind} |")
    if not events:
        print("| none | none | none | no cliff or spike after the first 30 seconds |")

    start, r30, end = points[0][1], at(points, min(30, length)), at(points, length)
    early = start - r30
    cliffs = -sum(c for _, _, c, k in events if k == "cliff")
    slide = max((r30 - end) - cliffs, 0)
    print()
    print(f"Lost in the first 30 seconds {early:.0f} points. Lost at cliffs {cliffs:.0f} points. Lost to the slow slide {slide:.0f} points.")
    if usual:
        gaps = [(at(points, t) - usual[i], name) for i, (name, t) in enumerate(marks)]
        worst = min(gaps)
        if worst[0] >= 0:
            print("At or above the channel's usual at every checkpoint. If views are low, look at the title, thumbnail and topic.")
        else:
            print(f"Furthest behind the channel's usual at {worst[1].lower()}, by {-worst[0]:.0f} points.")
            if gaps[0][0] < 0 and gaps[2][0] - gaps[0][0] >= 0:
                print("The gap does not grow after 30 seconds, so the loss is in the opening.")
            elif gaps[2][0] - gaps[0][0] < 0:
                print(f"The gap grows by {gaps[0][0] - gaps[2][0]:.0f} points after 30 seconds, so the body loses viewers too.")
    else:
        print("The first 30 seconds lose the most in almost every video. Add --usual to compare with the channel before calling anything a problem.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
