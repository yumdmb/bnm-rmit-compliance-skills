# RMiT Engineering Checklist

This checklist sums up the RMiT paragraphs that code, config, CI or architecture docs can show evidence for. It paraphrases the policy text. Before marking an item, read the exact wording in `references/` (see [references/INDEX.md](references/INDEX.md)).

Columns: **Para** is the RMiT paragraph. **S/G** says whether it's a mandatory standard or guidance. **Scope** says when it applies: `all`, `critical` (critical systems only), `digital` (customer-facing digital services), `cloud`, or `AI` (emerging technology). **Look for** suggests where to find evidence.

## A. SDLC and change management (§10.4–10.16)

| Para | S/G | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.5 | S | all | The SDLC covers requirements, design, build, test, deploy, change, maintenance and decommissioning, with security principles and segregation of duties built in (fn 16) | Contribution docs, PR templates, branch protection, design docs |
| 10.6 | S | all | When teams use DevOps or other rapid methods, the IT security compliance review and vulnerability discovery and testing are automated | SAST, DAST, dependency scans and secret scanning in CI (`.github/workflows`, `.gitlab-ci.yml`, Jenkinsfile) |
| 10.7 | S | all | Production is physically segregated from dev and test. On cloud, they don't share a virtual host | Separate env configs or accounts, IaC, no prod credentials in dev `.env` |
| 10.8 | S | all | Rigorous testing before deployment. Sensitive test data is authorised and protected from disclosure | Test suites, CI test gates, fixtures (real customer data or financial statements committed in sample data, tests or fixtures is a gap) |
| 10.9 | G | all | Testing scope may include unit, integration, UAT, app security, stress and load, regression, and negative tests | Test types present |
| 10.10 | S | critical | Changes to source code are reviewed for security and recognised coding practices before release | Required PR reviews, CODEOWNERS, review checklists |
| 10.11 | S | all | Changes are independently reviewed and approved. Rollback or contingency plans exist and are tested for material changes | Approval gates, deploy rollback scripts, migration downgrade paths |
| 10.12 | S | critical | When a vendor builds the system: change notice, secure-by-design practice, and source code that stays accessible | ❔ contracts. Code side: is the source in an FI-controlled repo? |
| 10.13 | S | critical | Decommissioning has minimal impact and tested contingency plans | Deprecation and migration plans |
| 10.14 | G | all | Automated tools for build, test, deploy, code scanning and version control | CI/CD, linters, scanners |
| 10.15 | G | all | Third-party software: SBOM, an open-source security policy, secure repo access, and vulnerability checks on OSS | SBOM generation (CycloneDX or SPDX), pinned lockfiles, Dependabot or Renovate |
| 10.16 | S | all | Shadow IT risk is controlled | Unapproved SaaS or APIs called from code (personal API keys, unvetted external endpoints) |

## B. Patching, EOL and cryptography (§10.17–10.23)

| Para | S/G | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.17 | S | all | No known vulnerabilities (CVE/NVD), outdated platforms or EOL tech. Exceptions need management approval, a risk assessment and an annual review | `npm audit`, `pip-audit` or `osv-scanner` results; EOL runtimes (Python, Node, MySQL versions), base images, pinned old majors |
| 10.18 | S | all | A patch framework with severity-based turnaround and compatibility testing before deployment | Dependency update policy, automated update PRs with CI |
| 10.20(a) | S | all | Industry-standard algorithms for encryption, MAC, hashing, signatures and RNG | No MD5 or SHA-1 for security, no ECB, no `Math.random`/`random` for secrets. Password hashing uses bcrypt, scrypt or argon2. TLS ≥ 1.2 |
| 10.20(b) | S | all | A secure key lifecycle: generate, distribute, renew, store, revoke, destroy | Secrets in a vault or KMS, not hard-coded. JWT signing-key rotation |
| 10.20(d) | S | all | The crypto inventory maps each algorithm to its system and the reason for it | Docs listing algorithms in use |
| 10.21(a) | S | all w/ customer data | The FI retains ownership and control of the encryption keys | Customer-managed keys vs. provider-managed keys |
| 10.22 | S | critical | Private and secret keys are stored and used in an HSM, TEE or equivalent, in line with risk | KMS/HSM usage vs. keys in env files |
| 10.23 | S | all | Public keys are held in CA-issued certificates | TLS certs from a CA, `verify=False` / `rejectUnauthorized:false` absent |

## C. Availability, backup and monitoring (§10.29–10.45)

