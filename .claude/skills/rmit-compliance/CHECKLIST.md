# RMiT Engineering Checklist

The RMiT paragraphs that code, config, CI or architecture docs can show evidence for. Rows are paraphrased. Before you mark an item, read the exact wording with `python3 scripts/lookup.py <Para>`.

## How to read it

**Level**

| Level | Meaning |
|---|---|
| `S` | Standard, printed by BNM. Mandatory. |
| `G` | Guidance, printed by BNM. |
| `S*` | Appendix paragraph with no printed label. Treated as mandatory because an S paragraph points to it: App 1 (10.44), App 3, 4 and 11 (12.1, 12.4), App 5 (11.5), App 8 (10.47), App 12 (11.4). |
| `G*` | Appendix 10. Treated as guidance because 10.51 is G. Departures need an explanation, and BNM can direct an institution to follow it (17.4). |
| `M*` | Appendix 9. Its text says "must", but its title and 17.4 call it guidance. Report it as "must, in appendix guidance" and let the compliance team decide its force. |

`S*`, `G*` and `M*` are this skill's reading, not BNM's labels. Say so in the report.

**Scope**: `all`; `critical` (critical systems); `digital` (customer-facing digital services); `mobile`; `cloud`; `ai` (emerging technology); `ncii` (designated NCII entities).

**❔** means the code usually can't show it. Ask for the evidence named.

## Which rows to use for a diff

In a diff review, check only the rows the change touches, plus section K. Don't report untouched rows.

| The diff changes | Check |
|---|---|
| Any code | 10.8, 10.10, App 5 E.1(c), App 5 B.5 |
| Routes, controllers, API specs | E, App 5 E.1, App 3 if digital |
| Login, sessions, roles, tokens | E, 10.20, App 5 E.1, App 3 1–7 if digital |
| Dependencies, lockfiles, base images | 10.15, 10.17, 10.18, App 10 B.3 |
| CI/CD | 10.6, 10.7, 10.11, 10.14, App 10 B.2 |
| IaC, network, cloud config | C, D, App 5 A, App 10 B |
| Crypto, secrets, certificates | 10.20–10.23, App 10 B.8 |
| Database schema, storage, retention | 10.44, 10.57, App 5 B |
| Logging, monitoring | 10.30, 10.31, 10.57, App 5 E.1(i), and personal data in logs (App 5 B.2) |
| A new external service or SDK | 10.16, 10.47, 10.52, App 5 A.2, App 5 B.4, App 8 |
| AI, LLM or ML code | H, 10.47, 10.52 |
| Payments, transfers, beneficiaries, limits | G, App 3 4–8, App 11 |
| Mobile app | App 4 |
| SMS, email or push messages | 12.5, App 3 3–6 |

## A. Architecture, SDLC and change management

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.4 | S | all | An architecture framework that covers systems, connections, dependencies, security controls and single points of failure | Architecture docs, diagrams, ADRs |
| 10.5 | S | all | A secure SDLC from requirements to decommissioning, with segregation of duties (fn 16) | Contribution docs, PR templates, branch protection, design docs |
| 10.6 | S | all | With DevOps or other rapid methods, the security compliance review and vulnerability testing are automated | SAST, DAST, dependency and secret scanning in CI |
| 10.7 | S | all | Production is physically segregated from dev and test. On cloud, they don't share a virtual host | Separate accounts or clusters in IaC, no production credentials in dev config |
| 10.8 | S | all | Rigorous testing before deployment. Sensitive test data is authorised and protected | Test suites, CI gates. Real customer data in fixtures is a gap |
| 10.9 | G | all | Testing may include unit, integration, UAT, security, load, regression, exception and negative tests | Test types present |
| 10.10 | S | critical | Source code changes are reviewed for security before release | Required reviews, CODEOWNERS |
| 10.11 | S | all | Changes are independently reviewed and approved. Contingency plans for material changes exist and are tested | Approval gates, rollback scripts, down-migrations |
| 10.12 | S | critical | Contracts with an external developer require change notice, secure-by-design practice and accessible source code | ❔ contract. Is the source in a repo the institution controls? |
| 10.13 | S | critical | Decommissioning has little customer impact and a tested contingency plan | Deprecation and migration plans |
| 10.14 | G | all | Automated tools for development, testing, deployment, code scanning and version control | CI/CD, linters, scanners |
| 10.15 | G | all | Third-party software: SBOM, open-source policy, secure repository access, vulnerability checks | CycloneDX or SPDX output, lockfiles, Dependabot or Renovate |
| 10.16 | S | all | Shadow IT is identified and reduced | Unapproved SaaS or APIs, personal API keys |

