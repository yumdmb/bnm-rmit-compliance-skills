#!/usr/bin/env python3
"""Check RMiT findings and turn them into a report.

  render_report.py findings.json [--out report.md] [--csv findings.csv]

See assets/findings.example.json for the format. The script refuses to write
anything until every finding passes, and it does all the counting.
"""
import argparse
import collections
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lookup  # noqa: E402

STATUS = collections.OrderedDict([
    ("gap", "❌ Gap"), ("partial", "🟡 Partial"), ("met", "✅ Met"),
    ("not_verifiable", "❔ Not verifiable"), ("na", "➖ N/A")])
SEVERITY = {"high": 0, "medium": 1, "low": 2}
TBC = "To be confirmed"


def as_list(v):
    return [v] if isinstance(v, str) and v.strip() else [x for x in (v or []) if str(x).strip()]


def check(data, paras):
    """Return a list of problems. Adds the level and page to each finding."""
    errors, seen = [], set()
    for key in ("title", "scope", "profile", "findings"):
        if not data.get(key):
            errors.append(f"missing '{key}'")
    for t in data.get("triggers", []):
        if len(lookup.find(t.get("para", ""), paras)) != 1:
            errors.append(f"trigger '{t.get('para')}': unknown paragraph")
    for n, f in enumerate(data.get("findings", []), 1):
        pid = f.get("para", "")
        where = f"finding {n} ({pid or 'no para'})"
        ids = lookup.find(pid, paras)
        if len(ids) != 1:
            errors.append(f"{where}: unknown paragraph. Use an ID from scripts/lookup.py --list")
            continue
        p = paras[ids[0]]
        f["_level"], f["_page"] = lookup.level(p), p["page"]
        if pid in seen:
            errors.append(f"{where}: listed twice. Merge the entries")
        seen.add(pid)
        status, sev = f.get("status"), f.get("severity")
        if status not in STATUS:
            errors.append(f"{where}: status must be one of {', '.join(STATUS)}")
            continue
        if not f.get("requirement"):
            errors.append(f"{where}: needs a short 'requirement'")
        if status in ("gap", "partial", "met") and not as_list(f.get("evidence")):
            errors.append(f"{where}: '{status}' needs evidence")
        if status in ("gap", "partial"):
            if sev not in SEVERITY:
                errors.append(f"{where}: needs a severity: high, medium or low")
            elif sev == "high" and f["_level"] not in ("S", "S*"):
                errors.append(f"{where}: only S and S* paragraphs can be high, and this one is {f['_level']}")
            elif sev == "medium" and f["_level"] in ("G", "G*"):
                errors.append(f"{where}: a guidance paragraph ({f['_level']}) can only be low")
            if not f.get("recommendation"):
                errors.append(f"{where}: needs a recommendation")
        elif sev:
            errors.append(f"{where}: only gap and partial take a severity")
        if status == "not_verifiable" and not f.get("evidence_needed"):
            errors.append(f"{where}: needs 'evidence_needed'")
        if status == "na" and not f.get("reason"):
            errors.append(f"{where}: needs a 'reason'")
    return errors


def cell(v):
    return str(v).replace("|", "\\|").replace("\n", " ").strip()


def rank(f):
    return (list(STATUS).index(f["status"]) if f["status"] not in ("gap", "partial") else 0,
            SEVERITY.get(f.get("severity"), 9), list(STATUS).index(f["status"]))


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + \
           ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows] + [""]


