#!/usr/bin/env python3
"""Rebuild references/ from the RMiT PDF. Works on any system.

    python3 -m pip install -r tools/requirements.txt
    python3 tools/build_references.py pd-rmit.pdf <output-dir>

Using positions keeps each "S"/"G" label, paragraph number and list marker
next to the text it belongs to. Each paragraph gets one heading:

    #### 10.54 [S] (p. 33)          main body
    #### App 5 E.1 (p. 55)          appendix paragraph (BNM prints no S/G there)

After a new RMiT version, check SECTIONS and APPENDIX_FILES below, then run
tools/validate.py.
"""
import collections
import re
import sys
from pathlib import Path

DOC = "RMiT (BNM/RH/PD 028-98, issued 25 Sep 2026)"
# main-body section number -> output file
SECTIONS = {
    **{n: "00-part-a-overview.md" for n in range(1, 8)},
    8: "08-09-governance-and-risk.md", 9: "08-09-governance-and-risk.md",
    10: "10-technology-operations.md", 11: "11-cybersecurity.md",
    **{n: "12-15-digital-audit-awareness.md" for n in range(12, 16)},
    **{n: "part-c-regulatory-process.md" for n in range(16, 19)},
}
APPENDIX_FILES = {
    **{n: "app01-04-media-sst-digital-mobile.md" for n in range(1, 5)},
    5: "app05-cybersecurity-controls.md",
    **{n: "app06-08-notification-thirdparty.md" for n in range(6, 9)},
    9: "app09-emerging-tech.md", 10: "app10-cloud.md",
    11: "app11-fraud-detection.md", 12: "app12-ncii-code-of-practice.md",
}
TITLES = {
    "00-part-a-overview.md": "Part A: overview, applicability, definitions (§1–7)",
    "08-09-governance-and-risk.md": "§8 Governance, §9 Technology risk management",
    "10-technology-operations.md": "§10 Technology operations management",
    "11-cybersecurity.md": "§11 Cybersecurity management",
    "12-15-digital-audit-awareness.md": "§12 Digital services, §13 Audits, §14 External assurance, §15 Awareness",
    "part-c-regulatory-process.md": "Part C: §16–18 Notification, consultation, gap analysis",
    "app01-04-media-sst-digital-mobile.md": "Appendices 1–4: removable media, self-service terminals, digital services, mobile",
    "app05-cybersecurity-controls.md": "Appendix 5: cybersecurity controls",
    "app06-08-notification-thirdparty.md": "Appendices 6–8: simplified notification, risk assessment report, third-party risks",
    "app09-emerging-tech.md": "Appendix 9: guidance on emerging technologies",
    "app10-cloud.md": "Appendix 10: cloud services",
    "app11-fraud-detection.md": "Appendix 11: fraud detection standards",
    "app12-ncii-code-of-practice.md": "Appendix 12: NCII Code of Practice",
}
MARK = re.compile(r"^(\([a-z]{1,5}\)|[ivx]{1,5}\)|\d{1,2}\.|[•\-–])$")


def read_lines(pdf_path):
    """Yield (page, y, [(x, text), ...]) for each line. A wide gap starts a new segment."""
    try:
        import pdfplumber
    except ImportError:
        raise SystemExit("pdfplumber is missing. Run: python3 -m pip install -r tools/requirements.txt")

    def raised(c):
        return c[3] < 9 and c[4].isdigit()

    with pdfplumber.open(pdf_path) as pdf:
        for number, page in enumerate(pdf.pages, 1):
            chars = [(c["x0"], c["x1"], c["matrix"][5], c["size"], c["text"]) for c in page.chars]
            page.close()
            lines = []  # [baseline, chars], from the top of the page down
            for c in sorted((c for c in chars if not raised(c)), key=lambda c: -c[2]):
                if not lines or lines[-1][0] - c[2] > 1.5:
                    lines.append([c[2], []])
                lines[-1][1].append((*c, False))
            # Small raised digits are footnote numbers. They belong to the line just below them.
            for c in chars:
                if raised(c) and lines:
                    min(lines, key=lambda ln: abs(c[2] - ln[0] - 3))[1].append((*c, True))
            for y, row in lines:
                segs, text, x0, end, space, sup = [], "", None, None, False, False
                for left, right, _, _, char, small in sorted(row, key=lambda c: c[0]):
                    if char.isspace():
                        space = True
                        continue
                    if sup and not small:
                        text += "]"
                    if end is None:
                        x0 = left
                    elif left - end > 9:
                        segs.append((x0, text))
                        text, x0 = "", left
                    elif space or left - end > 2:
                        text += " "
                    if small and not sup:
                        text += "[fn "
                    text, end, space, sup = text + char, right, False, small
                if text:
                    yield number, y, segs + [(x0, text + ("]" if sup else ""))]


