#!/usr/bin/env python3
"""Copy .claude/skills/rmit-compliance (the source) over the .agents copy.

  python3 tools/sync.py           copy
  python3 tools/sync.py --check   only report differences (exit 1 if any)

Files that exist only for other agents, listed in KEEP, are left alone.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".claude/skills/rmit-compliance"
DST = ROOT / ".agents/skills/rmit-compliance"
KEEP = {"agents/openai.yaml"}


def files(base):
    return {p.relative_to(base).as_posix(): p for p in base.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}


def differences():
    src, dst = files(SRC), files(DST)
    changed = [n for n in src if n not in dst or src[n].read_bytes() != dst[n].read_bytes()]
    extra = [n for n in dst if n not in src and n not in KEEP]
    return sorted(changed), sorted(extra)


def main():
    changed, extra = differences()
    if "--check" in sys.argv:
        for n in changed + extra:
            print(f"differs: {n}")
        return 1 if changed or extra else 0
    for n in changed:
        (DST / n).parent.mkdir(parents=True, exist_ok=True)
        (DST / n).write_bytes((SRC / n).read_bytes())
    for n in extra:
        (DST / n).unlink()
    print(f"{len(changed)} file(s) copied, {len(extra)} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