def render(data):
    found = sorted(data["findings"], key=rank)
    count = collections.Counter(f["status"] for f in found)
    todo = [f for f in found if f["status"] in ("gap", "partial")]
    sev = collections.Counter(f["severity"] for f in todo)
    out = [f"# RMiT review: {data['title']}", "",
           "Checked against BNM's Risk Management in Technology policy document (BNM/RH/PD 028-98, issued 25 Sep 2026).", "",
           "## 1. Scope and profile", "", f"- **Scope:** {data['scope']}"]
    out += [f"- **{label}:** {data[key]}" for key, label in (("mode", "Mode"), ("date", "Date")) if data.get(key)]
    out += [""] + table(["Item", "Value", "Basis"], [
        (p["item"], p["value"], "**Assumed**" if p.get("assumed") else "Confirmed") for p in data["profile"]])
    out += ["## 2. Summary", ""] + table(["Status", "Count"], [(STATUS[s], count[s]) for s in STATUS])
    out += [f"Open items by severity: {sev['high']} High, {sev['medium']} Medium, {sev['low']} Low.", ""]
    top = [f for f in todo if f["severity"] == "high"] or todo[:3]
    if top:
        out += ["Top items:", ""] + [f"- **{f['para']}** ({f['severity'].title()}): {f['requirement'].rstrip('. ')}. {f['recommendation']}" for f in top] + [""]
    out += ["## 3. BNM triggers and dates", ""]
    out += [f"- **{t['para']}:** {t['note']}" for t in data.get("triggers", [])] or ["None found."]
    out += ["", "## 4. Findings", ""]
    judged = [f for f in found if f["status"] in ("gap", "partial", "met")]
    out += table(["Para", "Level", "PDF page", "Requirement", "Status", "Severity", "Evidence", "Recommendation"], [
        (f["para"], f["_level"], f["_page"], f["requirement"], STATUS[f["status"]], (f.get("severity") or "-").title(),
         "; ".join(as_list(f["evidence"])), ". ".join(x.rstrip(". ") for x in (f.get("recommendation"), f.get("note")) if x) or "-")
        for f in judged]) if judged else ["None.", ""]
    out += ["## 5. Action plan", ""]
    out += table(["Para", "Severity", "Action", "Owner", "Target date", "Milestone"], [
        (f["para"], f["severity"].title(), f["recommendation"], f.get("owner") or TBC, f.get("target_date") or TBC,
         f.get("milestone") or TBC) for f in todo]) if todo else ["No open items.", ""]
    ask = [f for f in found if f["status"] == "not_verifiable"]
    out += ["## 6. Evidence to gather", "", "These aren't gaps. The material reviewed can't show them.", ""]
    out += table(["Para", "Level", "Requirement", "Evidence needed"], [
        (f["para"], f["_level"], f["requirement"], f["evidence_needed"]) for f in ask]) if ask else ["None.", ""]
    skipped = [f for f in found if f["status"] == "na"]
    if skipped:
        out += ["## 7. Not applicable", ""] + table(["Para", "Requirement", "Reason"], [(f["para"], f["requirement"], f["reason"]) for f in skipped])
    out += ["## Notes", "",
            "- This is an engineering self-check, not a compliance attestation. The institution's risk, compliance and audit functions decide whether it complies.",
            "- S and G are BNM's labels. S*, G* and M* are this skill's reading of the appendices, which BNM doesn't label.",
            "- This report lists weaknesses. Share it only with people who need it.", ""]
    return "\n".join(out)


def safe(v):
    """Stop spreadsheet apps from reading a cell as a formula."""
    s = str(v)
    return "'" + s if s[:1] in ("=", "+", "-", "@", "\t", "\r") else s


def write_csv(data, path):
    head = ["Para", "Level", "PDF page", "Requirement", "Status", "Severity", "Evidence", "Recommendation", "Note",
            "Owner", "Target date", "Milestone", "Evidence needed", "Reason"]
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(head)
        for f in sorted(data["findings"], key=rank):
            is_open = f["status"] in ("gap", "partial")
            w.writerow([safe(x) for x in (
                f["para"], f["_level"], f["_page"], f["requirement"], STATUS[f["status"]].split(" ", 1)[1],
                (f.get("severity") or "").title(), "; ".join(as_list(f.get("evidence"))), f.get("recommendation", ""),
                f.get("note", ""), f.get("owner") or (TBC if is_open else ""), f.get("target_date") or (TBC if is_open else ""),
                f.get("milestone") or (TBC if is_open else ""), f.get("evidence_needed", ""), f.get("reason", ""))])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("findings")
    ap.add_argument("--out", help="Markdown file (default: print it)")
    ap.add_argument("--csv", help="also write a CSV file")
    args = ap.parse_args()
    try:
        data = json.loads(Path(args.findings).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"error: cannot read {args.findings}: {e}", file=sys.stderr)
        return 2
    errors = check(data, lookup.load())
    if errors:
        print(f"{len(errors)} problem(s). Nothing was written.", file=sys.stderr)
        for e in errors:
            print(f"- {e}", file=sys.stderr)
        return 1
    text = render(data)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(text)
    if args.csv:
        write_csv(data, args.csv)
        print(f"Wrote {args.csv}", file=sys.stderr if not args.out else sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
