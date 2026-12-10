# BNM RMiT Compliance Skills

An agent skill that checks code, diffs, features, architectures and design docs against Bank Negara Malaysia's **Risk Management in Technology (RMiT)** policy document (BNM/RH/PD 028-98, issued 25 September 2026).

The skill maps what it reviews to RMiT paragraphs and gives each one a status: met, partial, gap, not verifiable from code, or N/A. Every finding cites evidence as `file:line`, and gaps are ranked by severity.

> This is an engineering self-check, not legal advice or a compliance attestation. Your institution's risk, compliance and audit functions decide whether you comply.

## Source

- Announcement: [Revised Policy Document on Risk Management in Technology (RMiT)](https://www.bnm.gov.my/news-publications/all-news/revised-policy-document-on-risk-management-in-technology-rmit/)
- Policy document (PDF): [pd-rmit-sep26.pdf](https://www.bnm.gov.my/media/zkjpfwdh/pd-rmit-sep26.pdf)

The `references/` folders hold the text of that PDF, split by section, so the agent can quote exact paragraphs. The official PDF from BNM is the authoritative version.

## Layout

```
.agents/skills/rmit-compliance/   # for agents that read .agents/skills (Codex and others)
  SKILL.md
  CHECKLIST.md
  agents/openai.yaml
  references/
.claude/skills/rmit-compliance/   # for Claude Code
  SKILL.md
  CHECKLIST.md
  references/
```

The two copies are almost the same. The Claude copy points to Claude Code's built-in `/security-review` for deep vulnerability hunting. The `.agents` copy points to a `security-audit` skill and adds `agents/openai.yaml` metadata.

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow: set the scope, profile the system (critical? customer-facing? cloud? AI?), collect evidence, assign statuses, write the report |
| `CHECKLIST.md` | About 70 RMiT paragraphs that code, config and CI can show evidence for (SDLC, patching/EOL, cryptography, availability, third parties/cloud, access control/logging, Appendix 5 cybersecurity and API security, Appendix 3 digital services, Appendix 9 emerging tech/AI), plus a list of organisational controls that code can't show |
| `references/INDEX.md` | Maps each paragraph range to its reference file |
| `references/*.md` | The policy text, split by section |

## Install

**Claude Code**: copy the skill into your project or your user skills folder:

```sh
cp -R .claude/skills/rmit-compliance <your-project>/.claude/skills/
# or, for every project:
cp -R .claude/skills/rmit-compliance ~/.claude/skills/
```

**Other agents**: copy `.agents/skills/rmit-compliance` into your project's `.agents/skills/`.

## Usage

Ask in plain language, for example:

- "Check this branch against RMiT."
- "Is our login flow RMiT compliant?"
- "Do an RMiT gap analysis of the API service."

In Claude Code you can also run `/rmit-compliance`.

## Updating for a new RMiT version

1. Convert the new PDF to text (for example, `pdftotext -layout pd-rmit.pdf`).
2. Re-split it into `references/` using the section line ranges, and update `references/INDEX.md`.
3. Update `CHECKLIST.md` wherever paragraph numbers or wording changed.
4. Apply the same changes to both the `.agents` and `.claude` copies.
