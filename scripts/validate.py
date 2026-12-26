"""Check that this repo installs and reads cleanly. Standard library only.

Run from anywhere:  python scripts/validate.py
Exit code 0 means every check passed.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_OF = {
    "answerable-aeo": "claude-aeo",
    "page-one-seo": "claude-seo-skills",
    "seo-agency-autopilot": "claude-seo-agency",
    "click-magnet-ads": "claude-ads-skills",
    "converted-cro": "claude-cro",
    "human-touch-copywriting": "claude-copywriting",
    "feed-worthy-social": "claude-social-media",
    "scroll-stopper-video": "claude-video-skills",
    "inbox-ready-email": "claude-email-marketing",
    "press-worthy-pr": "claude-digital-pr",
    "pipeline-full-sales": "claude-sales-skills",
    "measured-analytics": "claude-tracking-analytics",
    "pixel-perfect-design": "claude-design-skills",
    "ship-it-webdev": "claude-web-dev",
    "fast-lane-performance": "claude-page-speed",
    "locked-down-security": "claude-website-security",
    "360-marketing": "claude-marketing-skills",
}

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []

SIBLINGS = [
    "360-marketing", "page-one-seo", "answerable-aeo", "click-magnet-ads", "ship-it-webdev",
    "pixel-perfect-design", "seo-agency-autopilot", "locked-down-security", "human-touch-copywriting",
    "inbox-ready-email", "converted-cro", "measured-analytics", "press-worthy-pr", "feed-worthy-social",
    "pipeline-full-sales", "fast-lane-performance",
]

# Each shipped script, the sample it runs on and the exit code that sample must give.
SCRIPT_RUNS = [
    ("skills/short-video-scriptwriter/scripts/check_script.py",
     ["skills/short-video-scriptwriter/assets/sample-script.md", "--length", "20"], 1),
    ("skills/video-captions/scripts/check_captions.py",
     ["skills/video-captions/assets/sample-captions.srt", "--max-chars", "32"], 1),
    ("skills/youtube-video-seo/scripts/check_chapters.py",
     ["skills/youtube-video-seo/assets/sample-chapters.txt", "--length", "6:10"], 1),
    ("skills/youtube-title-thumbnail/scripts/check_titles.py",
     ["skills/youtube-title-thumbnail/assets/sample-titles.txt", "--search", "squeaky disc brake"], 1),
    ("skills/video-edit-cut-list/scripts/find_cuts.py",
     ["skills/video-edit-cut-list/assets/sample-rough-cut.srt", "--keep"], 0),
    ("skills/video-retention-review/scripts/read_retention.py",
     ["skills/video-retention-review/assets/sample-retention.csv", "--usual", "65,45,30"], 0),
    ("skills/youtube-channel-audit/scripts/channel_numbers.py",
     ["skills/youtube-channel-audit/assets/sample-videos.csv"], 0),
    ("skills/youtube-script-writer/scripts/check_long_script.py",
     ["skills/youtube-script-writer/assets/sample-long-script.md", "--length", "2:30"], 0),
    # No sample video ships, so this run only proves it stops cleanly on a missing file.
    ("skills/video-pre-publish-check/scripts/inspect_video.py", ["no-such-file.mp4"], 2),
]


def fail(msg):
    errors.append(msg)


def read(path):
    return path.read_text(encoding="utf-8")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def frontmatter(path):
    """Return the frontmatter as a dict of top-level keys, plus the body."""
    text = read(path)
    if not text.startswith("---\n"):
        fail(f"{rel(path)}: no frontmatter")
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        fail(f"{rel(path)}: frontmatter is not closed")
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return meta, text[end + 4:]


def check_manifests():
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    for key in ("name", "description", "version", "license"):
        if not plugin.get(key):
            fail(f"plugin.json: missing {key}")
    for key in ("name", "owner", "plugins"):
        if not market.get(key):
            fail(f"marketplace.json: missing {key}")
    names = set()
    for entry in market.get("plugins", []):
        name = entry.get("name", "")
        if not NAME_RE.match(name):
            fail(f"marketplace.json: bad plugin name {name!r}")
        names.add(name)
        src = entry.get("source")
        if not (isinstance(src, str) and src.startswith("./")):
            fail(f"marketplace.json: {name} source must start with ./")
        if not entry.get("description"):
            fail(f"marketplace.json: {name} has no description")
        if entry.get("version") != plugin.get("version"):
            fail(f"marketplace.json: {name} version differs from plugin.json")
        if entry.get("description") != plugin.get("description"):
            fail(f"marketplace.json: {name} description differs from plugin.json")
    if plugin.get("name") not in names:
        fail("marketplace.json: the plugin in plugin.json is not listed")
    return plugin


def check_skills():
    names = []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        skill = folder / "SKILL.md"
        if not skill.exists():
            fail(f"skills/{folder.name}: no SKILL.md")
            continue
        meta, body = frontmatter(skill)
        if meta.get("name") != folder.name:
            fail(f"skills/{folder.name}: name {meta.get('name')!r} does not match the folder")
        if not NAME_RE.match(folder.name) or len(folder.name) > 64:
            fail(f"skills/{folder.name}: name must be lowercase words joined by hyphens, 64 characters at most")
        desc = meta.get("description", "")
        if len(desc) < 80:
            fail(f"skills/{folder.name}: description is missing or too short")
        if len(desc) > 1024:
            fail(f"skills/{folder.name}: description is over 1024 characters")
        if "Use when" not in desc:
            fail(f"skills/{folder.name}: description does not say when to use the skill")
        if re.search(r"[:;\u2014\u2013]| - ", desc):
            fail(f"skills/{folder.name}: description has punctuation to reword")
        for ref in re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", body):
            if not (folder / ref).exists():
                fail(f"skills/{folder.name}: missing file {ref}")
        for sub in ("references", "assets", "scripts"):
            if (folder / sub).exists():
                for f in (folder / sub).iterdir():
                    if f.is_file() and f"{sub}/{f.name}" not in body:
                        fail(f"skills/{folder.name}: {sub}/{f.name} is never mentioned in SKILL.md")
        names.append(folder.name)
    return names


def check_agents():
    names = []
    for path in sorted((ROOT / "agents").glob("*.md")):
        meta, _ = frontmatter(path)
        if meta.get("name") != path.stem:
            fail(f"agents/{path.name}: name does not match the file name")
        if len(meta.get("description", "")) < 80:
            fail(f"agents/{path.name}: description is missing or too short")
        if not meta.get("tools"):
            fail(f"agents/{path.name}: no tools line")
        names.append(path.stem)
    return names


def markdown_files():
    out = [ROOT / "README.md"]
    for sub in ("skills", "agents", "docs"):
        if (ROOT / sub).exists():
            out += sorted((ROOT / sub).rglob("*.md"))
    return out


def check_links():
    for path in markdown_files():
        for target in re.findall(r"\]\(([^)\s]+)\)", read(path)):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                fail(f"{rel(path)}: broken link {target}")


def prose_lines(text):
    """Yield lines of plain prose: no code, tables, frontmatter, links or markup."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        text = text[end + 4:] if end != -1 else text
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith("|") or line.lstrip().startswith("<"):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", line)
        line = re.sub(r"https?://\S+", "", line)
        yield line