| Para | S/G | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.29 | S | all | Capacity planned for peak and growth | Load tests, scaling config |
| 10.30 | S | all | Real-time monitoring of capacity and performance, with actionable alerts | Metrics, health checks, alerting config |
| 10.31 | S | digital | Early warning of degradation, failed-transaction detection, and stand-in processing (deadline 30 Sep 2027) | Error-rate metrics, fallbacks |
| 10.32 | S | critical, customer/counterparty-facing | High availability: ≤ 4 h cumulative unplanned downtime per rolling 12 months, ≤ 120 min per incident | HA deployment, replicas, failover |
| 10.37 / 10.40 | S | critical | No single point of failure in the network; confidentiality, integrity and availability of data in transit | Single-instance services, plaintext internal hops |
| 10.42 | S | all | Network device logs kept ≥ 3 years | ❔ infra |
| 10.44 | S | all | Backup and restore procedures, adequate copies, periodic restore tests | DB backup jobs, restore runbooks |
| 10.45 | S | critical | Tamper-proof (immutable) backups and an isolated recovery environment | Object lock or WORM, separate recovery account |

## D. Third parties and cloud (§10.46–10.52, App 8, App 10)

| Para | S/G | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.47 / App 8 | S | all | Due diligence on each third-party provider before and during use | Inventory every external service the code calls (LLM APIs, OCR, parsers, SaaS). ❔ due-diligence records |
| 10.48 | S | all | The SLA covers regulator access, secrecy, DR, uptime, exit and incident notification | ❔ contracts |
| 10.50 | S | cloud | A cloud risk assessment covering data location, multi-tenancy, lock-in, exit and the shared-responsibility split | Region config, data residency of external APIs |
| 10.51 / App 10 | G | cloud, critical | Apply Appendix 10 controls: architecture, IaC change management, backup, portability, exit, key management, access, DDoS, DLP, SOC | IaC, container hardening, image scanning |
| 10.52 | S | cloud | The FI keeps ownership and control of customer data and keys in the cloud | Which provider holds the data and keys. Whether prompts or documents sent to external AI APIs are retained or used for training |

## E. Access control and logging (§10.53–10.57)