def join(a, b):
    if not a:
        return b
    # Word does not hyphenate, so a trailing hyphen is part of the word.
    if re.search(r"[A-Za-z]-$", a) and re.match(r"[a-z]", b):
        return a + b
    return a + " " + b


class Builder:
    def __init__(self):
        self.files = collections.OrderedDict()
        self.file = None
        self.notes = {}
        self.body = []       # open blocks: [depth, marker, text]
        self.stack = []      # open list levels: (marker x, text x)
        self.text_x = 0
        self.app = None
        self.part = ""
        self.group = ""
        self.title_open = False

    def out(self, s):
        self.files.setdefault(self.file, []).append(s)

    def flush(self):
        blocks, self.body, self.stack = self.body, [], []
        cited = []
        for depth, mark, text in blocks:
            pad = "  " * max(depth - 1, 0)
            if not mark and self.files.get(self.file) and self.files[self.file][-1]:
                self.out("")
            self.out(f"{pad}- {'' if mark == '•' else mark + ' '}{text}".rstrip() if mark else ("  " * depth) + text)
            if not mark:
                self.out("")
            cited += re.findall(r"\[fn (\d+)\]", text)
        if blocks and blocks[-1][1]:
            self.out("")
        for n in cited:
            self.out(f"> [fn {n}] {{{{fn{n}}}}}")
            self.out("")

    def head(self, level, text):
        self.flush()
        self.out("#" * level + " " + text)
        self.out("")

    def para(self, pid, label, page, text, x):
        self.head(4, f"{pid}{' [' + label + ']' if label else ''} (p. {page})")
        self.text_x = x
        if text:
            self.body.append([0, "", text])

    def add(self, x, segs, new_block):
        """Add a list item, a continuation line or a new block of text."""
        # Some markers sit too close to their text to be a separate segment.
        m = re.match(r"^(\([a-z]\)|\([ivx]{1,5}\)|[ivx]{1,5}\)) (.+)", segs[0][1])
        if m:
            segs = [(x, m[1]), (x + 5.5 * len(m[1]) + 6, m[2])] + list(segs[1:])
        if MARK.match(segs[0][1]):
            mark, text = segs[0][1], " ".join(s[1] for s in segs[1:])
            text_x = segs[1][0] if len(segs) > 1 else x + 24
            while self.stack and x < self.stack[-1][0] - 8:
                self.stack.pop()
            if not self.stack or x > self.stack[-1][0] + 8:
                self.stack.append((x, text_x))
            self.body.append([len(self.stack), mark, text])
            return
        text = " ".join(s[1] for s in segs)
        while self.stack and x < self.stack[-1][1] - 9:
            self.stack.pop()
            new_block = True
        if self.body and not new_block:
            self.body[-1][2] = join(self.body[-1][2], text)
        else:
            self.body.append([len(self.stack), "", text])

    def finish(self):
        self.flush()
        for name, rows in self.files.items():
            text = re.sub(r"\{\{fn(\d+)\}\}", lambda m: self.notes.get(m[1], "MISSING FOOTNOTE"), "\n".join(rows))
            yield name, re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def build(pdf_path):
    b = Builder()
    note, last_y, last_page = None, None, None
    started = False
    for page, y, segs in read_lines(pdf_path):
        if y > 780 or y < 45:
            continue
        x = segs[0][0]
        full = " ".join(s[1] for s in segs)
        if page != last_page:
            note, gap = None, None
        else:
            gap = last_y - y
        carried = page != last_page
        last_y, last_page = y, page
        if not started:
            if full.replace(" ", "") == "PARTAOVERVIEW" or re.match(r"^PART A", full) and page > 3:
                started = True
                b.file = SECTIONS[1]
            continue
        if "intentionally left" in full:
            continue
        m = re.match(r"^\[fn (\d+)\] ?(.*)", full)
        if m and x < 80:
            note = m[1]
            b.notes[note] = m[2]
            continue
        if note:
            b.notes[note] = join(b.notes[note], full)
            continue
        if re.match(r"^PART [ABC]\b", full):
            # The new Part's first section picks its own file.
            b.flush()
            continue
        if re.match(r"^(APPENDI ?CES|OVERVIEW|POLICY REQUIREMENTS|REGULATORY PROCESS)$", full):
            last_page = None  # treat the next line as the top of a page
            continue
        m = re.match(r"^Appendix (\d+) (.+)", full)
        if m and x < 80 and gap is None:
            b.flush()
            b.app, b.part, b.group = int(m[1]), "", ""
            b.file = APPENDIX_FILES[b.app]
            b.head(2, full)
            b.title_open = True
            continue
        if b.app:
            appendix_line(b, page, x, segs, full, gap, carried)
        else:
            body_line(b, page, x, segs, full, gap, carried)
    return b.finish()


