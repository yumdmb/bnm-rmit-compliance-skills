# Reference index

These files hold the text of BNM's PDF `pd-rmit-sep26.pdf` (RMiT, BNM/RH/PD 028-98, issued 25 Sep 2026), rebuilt from the page layout so that each label, number and list marker sits next to its own text. Page banners are dropped. The BNM PDF is the authoritative version. Page numbers in the headings point to it.

Look up a paragraph with the script, so you don't load a whole file:

```sh
python3 scripts/lookup.py 10.54 "App 5 E.1"     # one or more paragraphs
python3 scripts/lookup.py 10.53-10.57           # a range
python3 scripts/lookup.py --search "encryption key"
```

Without Python, grep for the heading: `grep -n -A 25 "^#### 10.54 " references/*.md`.

| File | Paragraph IDs | Contents |
|---|---|---|
| `00-part-a-overview.md` | 1.1–7.1 | Introduction, applicability (**2.2 exemptions**), effective date, **definitions (5.2)**, related documents |
| `08-09-governance-and-risk.md` | 8.1–9.5 | Board, senior management, TRMF, CISO |
| `10-technology-operations.md` | 10.1–10.57 | Projects, **SDLC (10.4–10.16)**, **patch/EOL (10.17–10.19)**, **cryptography (10.20–10.23)**, data centre, **service availability (10.29–10.35)**, network, backup, third parties, cloud (10.50–10.52), **access control (10.53–10.57)** |
| `11-cybersecurity.md` | 11.1–11.20 | Cyber resilience framework, red team, SOC, incident response, drills, reporting |
| `12-15-digital-audit-awareness.md` | 12.1–15.3 | Digital services and fraud, audits, external assurance, awareness |
| `part-c-regulatory-process.md` | 16.1–18.2 | Notification, cloud and emerging technology consultation, **gap analysis (18.1)** |
| `app01-04-media-sst-digital-mobile.md` | App 1 1–App 4 3 | Removable media, self-service terminals (`App 2 Cash 1`, `App 2 NonCash 1`), **digital services (App 3)**, mobile (App 4) |
| `app05-cybersecurity-controls.md` | App 5 A.1–E.1 | A network, B data security and DLP, C SOC, D VAPT, **E API security** |
| `app06-08-notification-thirdparty.md` | App 6 1–App 8 3 | Simplified notification criteria, risk assessment report and assurance, third-party risks |
| `app09-emerging-tech.md` | App 9 1–2 | Emerging technology, such as AI |
| `app10-cloud.md` | App 10 A.1–B.14 | A cloud governance, B cloud design and control |
| `app11-fraud-detection.md` | App 11 1–8 | Fraud detection standards |
| `app12-ncii-code-of-practice.md` | App 12 1.1–21.2.x | NCII Code of Practice (designated NCII entities only) |

**Labels.** `[S]` and `[G]` are printed by BNM in the main body only. The appendices carry no labels; [CHECKLIST.md](../CHECKLIST.md) explains how this skill treats them.