| Para | S/G | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.53 | S | all | Identification, authentication and authorisation for all users | Auth middleware on every route, no unauthenticated endpoints that touch data |
| 10.54(a) | S | all | Deny by default | Default-deny route guards; new endpoints need explicit permission |
| 10.54(b) | S | all | Least privilege | RBAC roles and scopes, DB users without superuser rights, narrow service-account permissions |
| 10.54(c) | S | all | Time-bound access | Token or session expiry, access expiry for elevated roles |
| 10.54(d)(e) | S | all | Incompatible functions segregated; dual authorisation for defined activities | Maker-checker on approvals (for example, whoever submits a record can't approve it themselves) |
| 10.54(f) | S | all | Stronger authentication for remote and critical access; credentials unique to one user | No shared or generic accounts, no shared service passwords |
| 10.55 | S | critical | Phishing-resistant MFA (two or more factors) for user access | SSO or IdP with MFA. Password-only login (for example, plain LDAP bind) on a critical system is a gap |
| 10.56 | S | all | A user access matrix of roles, rights and approvers, reviewed periodically | Role definitions in code and a matching doc |
| 10.57 | S | all/critical | Access monitored, anomalies flagged, user activity in critical systems logged and kept ≥ 3 years | Audit log tables or events (who, what, when, from where), retention config, tamper resistance |

## F. Cybersecurity (§11, App 5)

| Para | S/G | Scope | Requirement | Look for |
|---|---|---|---|---|
| 11.3(b)(h) | S | all | Assets, data and interconnections identified and classified; automated asset inventory | Architecture or data-flow docs listing all services and integrations |
| 11.3(d) | S | all | Zero trust, defence in depth, micro-segmentation, security by design | Service-to-service auth, not trusting the internal network |
| 11.9 | S | all | Continuous monitoring by a SOC covering all critical systems | Logs shipped to a SIEM. ❔ SOC |
| App 5 A.1 | S | all | Network zones by threat profile, with firewalls and IPS | ❔ infra; IaC security groups |
| App 5 A.2 | S | all | Server-to-server external connections use PKI-based auth (or equivalent) and TLS or IPsec | mTLS or signed requests to external APIs; HTTPS only |
| App 5 A.3 | S | all | Remote server access from hardened devices over a secure tunnel, with MFA | ❔ infra |
| App 5 A.4(c) | S | all | WAF or web filtering | ❔ infra; WAF config in IaC |
| App 5 A.6 | S | all | DDoS protection | ❔ infra; rate limits |
| App 5 B.1 | S | all | PII and transaction data encrypted at rest | DB or disk encryption, encrypted object storage for uploaded files and parsed output |
| App 5 B.2–B.4 | S | all | DLP across data in use, in motion and at rest; data classification; third-party data access identified | Logs and LLM prompts free of PII, data-classification labels, a list of data sent to third parties |
| App 5 B.3 | S | all | Data securely removed from equipment and media | Deletion and retention jobs for uploads and temp files |
| App 5 B.5 | S | all | Guard against customer information breach (CIB), including scanning for accidental exposure | Customer data in repos, logs, sample data, error messages or public buckets |
| App 5 D.2–D.4 | S | all/critical | Quarterly vulnerability assessment; annual intelligence-led penetration test; a penetration test before launching new systems | ❔ reports |
| App 5 E.1(a) | S | all | A central API inventory | OpenAPI specs, route list |
| App 5 E.1(b) | S | all | APIs scale and resist DoS | Rate limits, pagination, request and upload size limits, timeouts |
| App 5 E.1(c) | S | all | Secure coding: vetted third-party libraries, input validation, robust error handling, security headers | Pydantic or zod validation, no stack traces or internal details in responses, CSP/HSTS/X-Content-Type-Options, CORS not `*` with credentials |
| App 5 E.1(d) | S | all | Strong encryption and key management | TLS, secret storage |
| App 5 E.1(e) | S | all | Anti-brute-force: rate limiting and account lockout | Login throttling, lockout |
| App 5 E.1(f)(g) | S/G | all | Authentication and authorisation in line with risk; consider an API gateway | Per-endpoint authz checks (watch for IDOR), gateway |
| App 5 E.1(h) | S | all | Periodic API security testing: penetration tests, SAST and DAST | CI scanners |
| App 5 E.1(i) | S | all | API monitoring for usage and suspicious activity | Request logging and metrics |
| App 5 E.1(j) | S | all | Tokens and API keys can be revoked on compromise | Token revocation or denylist, short-lived JWTs, key rotation |

## G. Digital services (§12, App 3, App 4): customer-facing only

For internal staff tools, mark these N/A or apply them by analogy (for example, App 3 1(e) and 1(h) are good practice for any login).

| Para | S/G | Requirement | Look for |
|---|---|---|---|
| App 3 1(b)(c) | S | Latest TLS; confidential data encrypted before transmission | TLS config |
| App 3 1(e) | S | Secure user and session handling | HttpOnly, Secure and SameSite cookies; session rotation on login; idle and absolute timeouts; logout invalidates the session |
| App 3 1(f) | S | Digital service logs kept ≥ 3 years | Log retention |
| App 3 1(h) | S | Resilience against brute force | Rate limiting, lockout, CAPTCHA |
| App 3 4–7 | S | MFA for financial and high-risk transactions; transaction-bound OTP of at least 6 digits (5.2), generated on the device | Auth flows |
| App 4 2(b) | S | Mobile apps don't store PINs or passwords | Mobile code |

## H. Emerging technology / AI (App 9). Applies wherever LLMs or ML are used (document parsing, extraction, AI drafting, chatbots)

| Para | S/G | Requirement | Look for |
|---|---|---|---|
| App 9 1(a) | S | Risk assessment covers fairness, ethics, legal liability and impact on vulnerable customers | ❔ model risk assessment; bias or quality evaluations in repo |
| App 9 1(b) | S | Acceptance criteria and accountability for adopting the technology | ❔ governance docs |
| App 9 2(a) | S | Tested to meet service quality, resiliency and security objectives before production | Eval suites, accuracy benchmarks on extraction or spreading, prompt-injection tests |
| App 9 2(c) | S | Able to suspend the AI feature during extreme events such as adversarial attacks | Feature flag or kill switch for AI or LLM paths; manual fallback |
| App 9 2(d) | S | Regular monitoring of quality, security and compliance | Logged model outputs, drift and quality metrics, human review rates |
| App 9 2(e) | S | Users are told that emerging technology is in use and what the risks are | UI labels marking AI-generated content and disclaimers |

## I. Usually not verifiable from code (list them as evidence the team needs)

- Governance and board oversight (§8), TRMF and CISO (§9), project risk reporting (10.1–10.3)
- Data centre resilience (10.24–10.28), network blueprint (10.41)
- Cyber risk framework, red team every 3 years (11.6), SOC 24x7 (App 5 C), CIRP and annual cyber drill (11.13–11.16), incident reporting to BNM (11.18)
- Technology audits (§13), external party assurance (§14), awareness training (§15)
- BNM notification or consultation before launching technology services, cloud or emerging tech (§16–17, App 6–7)
- Fraud detection standards (App 11) and the NCII Code of Practice (App 12), if the institution is a designated NCII entity
