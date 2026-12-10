---
name: rmit-compliance
description: Check code, a diff, a feature, an architecture or a design doc against Bank Negara Malaysia's Risk Management in Technology (RMiT) policy document (BNM/RH/PD 028-98, issued 25 Sep 2026). Use when the user asks whether something "follows RMiT", "meets BNM guidelines", is "RMiT compliant", or wants an RMiT gap analysis, checklist or review for any system.
---

# RMiT Compliance Check

Assess a target against BNM's RMiT policy document and report, paragraph by paragraph, what is met, what is a gap, and what can't be judged from the material at hand. The full text is split under `references/`. The paragraphs that code and config can show are distilled in [CHECKLIST.md](CHECKLIST.md).

This is an engineering self-check. It doesn't certify compliance or replace the bank's risk, compliance or audit functions. Say so once in the report.

## Key terms

- **S** paragraphs are mandatory standards; breaching one can bring enforcement action (1.3). **G** paragraphs are guidance. Always label which one applies.
- **Critical system** (5.2): an application whose failure could significantly impair services to customers or counterparties, operations, financial position, reputation or regulatory compliance. Many controls apply only to critical systems (10.10, 10.32, 10.55 and others). Decide this classification first.
- **Digital services** (5.2): payment, banking, insurance and similar services delivered to *customers* over electronic channels. Internal staff tools usually aren't digital services, so §12 and Appendices 3–4 then apply only by analogy.
- **Customer and counterparty information**: any information about a customer's or counterparty's affairs or account. Statements, account records and credit assessments about customers count.

## Workflow

### 1. Fix the scope

Work out what is under review: a diff or branch, one repo, a feature, a whole multi-repo system, or a document. If the user gave nothing specific, default to the current repo's uncommitted diff plus the branch diff against its main development branch (check `AGENTS.md`, `CLAUDE.md` or the repo default branch). Ask only when the target truly can't be inferred.

### 2. Profile the system

Record these facts, each with its evidence or marked as assumed:

1. Is it a critical system? If you can't tell, assume it is and say so.
2. Is it customer-facing (a digital service) or internal?
3. What data does it handle: customer or counterparty information, PII, credentials, keys?
4. Where is it hosted (on-premises, public cloud, which provider), and which third parties and APIs does it call, such as LLM vendors, OCR or doc parsers?
5. Does it use emerging technology (AI/LLM, ML models)? If so, Appendix 9 applies.
6. Who builds it (in-house or a vendor), and how is it deployed (CI/CD, manual)?

The profile decides which checklist sections apply. Mark the rest N/A, with a reason.

### 3. Collect evidence

Go through each applicable item in [CHECKLIST.md](CHECKLIST.md). For each one, search the code, config, IaC, CI pipelines, Dockerfiles, dependency manifests, `.env.example` files and docs.

- Cite evidence as `path:line`. Only a concrete artifact counts as evidence, never an intention.
- Before marking an item, read the verbatim paragraph in `references/`, so the report quotes BNM's wording and not the checklist's summary. [references/INDEX.md](references/INDEX.md) says which file holds which paragraph.
- Many RMiT obligations are organisational: board oversight, SOC, red teaming, contracts, cyber drills. Code can't show these. Mark them **Not verifiable from code** and list what evidence the team would need (a policy, a contract clause, a report). Don't call them gaps.
- Don't run target code, probe deployed endpoints or touch real credentials. Use the `security-audit` skill for deep vulnerability hunting; this skill maps controls.

### 4. Assign a status to each item

| Status | Meaning |
|---|---|
| ✅ Met | Concrete evidence satisfies the paragraph |
| 🟡 Partial | Some evidence, but a sub-requirement is missing or weak |
| ❌ Gap | The target clearly doesn't meet it, or contradicts it |
| ❔ Not verifiable from code | Organisational or infra control outside the repo; list the evidence needed |
| ➖ N/A | Doesn't apply to this system profile (give the reason) |

Severity of a gap: an **S** paragraph on a critical system that touches customer data is **High**. Other **S** gaps are **Medium**. **G** gaps are **Low**, framed as recommendations.

### 5. Report

Write the report in the chat, or to a file if the user asks. Use this structure:

1. **Scope and system profile.** What was reviewed, at which commit or branch, and the step 2 answers with their assumptions.
2. **Summary.** Counts per status, then the top gaps by severity.
3. **Findings table.** `Para | S/G | Requirement (short) | Status | Evidence | Recommendation`. Put High gaps first.
4. **Not verifiable from code.** A grouped list of the evidence the team should gather for auditors.
5. **Notes.** A short statement that this is a self-check, not a compliance attestation.

Keep recommendations concrete and small: the file to change and the control to add. Tie each one to its paragraph number.

## Updating the policy text

The source is BNM's PDF (https://www.bnm.gov.my/media/zkjpfwdh/pd-rmit-sep26.pdf), converted to text. When BNM issues a new version, convert the new PDF, re-split it into `references/` (the line ranges are in `references/INDEX.md`), and update CHECKLIST.md wherever paragraph numbers or wording changed. A separate copy of this skill for Claude Code lives in `.claude/skills/rmit-compliance/` in the same repository. Apply the same changes there.