def is_new_block(b, gap, carried):
    if carried:
        return bool(b.body) and bool(re.search(r"[.;:]$", b.body[-1][2]))
    return gap is not None and gap > 17


def body_line(b, page, x, segs, full, gap, carried):
    title, b.title_open = b.title_open, False
    rows = b.files.get(b.file, [])
    if title and gap is not None and gap < 17 and x > 100:
        rows[-2] = join(rows[-2], full)
        return
    segs = list(segs)
    label = ""
    if segs[0][1] in ("S", "G") and x < 90:
        label = segs.pop(0)[1]
    m = re.match(r"^(\d{1,2}\.\d{1,2})(?: (.*))?$", segs[0][1]) if segs else None
    if m and segs[0][0] < 115 and int(m[1].split(".")[0]) in SECTIONS:
        rest = [m[2]] if m[2] else []
        rest += [s[1] for s in segs[1:]]
        b.para(m[1], label, page, " ".join(rest), segs[1][0] if len(segs) > 1 else 137)
        return
    if re.match(r"^\d{1,2}$", segs[0][1]) and len(segs) > 1 and x < 80 and int(segs[0][1]) in SECTIONS:
        b.flush()
        b.file = SECTIONS[int(segs[0][1])]
        b.head(2, f"{segs[0][1]} {' '.join(s[1] for s in segs[1:])}")
        b.title_open = True
        return
    if x < 82 and not label and b.text_x > 100 and re.match(r"^[A-Z]", full) and len(full) < 90 and not full.endswith("."):
        b.head(3, full)
        return
    if label:
        raise SystemExit(f"p.{page}: label {label} without a paragraph number: {full}")
    b.add(segs[0][0], segs, is_new_block(b, gap, carried))


def appendix_line(b, page, x, segs, full, gap, carried):
    title, b.title_open = b.title_open, False
    rows = b.files.get(b.file, [])
    if title and gap is not None and gap < 17:
        rows[-2] = join(rows[-2], full)
        b.title_open = True
        return
    name = f"App {b.app}"
    if x < 80 and re.match(r"^Part [A-E]: ", full):
        b.part = full[5] + "."
        b.head(3, f"{name} {full}")
        b.title_open = True
        return
    if x < 80 and b.app == 2 and re.match(r"^(Non- ?)?Cash SST$", full):
        b.part = "NonCash " if full.startswith("Non") else "Cash "
        b.head(3, f"{name} {full}")
        return
    if b.app == 12:
        m = re.match(r"^(\d{1,2}(?:\.\d{1,2}){0,2})(?: (.*))?$", segs[0][1])
        if m and x < 80:
            rest = " ".join(([m[2]] if m[2] else []) + [s[1] for s in segs[1:]])
            depth = m[1].count(".")
            # A short capitalised line with no full stop is a heading.
            if depth < 2 and len(rest) < 75 and not re.search(r"[.,;:–-]$", rest) and re.match(r"^[A-Z]", rest) \
                    and not re.match(r"^(The|This|For|Where|Pursuant|Notwithstanding|Senior|NCII ent|A|In|All)\b", rest):
                b.head(3, f"{name} {m[1]} {rest}")
            else:
                b.para(f"{name} {m[1]}", "", page, rest, segs[1][0] if len(segs) > 1 else 110)
            return
    else:
        m = re.match(r"^(\d{1,2})\.(?: (.*))?$", segs[0][1])
        if m and x < (100 if b.app == 6 else 79):
            rest = " ".join(([m[2]] if m[2] else []) + [s[1] for s in segs[1:]])
            b.para(f"{name} {b.part}{m[1]}", "", page, rest, segs[1][0] if len(segs) > 1 else 100)
            return
    b.add(x, segs, is_new_block(b, gap, carried))


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for name, text in build(sys.argv[1]):
        text = f"# {DOC}: {TITLES[name]}\n\n" + text
        (out / name).write_text(text, encoding="utf-8")
        print(f"{name}: {len(re.findall('^#### ', text, re.M))} paragraphs")


if __name__ == "__main__":
    main()
