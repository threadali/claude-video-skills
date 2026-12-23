"""Work out a channel's own usual numbers from a list of its videos.
Standard library only.

Usage:
    python channel_numbers.py videos.csv
    python channel_numbers.py videos.csv --format long

The CSV needs a header row. Columns are found by name, in any order:
    title                       the video title
    date or published           the publish date as YYYY-MM-DD
    views                       views
    impressions                 impressions                        (optional)
    ctr or click rate           impressions click through rate, %  (optional)
    watched or percentage       average share of the video watched, % (optional)
    format                      long or short                      (optional)

It prints the median of each number, every video against the median, the
winners (twice the median views or more), the misses (half or less) and the
gaps between uploads. Exit code 0 when the file was read, 2 when it could not
be read.
"""
import argparse
import csv
import statistics
import sys
from datetime import date

WANTED = {
    "title": ("title",),
    "date": ("date", "publish"),
    "views": ("views",),
    "impressions": ("impressions",),
    "ctr": ("ctr", "click"),
    "watched": ("watched", "percentage", "retention"),
    "format": ("format", "type"),
}


def number(text):
    text = (text or "").replace(",", "").replace("%", "").strip()
    try:
        return float(text)
    except ValueError:
        return None


def find_columns(header):
    cols = {}
    for i, name in enumerate(header):
        low = name.strip().lower()
        for key, words in WANTED.items():
            if key in cols:
                continue
            if key == "impressions" and ("ctr" in low or "click" in low or "rate" in low):
                continue
            if any(w in low for w in words):
                cols[key] = i
                break
    return cols


def ratio(value, median):
    if value is None or not median:
        return "not given"
    return f"{value / median:.1f}x"


def main():
    ap = argparse.ArgumentParser(description="Median, winners, misses and upload gaps for a channel's videos.")
    ap.add_argument("file")
    ap.add_argument("--format", help="read only rows whose format column holds this word, such as long or short")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8-sig", newline="") as fh:
            rows = [r for r in csv.reader(fh) if any(c.strip() for c in r)]
    except OSError as exc:
        print(f"Cannot read {args.file}. {exc}")
        return 2
    if len(rows) < 2:
        print("The file needs a header row and at least one video.")
        return 2
    cols = find_columns(rows[0])
    for need in ("title", "views"):
        if need not in cols:
            print(f"No {need} column found in the header. Found {', '.join(rows[0])}")
            return 2

    def cell(row, key):
        i = cols.get(key)
        return row[i].strip() if i is not None and i < len(row) else ""

    videos = []
    for row in rows[1:]:
        if args.format and args.format.lower() not in cell(row, "format").lower():
            continue
        views = number(cell(row, "views"))
        if views is None:
            continue
        day = None
        try:
            day = date.fromisoformat(cell(row, "date")[:10])
        except ValueError:
            pass
        videos.append({"title": cell(row, "title"), "date": day, "views": views,
                       "impressions": number(cell(row, "impressions")), "ctr": number(cell(row, "ctr")),
                       "watched": number(cell(row, "watched"))})
    if not videos:
        print("No videos with a views number were read.")
        return 2

    def median(key):
        vals = [v[key] for v in videos if v[key] is not None]
        return statistics.median(vals) if vals else None

    med = {k: median(k) for k in ("views", "impressions", "ctr", "watched")}
    print(f"Videos read {len(videos)}." + (" Fewer than 8, so treat every median as rough." if len(videos) < 8 else ""))
    print("Median views {}. Median impressions {}. Median click rate {}. Median share watched {}.".format(
        f"{med['views']:,.0f}",
        f"{med['impressions']:,.0f}" if med["impressions"] is not None else "not given",
        f"{med['ctr']:.1f}%" if med["ctr"] is not None else "not given",
        f"{med['watched']:.0f}%" if med["watched"] is not None else "not given"))
    print()
    print("| Video | Views | Views against median | Click rate against median | Share watched against median | Mark |")
    print("|---|---|---|---|---|---|")
    for v in sorted(videos, key=lambda v: -v["views"]):
        r = v["views"] / med["views"] if med["views"] else 0
        mark = "winner" if r >= 2 else "miss" if r <= 0.5 else ""
        print(f"| {v['title'][:48]} | {v['views']:,.0f} | {r:.1f}x | {ratio(v['ctr'], med['ctr'])} | {ratio(v['watched'], med['watched'])} | {mark} |")

    dated = sorted(v["date"] for v in videos if v["date"])
    if len(dated) >= 3:
        gaps = [(b - a).days for a, b in zip(dated, dated[1:])]
        span = (dated[-1] - dated[0]).days or 1
        print()
        print(f"Uploads {len(dated)} over {span} days, about {len(dated) * 7 / span:.1f} a week.")
        print(f"Gap between uploads, median {statistics.median(gaps):.0f} days, longest {max(gaps)} days, shortest {min(gaps)} days.")
        if max(gaps) >= 3 * max(statistics.median(gaps), 1):
            print("The longest gap is three times the usual or more, so the rhythm is uneven.")
    else:
        print()
        print("Fewer than 3 dated videos, so upload rhythm was not checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
