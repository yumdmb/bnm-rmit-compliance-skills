# BNM RMiT Compliance Skills

An agent skill that checks code, diffs, features, architectures and design docs against Bank Negara Malaysia's **Risk Management in Technology (RMiT)** policy document (BNM/RH/PD 028-98, issued 25 September 2026).

It maps what it reviews to RMiT paragraphs and marks each one met, partial, gap, not verifiable, or N/A. Every finding cites evidence, usually as `file:line`, and gaps are ranked by severity.

> This is an engineering self-check, not legal advice or a compliance attestation. Your institution's risk, compliance and audit functions decide whether you comply.

## Usage

Ask in plain language:

- "Check this branch against RMiT." (checks only what the change touches)
- "Do an RMiT gap analysis of the API service." (full report with an action plan)
- "Review this design doc against RMiT."
- "What does RMiT say about encryption keys?"

In Claude Code you can also run `/rmit-compliance`. The skill looks in the repo first, then asks up to four questions about what it can't find, such as the type of institution and whether the system is critical.

## Install

**Claude Code**: copy the skill into your project or your user skills folder:

```sh
cp -R .claude/skills/rmit-compliance <your-project>/.claude/skills/
# or, for every project:
cp -R .claude/skills/rmit-compliance ~/.claude/skills/
```

**Other agents**: copy `.agents/skills/rmit-compliance` into your project's `.agents/skills/`.

The scripts need Python 3.9 or later and no packages. Without Python, the skill still works by reading the files directly.

## What's inside

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow: scope, profile, questions, evidence, status, severity, report |
| `CHECKLIST.md` | The paragraphs to check, which rows a diff triggers, BNM notification triggers, deadlines and exemptions |
| `references/` | The policy text, one heading per paragraph, with PDF page numbers |
| `scripts/lookup.py` | Prints the exact text of a paragraph, or searches the policy |
| `scripts/collect_evidence.py` | Read-only scan for places to look. No network, runs no target code, hides secret values |
| `scripts/render_report.py` | Checks the findings, counts them, and writes Markdown and CSV |
| `assets/findings.example.json` | The findings format |

S (standard) and G (guidance) are BNM's labels, and BNM prints them in the main body only. For the appendices the skill uses its own reading, marked `S*`, `G*` and `M*`. `CHECKLIST.md` explains why.

## Source

- Announcement: [Revised Policy Document on Risk Management in Technology (RMiT)](https://www.bnm.gov.my/news-publications/all-news/revised-policy-document-on-risk-management-in-technology-rmit/)
- Policy document (PDF): [pd-rmit-sep26.pdf](https://www.bnm.gov.my/media/zkjpfwdh/pd-rmit-sep26.pdf)

The official PDF from BNM is the authoritative version.

## Changing the skill

`.claude/skills/rmit-compliance` is the source. Edit it there, then:

```sh
python3 tools/sync.py                    # update the .agents copy
python3 -m unittest discover tests       # tests, including tools/validate.py
```

`tools/validate.py` checks paragraph numbers, levels, list markers, footnotes, links and coverage of §8–18.

`evals/evals.json` holds prompts for the sample projects in `evals/fixtures/`, with the findings a good answer should and shouldn't contain. Run them with an agent after a change to the workflow or checklist. The secrets and personal data in the fixtures are fake and planted on purpose.

## Updating for a new RMiT version

1. Rebuild the policy text. This works on Windows, Linux and Mac, and it is the only step that needs a package (`pdfplumber`):

   ```sh
   python3 -m pip install -r tools/requirements.txt
   python3 tools/build_references.py pd-rmit.pdf .claude/skills/rmit-compliance/references
   ```

2. If sections or appendices moved, update the tables at the top of `tools/build_references.py` first.
3. Run `python3 tools/validate.py` and fix what it reports. It names checklist rows that no longer match.
4. Update the dates, exemptions, triggers and paraphrased wording in `CHECKLIST.md`, and the document number and date in `SKILL.md`, `scripts/render_report.py`, `tools/build_references.py`, `references/INDEX.md` and this file.
5. Run `tools/sync.py` and the tests.