## B. Patching, end-of-life and cryptography

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.17 | S | all | No known vulnerabilities, outdated platforms or EOL technology. A hardening baseline is kept. Continued use of unsupported technology needs management approval, a risk assessment, a phase-out date and a review at least yearly | Runtime, database and base image versions, existing scan reports, exception records |
| 10.18 | S | all | A patch and EOL framework with turnaround times by severity, compatibility testing and tracking | Update policy, automated update PRs with CI |
| 10.19 | S | all | A plan for technology changes that weaken controls, such as quantum computing (fn 21) | ❔ migration roadmap. Is the crypto easy to replace? |
| 10.20(a) | S | all | Industry-standard encryption, MAC, hashing, signatures and random numbers | No MD5 or SHA-1 for security, no ECB, no `Math.random` or `random` for secrets, password hashing with argon2, scrypt or bcrypt |
| 10.20(b) | S | all | A secure key lifecycle, from generation to destruction | Secrets in a vault or KMS, not in code. Key rotation |
| 10.20(c) | S | critical, external or transactional customer apps | Algorithms and protocols in use are reviewed at least yearly | ❔ review record. Date of the crypto inventory |
| 10.20(d) | S | all | The IT asset inventory lists crypto tools and algorithms, why each is used and for which system | Crypto inventory or docs |
| 10.20(e) | S | all | A tested recovery plan for a compromised key | Key regeneration runbook. Can keys rotate without a rebuild? |
| 10.21(a) | S | critical, or holds customer data | The institution (or an independent custodian) owns and controls the encryption keys | Customer-managed or provider-managed keys |
| 10.22 | S | all, by risk | Secret and private keys are stored and used in an HSM, TEE or similar, in line with the level of risk. Protocols follow recognised international standards | KMS or HSM use, or keys in env files |
| 10.23 | S | all, by risk | Public keys are held in certificates issued by a CA | CA-issued certificates. No `verify=False` or `rejectUnauthorized: false` |

## C. Availability, network and backup

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.29 | S | all | Capacity is planned for peaks, growth and architecture changes | Load tests, scaling config |
| 10.30 | S | all | Real-time monitoring of capacity and performance, with actionable alerts | Metrics, health checks, alert rules |
| 10.31(a) | S | key digital services | **By 30 Sep 2027:** detect failed transactions, measure availability, count affected customers and transactions, and escalate to senior management at once when 5% or more are affected | Error-rate and transaction metrics, an alert at 5% |
| 10.31(b) | S | key digital services | Regular reviews of dependencies that could take down several services at once | Dependency map, shared single instances |
| 10.31(c) | S | key digital services | **By 30 Sep 2027:** stand-in processing during disruptions | Fallback processing paths, documented limits |
| 10.32 | S | critical, serving customers or counterparties | High availability: at most 4 hours of unplanned downtime in a rolling 12 months, and 120 minutes per incident | Replicas, failover, RTO in docs. ❔ uptime record |
| 10.34 | S | critical | Critical infrastructure isn't over-exposed to one technology risk | Single provider, region or stack |
| 10.35(d) | S | digital | Customers can easily check whether services are available | Status page or endpoint |
| 10.35(e) | S | digital | **From 15 Oct 2027:** availability is published every quarter, within 15 calendar days of quarter-end | Can uptime data be exported? ❔ publication |
| 10.37 | S | critical | No single point of failure in network services | Single load balancer, NAT or zone |
| 10.39 | S | all | Real-time bandwidth monitoring | ❔ infrastructure, or network metrics |
| 10.40 | S | critical | Network services protect confidentiality, integrity and availability | Plaintext internal traffic |
| 10.41 | S | all | A network blueprint of all internal and external interfaces and segments | Network diagram, IaC |
| 10.42 | S | all | Network device logs kept for at least 3 years | Flow-log retention in IaC, or ❔ |
| 10.43 | S | all | A compromise in one group entity can't spread to others | Shared accounts, networks or tenants across entities |
| 10.44 | S | all | Backup and restore procedures, enough copies, periodic restore tests | Backup jobs, restore runbook, test record |
| 10.45 | S | critical banking and payment services | Tamper-proof backups and an isolated recovery environment | Object lock or WORM, a separate recovery account |
| App 1 1 | S* | removable media | Sensitive data on removable media is encrypted | Export jobs that write to media |