def check_copy():
    """Public copy uses no colons, semicolons or dashes as punctuation."""
    for path in markdown_files():
        if "examples" in path.parts:
            continue  # example output is shown as produced
        for line in prose_lines(read(path)):
            line = re.sub(r"^\s*([-*]|\d+\.)\s+", "", line)  # a list marker is not punctuation
            if re.search(r"[:;\u2014\u2013]| - ", line):
                fail(f"{rel(path)}: punctuation to reword in: {line.strip()[:70]}")


def check_private():
    patterns = [
        (r"[A-Za-z]:[\\/]Users[\\/]", "local path"),
        (r"[\w.+-]+@[\w-]+\.[a-z]{2,}", "email address"),
        (r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16})\b", "key"),
    ]
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    except Exception:
        tracked = []
    for name in tracked:
        if name == "STATUS.md" or (name.startswith(("OWNER-", "tmp/", ".env")) and name != ".env.example"):
            fail(f"{name}: owner only or private file is tracked")
        path = ROOT / name
        if path.suffix in (".png", ".jpg", ".gif") or not path.exists() or name == "scripts/validate.py":
            continue
        text = read(path)
        for pattern, label in patterns:
            m = re.search(pattern, text)
            if m and "git@github.com" not in m.group(0):
                fail(f"{name}: {label} found ({m.group(0)[:30]})")


