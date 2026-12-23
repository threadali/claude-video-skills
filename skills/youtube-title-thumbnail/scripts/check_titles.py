"""Check a list of YouTube titles against the title rules.
Standard library only.

Usage:
    python check_titles.py titles.txt
    python check_titles.py titles.txt --search "squeaky disc brake"

The file holds one title a line. Blank lines and lines that start with # are
skipped. For each title it reports the length, what a feed still shows when
it cuts the title at 40 characters, and any rule the title breaks:
    over 60 characters
    more than two words in capitals
    a row of symbols such as !! or ?!
    the word "and" joining two ideas (a note, not a fail)
With --search it also says whether every word of the search is in the title
and whether they all sit inside the first 40 characters.

Exit code 0 when no title breaks a rule, 1 when one does, 2 when the file
could not be read.
"""
import argparse
import re
import sys


def main():
    ap = argparse.ArgumentParser(description="Check YouTube titles for length, capitals, symbols and search words.")
    ap.add_argument("file")
    ap.add_argument("--search", help="the search the video should be found for")
    ap.add_argument("--max", type=int, default=60, help="longest title allowed, in characters")
    ap.add_argument("--front", type=int, default=40, help="characters a feed shows before it cuts the title")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8-sig") as fh:
            titles = [l.strip() for l in fh if l.strip() and not l.lstrip().startswith("#")]
    except OSError as exc:
        print(f"Cannot read {args.file}. {exc}")
        return 2
    if not titles:
        print("No titles found. Put one title on each line.")
        return 2

    want = re.findall(r"[a-z0-9']+", args.search.lower()) if args.search else []
    failed = 0
    print("| # | Title | Length | First 40 characters | Result |")
    print("|---|---|---|---|---|")
    for n, title in enumerate(titles, 1):
        problems, notes = [], []
        if len(title) > args.max:
            problems.append(f"{len(title) - args.max} over {args.max}")
        caps = [w for w in re.findall(r"[A-Za-z']+", title) if len(w) > 1 and w.isupper()]
        if len(caps) > 2:
            problems.append(f"{len(caps)} words in capitals")
        if re.search(r"[!?]{2,}|[^\w\s,.'?!%$&()\"-]{2,}", title):
            problems.append("row of symbols")
        if re.search(r"\band\b", title, re.I):
            notes.append("has and, check it is one idea")
        if want:
            words = re.findall(r"[a-z0-9']+", title.lower())
            front = re.findall(r"[a-z0-9']+", title[:args.front].lower())
            missing = [w for w in want if w not in words]
            if missing:
                notes.append("search words missing " + " ".join(missing))
            elif all(w in front for w in want):
                notes.append("search words in the first 40")
            else:
                notes.append("search words present but past the first 40")
        if problems:
            failed += 1
        result = ("FAIL " + ", ".join(problems)) if problems else "ok"
        if notes:
            result += ". Note " + ", ".join(notes)
        print(f"| {n} | {title} | {len(title)} | {title[:args.front]} | {result} |")
    print()
    print(f"Titles read {len(titles)}. " + (f"FAIL, {failed} to fix" if failed else "PASS"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