## D. Third parties and cloud

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.47 | S | all | Due diligence before and during each engagement, covering the App 8 risks | List every external service the code calls. ❔ due-diligence records |
| 10.48 | S | all | The SLA covers regulator access, subcontracting, secrecy, recovery, uptime, exit and incident notification | ❔ contracts |
| 10.49 | S | all | A roadmap for continuous monitoring of each provider's security posture | ❔ roadmap |
| App 8 2 | S* | all | Providers handle data securely, with at least logical separation from other clients | Tenant and data-sharing settings |
| App 8 3 | S* | all | Supply chain risks: open-source vetting, subcontractors, concentration and geopolitical risk | Dependency review, provider regions |
| 10.50 | S | cloud | A risk assessment before cloud adoption: location, multi-tenancy, lock-in, exit, shared responsibility | Region config. ❔ assessment |
| 10.51 | G | cloud, critical | Consider the App 10 controls, or be ready to show the alternatives are as effective | App 10 rows below |
| 10.52 | S | cloud | The institution keeps ownership, control and management of its data and keys | Who holds data and keys. Do external AI APIs keep or train on the data sent? |
| App 10 B.1 | G* | cloud, critical | Zero trust, segmentation, encrypted migration. APIs are resilient, monitored and retired when unused | Network policies, API inventory |
| App 10 B.2 | G* | cloud, critical | Secure CI/CD and IaC: scanned templates, signed images, controlled template access, immutable infrastructure | IaC scanning, image signing, pipeline permissions |
| App 10 B.3 | G* | cloud, critical (IaaS, PaaS) | Images are current, trusted, scanned, hardened and least-privilege | Dockerfile `USER`, pinned base, registry, image scan |
| App 10 B.4 | G* | cloud, critical | Provider releases are assessed. Critical changes also reach recovery sites | Multi-region deployment steps |
| App 10 B.5 | G* | cloud, critical | Backups cover cloud, VMs and containers, and recovery is tested before go-live | Snapshot policy, zone and region redundancy |
| App 10 B.6 | G* | cloud, critical | Portability: standard protocols and formats | Heavy use of proprietary services |
| App 10 B.7 | G* | cloud, critical | A documented and tested exit strategy | Exit plan, data export path |
| App 10 B.8 | G* | cloud, critical | Encryption, centralised key management, and keys independent of the provider where feasible | KMS, CMK, BYOK or HYOK config |
| App 10 B.9 | G* | cloud, critical | Strong control of the management plane: least privilege, MFA, monitored privileged use | IAM policies, wildcard permissions, federation |
| App 10 B.10 | G* | cloud, critical | Integrated monitoring across the cloud supply chain | Cloud audit logs enabled and shipped |
| App 10 B.11 | G* | cloud, critical | DDoS protection without a single point of failure | WAF or shield config |
| App 10 B.12 | G* | cloud, critical | DLP and digital rights management for data in the cloud | Public buckets, sharing settings |
| App 10 B.13 | G* | cloud, critical | The SOC covers cloud, and logs are available for forensics | Log export and retention |

