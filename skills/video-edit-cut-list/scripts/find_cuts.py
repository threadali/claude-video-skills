"""Find the cuts in a rough recording from its timed transcript (.srt).
Standard library only.

Usage:
    python find_cuts.py rough.srt
    python find_cuts.py rough.srt --min-gap 0.6 --pad 0.1
    python find_cuts.py rough.srt --keep

It lists four kinds of cut:
    silence   a gap between two captions longer than --min-gap
    filler    a caption that is only filler words (sure), or holds some (check)
    restart   a line the speaker began, dropped and began again (sure), or two
              lines that open with the same three words (check, may be a list)
    slow      a caption that stays up far longer than its words need

A cut marked "sure" can be made from the transcript alone. A cut marked
"check" needs a person to listen first. Exit code 0 when the file was read,
2 when it could not be read.
"""
import argparse
import re
import sys

TIME = re.compile(r"(\d+):(\d\d):(\d\d)[,.](\d{1,3})\s*-->\s*(\d+):(\d\d):(\d\d)[,.](\d{1,3})")
FILLERS = ["you know", "i mean", "sort of", "kind of", "um", "uh", "uhm", "er", "erm", "ah", "hmm",
           "basically", "literally", "so yeah", "okay so", "right so"]
FILLER_RE = re.compile(r"\b(" + "|".join(re.escape(f) for f in FILLERS) + r")\b", re.I)

FINISHED = re.compile(r"(?<!\.)[.!?][\"')\]]*\s*$")  # a full stop, not the dots of a dropped line


def seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def stamp(t):
    m, s = divmod(max(t, 0), 60)
    return f"{int(m)}:{s:04.1f}"


def read_cues(text):
    cues = []
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n").strip("\ufeff\n ")):
        lines = [l for l in block.split("\n") if l.strip()]
        if lines and re.fullmatch(r"\d+", lines[0].strip()):
            lines = lines[1:]
        if not lines:
            continue
        m = TIME.search(lines[0])
        if not m:
            continue
        g = m.groups()
        words = " ".join(re.sub(r"<[^>]+>|\{[^}]+\}", "", l).strip() for l in lines[1:])
        cues.append({"start": seconds(*g[:4]), "end": seconds(*g[4:]), "text": words})
    return cues


def plain_words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def main():
    ap = argparse.ArgumentParser(description="List the cuts in a rough recording from its .srt transcript.")
    ap.add_argument("file")
    ap.add_argument("--min-gap", type=float, default=0.8, help="shortest silence worth cutting, in seconds")
    ap.add_argument("--pad", type=float, default=0.15, help="quiet kept on each side of a cut, in seconds")
    ap.add_argument("--min-cps", type=float, default=5.0, help="a caption slower than this many characters a second is flagged")
    ap.add_argument("--keep", action="store_true", help="also print the ranges to keep after the sure cuts")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8-sig") as fh:
            cues = read_cues(fh.read())
    except OSError as exc:
        print(f"Cannot read {args.file}. {exc}")
        return 2
    if not cues:
        print("No timed captions found. The file needs lines such as 00:00:01,000 --> 00:00:03,500")
        return 2

    cuts = []  # (start, end, kind, sure, note)
    for i, cue in enumerate(cues):
        words = plain_words(cue["text"])
        dur = cue["end"] - cue["start"]
        left = FILLER_RE.sub(" ", cue["text"])
        found = FILLER_RE.findall(cue["text"])
        only_filler = found and not plain_words(left)
        nxt = cues[i + 1] if i + 1 < len(cues) else None
        # Sure only when the line stops unfinished and the next one says all of it and goes on.
        # Two finished lines that open alike may be a list said on purpose, so a person reads them.
        restart = maybe_restart = False
        if nxt and len(words) >= 2:
            after = plain_words(nxt["text"])
            restart = (len(after) > len(words) and after[:len(words)] == words
                       and not FINISHED.search(cue["text"]))
            maybe_restart = not restart and len(words) >= 3 and after[:3] == words[:3]
        if only_filler:
            cuts.append((cue["start"], cue["end"], "filler", True, cue["text"]))
        elif restart:
            cuts.append((cue["start"], nxt["start"], "restart", True, cue["text"]))
        else:
            if maybe_restart:
                cuts.append((cue["start"], nxt["start"], "restart", False, cue["text"]))
            if found:
                cuts.append((cue["start"], cue["end"], "filler", False,
                             f"{len(found)} inside. {cue['text']}"))
            if dur >= 2.5 and len(cue["text"]) / dur < args.min_cps:
                cuts.append((cue["start"], cue["end"], "slow", False, cue["text"]))
        if nxt and not restart:
            gap = nxt["start"] - cue["end"]
            if gap >= args.min_gap:
                cuts.append((cue["end"] + args.pad, nxt["start"] - args.pad, "silence", True, "no speech"))

    cuts.sort(key=lambda c: c[0])
    total = cues[-1]["end"] - cues[0]["start"]
    check = [c for c in cuts if not c[3]]
    # What stays after the sure cuts. A sliver under half a second between two cuts goes too.
    keep, at = [], cues[0]["start"]
    for s, e, _, ok, _ in cuts:
        if not ok:
            continue
        if s - at >= 0.5:
            keep.append((at, s))
        at = max(at, e)
    if cues[-1]["end"] - at >= 0.5:
        keep.append((at, cues[-1]["end"]))
    kept = sum(e - s for s, e in keep)

    print("| # | Cut from | Cut to | Saves | Kind | Sure or check | Words |")
    print("|---|---|---|---|---|---|---|")
    for n, (s, e, kind, ok, note) in enumerate(cuts, 1):
        saves = f"{e - s:.1f} s" if ok else "listen"
        print(f"| {n} | {stamp(s)} | {stamp(e)} | {saves} | {kind} | {'sure' if ok else 'check'} | {note[:60]} |")
    print()
    print(f"Captions read {len(cues)}. Recording runs {stamp(total)} from first word to last.")
    print(f"Sure cuts {sum(1 for c in cuts if c[3])}, saving {total - kept:.1f} s. Left after sure cuts {stamp(kept)}.")
    print(f"To check by ear {len(check)}.")
    if args.keep:
        print()
        print("Keep ranges after the sure cuts")
        for n, (s, e) in enumerate(keep, 1):
            print(f"{n}. {stamp(s)} to {stamp(e)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
