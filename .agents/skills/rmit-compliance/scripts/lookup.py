#!/usr/bin/env python3
"""Print the exact RMiT text of one or more paragraphs.

  lookup.py 10.54                 one paragraph (10.54(c) works too)
  lookup.py 10.53-10.57           a range
  lookup.py "App 5 E.1" "App 9"   appendix paragraphs, or a whole appendix
  lookup.py --search "encryption key"
  lookup.py --list [10]           list paragraph IDs
"""
import argparse
import re
import sys
from pathlib import Path

REFS = Path(__file__).resolve().parent.parent / "references"
HEAD = re.compile(r"^#### (.+?)(?: \[([SG])\])? \(p\. (\d+)\)$")
APP = re.compile(r"^app(?:endix)?\.?\s*(\d{1,2})(?:[\s.]+(cash|noncash|non-cash)\b)?(?:[\s.]*([a-e])\b)?[\s.]*(\d[\d.]*)?$", re.I)


def load():
    """Return {paragraph id: record}, in document order."""
    paras = {}
    for path in sorted(REFS.glob("*.md")):
        if path.name == "INDEX.md":
            continue
        section, current = "", None
        for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = HEAD.match(line)
            if m:
                current = {"id": m[1], "label": m[2] or "", "page": int(m[3]), "file": path.name,
                           "line": no, "section": section, "text": []}
                paras[m[1]] = current
            elif line.startswith("#"):
                section, current = line.lstrip("# "), None
            elif current:
                current["text"].append(line)
    for p in paras.values():
        p["text"] = "\n".join(p["text"]).strip()
    return paras


def normalise(query):
    """'app5 e.1(c)' -> 'App 5 E.1'; '10.54(a)' -> '10.54'."""
    q = re.sub(r"(\([a-z]+\))+$", "", query.strip().lstrip("§"), flags=re.I).strip()
    if re.fullmatch(r"\d{1,2}(\.\d{1,2})?", q):
        return q
    m = APP.match(q)
    if not m:
        return None
    out = f"App {int(m[1])}"
    if m[2]:
        out += " NonCash" if m[2].lower().startswith("non") else " Cash"
    if m[3]:
        out += f" {m[3].upper()}"
    if m[4]:
        out += ("." if m[3] else " ") + m[4].rstrip(".")
    return out


def level(p):
    """BNM's label, or this skill's reading for the unlabelled appendices (see CHECKLIST.md)."""
    if p["label"] or not p["id"].startswith("App"):
        return p["label"]
    return {"9": "M*", "10": "G*"}.get(p["id"].split()[1], "S*")


def order(pid):
    return [(0, int(t), "") if t.isdigit() else (1, 0, t) for t in re.findall(r"\d+|[A-Za-z]+", pid)]


def find(query, paras):
    """Return the matching paragraph IDs, or [] if there are none."""
    m = re.fullmatch(r"\s*(\d{1,2}\.\d{1,2})\s*[-–]\s*(\d{1,2}\.\d{1,2})\s*", query)
    if m:
        lo, hi = order(m[1]), order(m[2])
        return [p for p in paras if not p.startswith("App") and lo <= order(p) <= hi]
    pid = normalise(query)
    if pid is None:
        return []
    if pid in paras:
        return [pid]
    return [p for p in paras if p.startswith((pid + ".", pid + " "))]


def show(p):
    label = f" [{p['label']}]" if p["label"] else " [no printed label]"
    return f"{p['id']}{label}  page {p['page']}  references/{p['file']}:{p['line']}\n{p['section']}\n\n{p['text']}\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paras", nargs="*")
    ap.add_argument("--search", metavar="TEXT")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    paras = load()
    if args.search:
        words = re.sub(r"\s+", " ", args.search).lower()
        hits = 0
        for p in paras.values():
            flat = re.sub(r"\s+", " ", p["text"])
            at = flat.lower().find(words)
            if at >= 0:
                hits += 1
                print(f"{p['id']}{' [' + p['label'] + ']' if p['label'] else ''} (p. {p['page']}): "
                      f"...{flat[max(0, at - 70):at + len(words) + 90]}...")
        print(f"\n{hits} paragraph(s)")
        return 0 if hits else 1
    if args.list:
        ids = [i for q in args.paras for i in find(q, paras)] if args.paras else list(paras)
        for i in ids:
            first = paras[i]["text"].split("\n")[0]
            print(f"{i}{' [' + paras[i]['label'] + ']' if paras[i]['label'] else ''}: {first[:100]}")
        return 0 if ids else 1
    if not args.paras:
        ap.print_help()
        return 2
    missing = 0
    for q in args.paras:
        ids = find(q, paras)
        if not ids:
            missing += 1
            print(f"Not found: {q}. Try --search, or --list for the IDs.", file=sys.stderr)
        for i in ids:
            print(show(paras[i]))
            print("-" * 72)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
