#!/usr/bin/env python3
"""Check that the skill is consistent. Run it after every change.

  python3 tools/validate.py

Checks the policy text (numbering, labels, list markers, footnotes), that every
checklist paragraph exists with the right level, that every paragraph in §8–18
is covered, links, SKILL.md metadata, and that both copies match.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".claude/skills/rmit-compliance"
sys.path[:0] = [str(SKILL / "scripts"), str(ROOT / "tools")]
sys.dont_write_bytecode = True
import collect_evidence  # noqa: E402
import lookup  # noqa: E402
import sync  # noqa: E402

ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii"]


def check_policy_text(paras):
    last = {}
    for pid, p in paras.items():
        at = f"{p['file']}:{p['line']}"
        if not p["text"]:
            yield f"{at}: {pid} has no text"
        if not pid.startswith("App"):
            sec, n = map(int, pid.split("."))
            if n != last.get(sec, 0) + 1:
                yield f"{at}: {pid} doesn't follow {sec}.{last.get(sec, 0)}"
            last[sec] = n
            if sec >= 8 and not p["label"]:
                yield f"{at}: {pid} has no S or G label"
        for n in re.findall(r"\[fn (\d+)\]", p["text"]):
            if f"> [fn {n}]" not in p["text"]:
                yield f"{at}: {pid} cites footnote {n} without its text"
        level = {}
        for line in p["text"].splitlines():
            if re.fullmatch(r"\s*(\(\w{1,5}\)|[SG]|\d+\.)\s*", line):
                yield f"{at}: {pid} has a stray marker '{line.strip()}'"
            m = re.match(r"^( *)- \(?([a-z]+)\)", line)
            if m:
                depth = len(m[1]) // 2
                level = {k: v for k, v in level.items() if k <= depth}
                n = level.get(depth, 0)
                if m[2] not in (chr(97 + n), ROMAN[n] if n < len(ROMAN) else ""):
                    yield f"{at}: {pid} list marker ({m[2]}) is out of order"
                level[depth] = n + 1
    if "MISSING FOOTNOTE" in "".join(p["text"] for p in paras.values()):
        yield "a footnote text is missing"


def check_checklist(paras):
    text = (SKILL / "CHECKLIST.md").read_text(encoding="utf-8")
    seen, covered = set(), set()
    for no, line in enumerate(text.splitlines(), 1):
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) < 3 or not re.match(r"^(App \d+ |\d+\.\d+)", cells[0]):
            continue
        at = f"CHECKLIST.md:{no}"
        if re.fullmatch(r"[\d., ]+", cells[0]) and "," in cells[0]:      # section J
            ids = [i.strip() for i in cells[0].split(",")]
        else:
            ids = [cells[0]]
            if cells[0] in seen:
                yield f"{at}: {cells[0]} is listed twice"
            seen.add(cells[0])
            hit = lookup.find(cells[0], paras)
            sub = re.search(r"\(([a-z]+)\)$", cells[0])
            if len(hit) == 1:
                want = lookup.level(paras[hit[0]])
                if cells[1] != want and cells[1] in ("S", "G", "S*", "G*", "M*"):
                    yield f"{at}: {cells[0]} is marked {cells[1]}, but should be {want}"
                if sub and f"- ({sub[1]}) " not in paras[hit[0]]["text"]:
                    yield f"{at}: {cells[0]} has no item ({sub[1]})"
        for i in ids:
            hit = lookup.find(i, paras)
            if len(hit) != 1:
                yield f"{at}: {i} isn't a paragraph"
            covered.update(hit)
    named = re.search(r"^Supporting paragraphs: .*$", text, re.M)
    covered.update(re.findall(r"\d+\.\d+", named[0]) if named else [])
    for pid in paras:
        if not pid.startswith("App") and int(pid.split(".")[0]) >= 8 and pid not in covered:
            yield f"CHECKLIST.md: {pid} isn't covered by any row"


def check_script_refs(paras):
    groups = [(s[0], s[2]) for s in collect_evidence.SIGNALS] + [(i[0], i[1]) for i in collect_evidence.INVENTORY]
    for name, ids in groups:
        for i in ids.split(","):
            if not lookup.find(i, paras):
                yield f"collect_evidence.py: '{name}' points to unknown paragraph {i.strip()}"


def check_docs():
    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", skill)
    if not m:
        yield "SKILL.md: front matter must be name and description"
    else:
        if m[1] != SKILL.name:
            yield "SKILL.md: name must match the folder"
        if len(m[2]) > 1024:
            yield "SKILL.md: description is over 1024 characters"
    for doc in [SKILL / "SKILL.md", SKILL / "CHECKLIST.md", SKILL / "references/INDEX.md", ROOT / "README.md"]:
        body = doc.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#\s]+)", body):
            if not re.match(r"[a-z]+:", link) and not (doc.parent / link).exists():
                yield f"{doc.name}: broken link {link}"
        for script in re.findall(r"\b((?:scripts|tools|assets)/\w[\w.]*\.\w+)", body):
            if not (SKILL / script).exists() and not (ROOT / script).exists():
                yield f"{doc.name}: mentions missing file {script}"
    index = (SKILL / "references/INDEX.md").read_text(encoding="utf-8")
    for f in (SKILL / "references").glob("*.md"):
        if f.name != "INDEX.md" and f"`{f.name}`" not in index:
            yield f"INDEX.md: {f.name} isn't listed"


def main():
    paras = lookup.load()
    changed, extra = sync.differences()
    problems = [*check_policy_text(paras), *check_checklist(paras), *check_script_refs(paras), *check_docs(),
                *(f".agents copy differs: {n} (run tools/sync.py)" for n in changed + extra)]
    for p in problems:
        print(p)
    print(f"{len(paras)} paragraphs checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
