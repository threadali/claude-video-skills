"""Test that each skill description picks up the right requests.
Standard library only.

Every skill keeps evals/triggers.json with 5 phrases that should pick it and
3 that should not. This script turns them into one blind routing test.

    python scripts/trigger_check.py prompt > test.txt
        Prints the test. It lists every skill's name and description, then
        every phrase in a fixed shuffled order with no answers shown.
        Give it to a model with no other context and save the JSON it returns,
        for example with  claude -p < test.txt > answers.json

    python scripts/trigger_check.py score answers.json
        Compares the answers with the expected skill for each phrase and
        prints every miss. Exit code 0 when nothing missed.
"""
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load():
    skills, cases = [], []
    for folder in sorted((ROOT / "skills").iterdir()):
        skill = folder / "SKILL.md"
        if not skill.exists():
            continue
        m = re.search(r"^description:\s*(.+)$", skill.read_text(encoding="utf-8"), re.M)
        skills.append((folder.name, m.group(1).strip() if m else ""))
        data = json.loads((folder / "evals" / "triggers.json").read_text(encoding="utf-8"))
        cases += [(p, folder.name) for p in data["should_trigger"]]
        cases += [(c["prompt"], c["use_instead"]) for c in data["should_not_trigger"]]
    random.Random(7).shuffle(cases)
    return skills, cases


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("prompt", "score"):
        print(__doc__)
        return 2
    skills, cases = load()
    if sys.argv[1] == "prompt":
        print("You are choosing which skill, if any, should handle each request. You know only the names and descriptions below.")
        print()
        for name, desc in skills:
            print(f"- {name}: {desc}")
        print()
        print("For each numbered request, pick the one skill that should handle it, or none when no skill fits.")
        print('Answer with one JSON object and nothing else, such as {"1": "skill-name", "2": "none"}.')
        print()
        for n, (phrase, _) in enumerate(cases, 1):
            print(f"{n}. {phrase}")
        return 0
    if len(sys.argv) < 3:
        print("Give the file of answers to score.")
        return 2
    raw = Path(sys.argv[2]).read_text(encoding="utf-8-sig")
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        print("No JSON object found in the answers file.")
        return 2
    answers = json.loads(m.group(0))
    misses = 0
    for n, (phrase, want) in enumerate(cases, 1):
        got = str(answers.get(str(n), "no answer")).strip()
        if got != want:
            misses += 1
            print(f"MISS {n}. {phrase!r} went to {got}, expected {want}")
    print(f"Phrases {len(cases)}, right {len(cases) - misses}, missed {misses}")
    return 1 if misses else 0


if __name__ == "__main__":
    sys.exit(main())