## E. Access control and logging

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 10.53 | S | all | Identification, authentication and authorisation for all users | Auth on every route that touches data |
| 10.54(a) | S | all | Deny by default | Default-deny guards. New endpoints need explicit permission |
| 10.54(b) | S | all | Least privilege | Scoped roles, no superuser database accounts, narrow service accounts |
| 10.54(c) | S | all | Time-bound access, based on the nature of the work | Expiry on elevated access. Session expiry alone is weak evidence |
| 10.54(d) | S | all | Incompatible functions are segregated | Can one role change, approve and deploy, or switch off security controls? |
| 10.54(e) | S | all | Criteria for activities that need dual authorisation | Maker-checker. The submitter can't approve |
| 10.54(f) | S | all | Stronger authentication for critical and remote access, verified identity, one credential per person | No shared or generic accounts |
| 10.55 | S | critical | MFA that resists social engineering for user access | Passkeys, security keys or number matching through an IdP. Password-only login is a gap |
| 10.56 | S | all | A user access matrix with approvers, reviewed periodically | Roles in code match the document |
| 10.57(a) | S | all | Access controls are managed and monitored, and anomalies are flagged | Alerts on failed logins and privilege changes |
| 10.57(c) | S | critical | User activity is logged, reviewed and kept for at least 3 years | Audit events (who, what, when, where), retention setting, tamper resistance |

## F. Cybersecurity

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 11.3 | S | all | The cyber resilience framework covers asset classification, zero trust, defence in depth, detection and a central automated asset inventory | Data-flow docs, service-to-service auth, asset inventory |
| 11.9 | S | all | Continuous monitoring by a SOC that covers all critical systems | Logs shipped to a SIEM. ❔ SOC |
| App 5 A.1 | S* | all | Network zones by threat profile, with firewalls and IPS | Security groups, network policies |
| App 5 A.2 | S* | all | External server-to-server links use PKI-based (or equivalent) authentication and TLS or IPSec | mTLS or signed requests, HTTPS only |
| App 5 A.3 | S* | all | Remote server access from hardened devices, over a tunnel, with a gateway and MFA | Open SSH or RDP in IaC, bastion |
| App 5 A.4 | S* | all | HA firewalls, IPS, WAF and mail filtering, endpoint protection, full disk encryption, packet capture | WAF and disk encryption in IaC. ❔ the rest |
| App 5 A.5 | S* | all | NTP is synchronised and protected from tampering | Time source config |
| App 5 A.6 | S* | all | DDoS mitigation and geolocation controls | DDoS service, geo rules, rate limits |
| App 5 B.1 | S* | all | PII and transaction data are encrypted at rest | Database, disk and object storage encryption |
| App 5 B.2 | S* | all | DLP for data in use, in motion and at rest | Personal data in logs, prompts, analytics or exports |
| App 5 B.3 | S* | all | Data is securely removed from equipment, mobile devices and media | Deletion jobs for uploads and temp files |
| App 5 B.4 | S* | all | Data is discovered, classified and owned. Third-party access is identified | Classification labels, list of data sent out |
| App 5 B.5 | S* | all | Safeguards against customer information breach, including scans for accidental exposure | Customer data in repos, logs, errors, samples or public buckets |
| App 5 D.2 | S* | critical | Vulnerability assessment every quarter | ❔ reports |
| App 5 D.3 | S* | critical, digital | Intelligence-led penetration test every year | ❔ reports |
| App 5 D.4 | S* | new systems | Penetration test before a new system launches | ❔ report. Release checklist |
| App 5 E.1(a) | S* | all | A central API inventory | OpenAPI specs, route list |
| App 5 E.1(b) | S* | all | APIs scale and resist denial of service | Pagination, size limits, timeouts |
| App 5 E.1(c) | S* | all | Secure coding: vetted libraries, error handling, input validation, security headers | Schema validation, no stack traces in responses, CSP, HSTS, strict CORS |
| App 5 E.1(d) | S* | all | Strong encryption and key management for APIs | TLS, secret storage |
| App 5 E.1(e) | S* | all | Protection against brute force | Rate limiting, lockout |
| App 5 E.1(f) | S* | all | Authorisation and authentication that match the risk | Object-level checks (IDOR) on each endpoint |
| App 5 E.1(g) | S* | all | An API gateway has been considered | Gateway config, or a recorded decision |
| App 5 E.1(h) | S* | all | Periodic API security tests, static and dynamic | CI scanners. ❔ penetration test |
| App 5 E.1(i) | S* | all | APIs are monitored for use and suspicious activity | Request metrics, alerts |
| App 5 E.1(j) | S* | all | Access tokens and API keys can be revoked | Denylist, short-lived tokens, key rotation |