def check_evals(skills):
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "evals.json"
        if not path.exists():
            fail(f"skills/{name}: no evals/evals.json")
            continue
        try:
            data = json.loads(read(path))
        except ValueError as exc:
            fail(f"skills/{name}/evals/evals.json: not valid JSON ({exc})")
            continue
        if data.get("skill_name") != name:
            fail(f"skills/{name}/evals/evals.json: skill_name does not match the folder")
        if not data.get("evals"):
            fail(f"skills/{name}/evals/evals.json: no cases")
        for case in data.get("evals", []):
            if not case.get("prompt") or not case.get("assertions"):
                fail(f"skills/{name}/evals/evals.json: a case has no prompt or no checks")
        check_triggers(name, skills)


def check_triggers(name, skills):
    """Each skill keeps 5 phrases that must pick it and 3 that must not."""
    path = ROOT / "skills" / name / "evals" / "triggers.json"
    if not path.exists():
        fail(f"skills/{name}: no evals/triggers.json")
        return
    try:
        data = json.loads(read(path))
    except ValueError as exc:
        fail(f"skills/{name}/evals/triggers.json: not valid JSON ({exc})")
        return
    if data.get("skill_name") != name:
        fail(f"skills/{name}/evals/triggers.json: skill_name does not match the folder")
    if len(data.get("should_trigger", [])) < 5:
        fail(f"skills/{name}/evals/triggers.json: fewer than 5 phrases that should pick the skill")
    nots = data.get("should_not_trigger", [])
    if len(nots) < 3:
        fail(f"skills/{name}/evals/triggers.json: fewer than 3 phrases that should not pick the skill")
    for item in nots:
        want = item.get("use_instead")
        if not item.get("prompt") or want is None:
            fail(f"skills/{name}/evals/triggers.json: a phrase has no prompt or no use_instead")
        elif want != "none" and (want not in skills or want == name):
            fail(f"skills/{name}/evals/triggers.json: use_instead {want!r} is not another skill here")


def check_cross_references(skills, agents):
    """A name in backticks that looks like a skill or agent must exist here."""
    known = set(skills) | set(agents)
    stems = ("video", "youtube", "short", "long", "voice", "ai", "animated", "creative", "script",
             "storyboard", "motion")
    files = [ROOT / "skills" / s / "SKILL.md" for s in skills] + sorted((ROOT / "agents").glob("*.md"))
    files += [ROOT / "README.md", ROOT / "docs" / "agent-team.md"]
    for path in files:
        text = read(path)
        for ref in set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", text)):
            if ref not in known and ref.split("-")[0] in stems:
                fail(f"{rel(path)}: names {ref}, which is not a skill or agent here")


def check_scripts():
    for script, args, want in SCRIPT_RUNS:
        if not (ROOT / script).exists():
            fail(f"{script}: missing")
            continue
        run = subprocess.run([sys.executable, script] + args, cwd=ROOT, capture_output=True, text=True)
        if run.returncode != want or run.stderr.strip():
            fail(f"{script}: exit {run.returncode} on its sample, expected {want}. {run.stderr.strip()[:120]}")


def check_readme(plugin, skills, agents):
    readme = read(ROOT / "README.md")
    name = plugin["name"]
    for line in (f"/plugin marketplace add threadali/{REPO_OF[name]}", f"/plugin install {name}@{name}"):
        if line not in readme:
            fail(f"README.md: install line missing ({line})")
    for sib in SIBLINGS:
        if f"threadali/{REPO_OF[sib]}" not in readme:
            fail(f"README.md: no link to the {sib} repo")
    for item in skills + agents:
        if f"`{item}`" not in readme:
            fail(f"README.md: {item} is not in the README")
    for label, count in (("skills", len(skills)), ("agents", len(agents))):
        if not re.search(rf"\b{count} {label}\b", readme):
            fail(f"README.md: does not state {count} {label}")


def main():
    plugin = check_manifests()
    skills = check_skills()
    agents = check_agents()
    check_links()
    check_copy()
    check_private()
    check_evals(skills)
    check_cross_references(skills, agents)
    check_scripts()
    check_readme(plugin, skills, agents)
    print(f"skills {len(skills)}, agents {len(agents)}, scripts {len(SCRIPT_RUNS)}")
    if errors:
        print(f"FAILED with {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