## G. Digital services, mobile and fraud (customer-facing)

Internal staff tools: mark these N/A. You may still suggest App 3 1(e) and 1(h) as good practice. If a control is missing, 12.2 requires a documented equivalent and makes the institution liable for resulting fraud.

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| 12.1 | S | digital | Minimum controls for each delivery channel (App 2, 3, 4, 11) | Rows below |
| 12.5 | S | digital | Safe customer communication. SMS messages carry no clickable links (fn 37) | URLs in SMS templates |
| 12.6 | S | digital, payment cards | Customers can switch card-not-present and overseas use on and off | Card control settings |
| 12.8 | S | digital | A secure self-service kill switch, and timely restoration of access | Freeze-account feature |
| 12.9 | S | digital | After a compromise: watch and notify affected customers, revoke and reissue credentials | Bulk revoke tooling, notification path |
| App 3 1(a) | S* | digital | Registration needs robust authentication and verification | Enrolment flow |
| App 3 1(b) | S* | digital | Secure channels "such as the latest version" of TLS | TLS 1.3 enabled. TLS 1.2 only: Partial |
| App 3 1(c) | S* | digital | Client and host encrypt confidential data before sending it | Application-layer encryption of sensitive fields |
| App 3 1(d) | S* | digital | Strong mutual authentication between device and server | Certificate pinning, device keys, EV certificate |
| App 3 1(e) | S* | digital | Secure user and session handling | HttpOnly, Secure and SameSite cookies, rotation at login, timeouts, logout |
| App 3 1(f) | S* | digital | Digital service logs kept for at least 3 years | Retention setting |
| App 3 1(g) | S* | digital | Customers can recognise the genuine site, for example with an image or phrase | Pre-login phrase or similar |
| App 3 1(h) | S* | digital | Resistance to brute force | Throttling, lockout |
| App 3 1(i) | S* | digital, transfers | A low default transfer limit for new customers, changed only through secure channels | Default limits, step-up to change |
| App 3 1(j) | S* | digital | Verification and a cooling-off period for first enrolment, new devices and limit increases | Cooling-off logic |
| App 3 2 | S* | digital | Identity proofing is secure, accurate and follows recognised standards | eKYC or biometric provider, liveness |
| App 3 3 | S* | digital | One bound device by default, alerts for new devices or changed details, verified number changes | Device binding, alert events |
| App 3 4 | S* | digital | MFA for financial and high-risk actions, including adding a favourite payee. Customers verify details first and are notified after | Step-up auth, confirmation screen, notifications |
| App 3 5 | S* | digital | MFA resists phishing, its activation is verified and notified, and it is stronger than unencrypted SMS | SMS OTP alone is a gap |
| App 3 6 | S* | digital | The authentication code is generated by the payer and tied to the confirmed payee and amount | Transaction signing |
| App 3 7 | S* | digital, OTP | OTP is time-bound, tied to the transaction and generated on the device, not the server. At least 6 characters (5.2) | Server-generated OTP is a gap |
| App 3 8 | S* | digital | No MFA below RM10,000 to own accounts: reversal within T+3 calendar days, limits, opt-in to MFA, notice | Limits and settings |
| App 3 9 | S* | digital | A key-based or passwordless login is offered | Passkeys, WebAuthn, digital certificates |
| App 4 2(a) | S* | mobile | The app runs in a secure, tamper-proof environment | Root and jailbreak detection, anti-tampering |
| App 4 2(b) | S* | mobile | PINs and passwords aren't stored in the app. Verification is on the host | Local storage, Keychain or Keystore use |
| App 4 2(d) | S* | mobile | Secure provisioning and removal of the app | Activation and unbind flow |
| App 4 3 | S* | staff or agent mobile devices | Hardened device, remote wipe, masked customer data, and a 30-day storage limit for insurance and takaful sales | MDM, masking, purge job |
| App 11 1 | S* | digital, retail transactions | A risk profile for each customer | Fraud feature store or rules |
| App 11 2 | S* | digital, retail transactions | Suspicious transactions are detected and blocked in real time, using the listed indicators | Rules for new device, limit increase, velocity, mule accounts, device fingerprint |
| App 11 3 | S* | digital, retail transactions | Hijacked sessions are detected and ended | Session anomaly checks, forced logout |
| App 11 4 | S* | digital, retail transactions | Customers are told how to restore restricted access, and consent to device profiling | Consent record, notification |
| App 11 5 | S* | digital, retail transactions | Flagged transactions are verified before release. The customer is notified at once and contacted within 30 minutes | Hold-and-release flow, notification |
| App 11 7 | S* | digital, retail transactions | Fraud rules are updated promptly | Rules can change without a full release |

## H. Emerging technology and AI

RMiT doesn't define "emerging technology". Treat LLM and ML features as in scope, state that as an assumption, and let the institution confirm.

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| App 9 1(a) | M* | ai | The risk assessment weighs fairness, ethics, legal liability and vulnerable customers | ❔ assessment. Bias or quality evaluations |
| App 9 1(b) | M* | ai | Acceptance criteria and accountability through the lifecycle | ❔ governance docs, named owner |
| App 9 1(c) | M* | ai | Operational and cyber controls are strengthened for the new risks | Prompt-injection defences, output validation, least-privilege tools |
| App 9 1(d) | M* | ai | Control effectiveness is evaluated and improved | Repeated evaluations, review dates |
| App 9 2(a) | M* | ai | Tested for quality, resiliency and security before production | Evaluation suites, accuracy benchmarks |
| App 9 2(b) | M* | ai | Tested against industry standards. Where none exist, a more cautious risk assessment and a narrower scope | Named standard, or stated limits on use |
| App 9 2(c) | M* | ai | The feature can be suspended in extreme events | Feature flag or kill switch, manual fallback |
| App 9 2(d) | M* | ai | Regular monitoring of quality, security and compliance | Output logging, drift metrics, human review rate |
| App 9 2(e) | M* | ai | Users are told about the technology and its risks before they use it | Labels, disclosure before use |

## I. NCII entities only

Use these rows only if BNM has designated the institution as an NCII entity. App 12 overrides the main body where they conflict (App 12 1.3).

| Para | Level | Scope | Requirement | Look for |
|---|---|---|---|---|
| App 12 10.1.3 | S* | ncii | Changes are tracked in a central system | Ticket links in PRs |
| App 12 11.1.3 | S* | ncii | DLP logs feed real-time monitoring | SIEM integration |
| App 12 11.2.1 | S* | ncii | Data lifecycle: inventory, classification, protection, disposal | Data inventory, purge jobs |
| App 12 11.3.2 | S* | ncii | Secure development guidelines in line with OWASP Top 10 | Coding standard |
| App 12 11.3.5 | S* | ncii | Security tests in development, then a penetration test before deployment | CI scans. ❔ report |
| App 12 11.4.6 | S* | ncii | Configuration logs are kept securely, for a defined period (the text gives 5 years) | Config change log retention |
| App 12 14.3.2 | S* | ncii | WAF for all external-facing applications | WAF config |
| App 12 15.3.2 | S* | ncii | Passwords: mixed characters, at least 8 with MFA or 14 without, no reuse of the last three | Password policy |
| App 12 20.2.1 | S* | ncii, e-commerce | Bot protection, patched platforms, PCI DSS payment gateway | Payment integration |

## J. Usually not visible in code

List the relevant ones as evidence for the team to gather. Don't call them gaps.

| Paras | Topic | Evidence to ask for |
|---|---|---|
| 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7 | Board and senior management | Committee terms, minutes, risk appetite |
| 9.1, 9.2, 9.3, 9.4, 9.5 | Risk framework, CISO | TRMF, CISO appointment |
| 10.1, 10.2, 10.3 | Project governance | Project risk assessments, board reports |
| 10.24, 10.25, 10.26, 10.27, 10.28 | Data centre | DCRA report, operating procedures |
| 10.33, 10.36, 10.38 | Availability guidance for exempt firms, network design | Network design document |
| 10.46 | Third-party oversight | Oversight reports, outsourcing register |
| 11.1, 11.2, 11.4, 11.5, 11.6, 11.7, 11.8 | Cyber framework, NCII duties, red team every 3 years | CRF, red team report |
| 11.10, 11.11, 11.12, 11.13, 11.14, 11.15, 11.16, 11.17 | Threat intelligence, incident response, yearly drill, insurance | CIRP, drill report |
| 11.18, 11.19, 11.20 | Incident reporting and sharing | Reporting procedure |
| 12.2, 12.3, 12.4, 12.7 | Digital fraud management and customer awareness | Fraud reviews, awareness material |
| 13.1, 13.2, 13.3, 13.4 | Technology audit | Audit plan and reports |
| 14.1, 14.2 | Data centre and network assurance (every 3 years) | DCRA and NRA reports |
| 15.1, 15.2, 15.3 | Training | Training records |

## K. BNM notification triggers and dates

Check these in every review. Report a match as "may need BNM notification or consultation: confirm with compliance", never as a gap.

| Para | Level | Trigger | What the policy asks for |
|---|---|---|---|
| 16.1 | S | A new or enhanced digital service | Notify BNM before launch |
| 16.2 | S | Digital services offered for the first time | Fuller notification, plus the 16.4 measures |
| 16.3 | S | An enhancement that meets the App 6 criteria | Simplified notification |
| 16.4 | S | Any other enhancement | Independent external assurance and a signed confirmation first |
| 17.1 | S | First use of public cloud or emerging technology for a critical system | Consult BNM first |
| 17.2 | S | Later use of either for a critical system | Notify BNM |
| 17.5 | S | Any cloud or emerging technology, critical or not | Include it in the yearly plan sent to BNM, and keep the risk assessment ready |
| 18.1 | S | A new version of the policy | Gap analysis and action plan within 90 days of issuance. Earlier submitters keep complying and address new gaps |

Supporting paragraphs: 16.5, 16.6, 16.7 (assurance, documents, launch after notifying), 17.3, 17.4 (exceptions, BNM directions), 18.2 (where to submit).

| Date | What | Para |
|---|---|---|
| 28 Nov 2025 | Policy in effect, unless stated otherwise | 4.1 |
| 24 Dec 2026 | 90 days after issuance (calculated from 25 Sep 2026) | 18.1 |
| 30 Sep 2027 | Early warning and stand-in processing | 10.31(a), (c) |
| 15 Oct 2027 | Quarterly availability disclosure begins | 10.35(e) |

## L. Who is exempt from what

| Institution | Doesn't apply (2.2) | Also |
|---|---|---|
| Operator of a designated payment system | 16–17, App 6–7, 12.3–12.9 | |
| Eligible e-money issuer | 16–17, App 6–7, and 13.3 unless NCII | 10.31 is encouraged, not required, unless NCII (10.33) |
| Non-bank registered merchant acquirer | 16–17, App 6–7, and 13.3 unless NCII | Same as above (10.33) |
| Intermediary remittance institution | 16–17, App 6–7, 12.3–12.9, and 13.3 unless NCII | Same as above (10.33) |
| Bank, insurer, takaful operator, development financial institution | Nothing | |
| Technology vendor | Not regulated directly | Duties arrive through the institution's contract (10.12, 10.48, App 8) |
