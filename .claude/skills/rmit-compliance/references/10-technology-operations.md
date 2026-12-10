# RMiT (BNM/RH/PD 028-98, issued 25 Sep 2026) — Part B §10 Technology Operations Management

> Verbatim extract of the text-converted BNM PDF `pd-rmit-sep26.pdf`, lines 787–1762. PDF-to-text layout: list markers like (a)/(b) and footnotes may be displaced; "S" = mandatory standard, "G" = guidance.

10 Technology Operations Management

Technology Project Management

S 10.1 A

financial

institution must establish appropriate governance
requirements commensurate with the risk and complexity15 of technology
projects undertaken. This shall include project oversight roles and
responsibilities, authority and reporting structures, and risk assessments
throughout the project life cycle.

S 10.2 The risk assessments shall identify and address the key risks arising
from the implementation of technology projects. These include the risks
that could threaten successful project implementation and the risks that
a project failure will lead to a broader impact on the financial institution's
operational capabilities. At a minimum, due regard shall be given to the
following areas:
(a) the adequacy and competency of resources including those of the
vendor to effectively implement the project. This shall also take into
consideration
the number, size and duration of significant
technology projects already undertaken concurrently by the financial
institution;

(b) the complexity of systems to be implemented such as the use of
unproven or unfamiliar technology and the corresponding risks of
integrating the new technology into existing systems, managing
multiple vendor-proprietary technologies, large-scale data migration
or cleansing efforts and extensive system customisation;
the adequacy and configuration of security controls throughout the
project life cycle to mitigate cybersecurity breaches or exposure of
confidential data;

(c)

(d) the comprehensiveness of the user requirement specifications to
in project scope or

from extensive changes

mitigate risks
deficiencies in meeting business needs;

(e) the robustness of system and user testing strategies to reduce risks

(f)

of undiscovered system faults and functionality errors;
the appropriateness of system deployment and fallback strategies
to mitigate risks from prolonged system stability issues; and
(g) the adequacy of disaster recovery operational readiness following

the implementation of new or enhanced systems.

S 10.3 The board and senior management must receive and review timely
reports on the management of these risks on an ongoing basis
throughout the implementation of significant projects.

15 For example, large-scale integration projects or those involving critical systems must be subject to
more stringent project governance requirements such as more frequent reporting to the board and
senior management, more experienced project managers and sponsors, more frequent milestone
reviews and independent quality assurance at major project approval stages.

System Development and Acquisition

S 10.4

A financial institution must establish a framework to guide the design,
planning, implementation, and governance of an enterprise technology
architecture. A technology architecture serves as a foundation on which
financial institutions plan and structure system development and
acquisition strategies to meet business goals. Thus, the financial
institution must ensure the framework carry out these functions-
(a) provides a comprehensive view of technology throughout the
financial institution, baseline architecture components and key
rationale for their use;

(b) is an overall technical design and high-level plan that describes the
financial institution’s technology infrastructure, systems’ inter-
connectivity and dependencies (e.g. fallback facility), and security
controls. The outlined information is critical to support identification
of a single point of failure;

(c) contains mapping to supported business functions, organisation

units, applications, and data to enable business impact analysis;

(d) defines principles and guideline to govern the design and
maintenance of the network infrastructure, related technology
controls, and IT security policies; and

(e) outline longer-term priorities to guide its evolution.

S 10.5

implementation of

A financial institution must adopt a methodology for an effective and
secure
IT systems. Key phases of System
Development Life Cycle (SDLC) shall include requirement, design,
development, testing, deployment, change management, maintenance
and decommissioning, and integrate with-
(a) enterprise architecture to ensure successful execution of business

strategy;

(b) risk management policies and practices to achieve business

objectives; and

(c) security principles16 and requirements to ensure confidentiality,
integrity, and availability of customer and counterparty information.

S 10.6 A financial institution must meet enterprise security, governance and
compliance requirements when using rapid system development
methodology17. Given the dynamic environment can increase likelihood
of errors, a financial institution shall automate the IT security compliance
review to prevent unauthorised access as well as the discovery and
testing of security vulnerabilities to ensure secure release of new IT
services.

16 The security considerations shall include ensuring appropriate segregation of duties throughout the
SDLC.
17 Such as DevOps which is a set of practices for automating the processes between software
development and information technology operations teams so that they can build, test, and release
software faster and more reliably. The goal is to shorten the systems development life cycle and improve
reliability while delivering features, fixes, and updates frequently in close alignment with business
objectives.

S 10.7 A

financial

institution shall physically segregate

the production
environment from the development and testing environment to mitigate
the risk of unauthorised changes to the production systems. Where a
financial institution is relying on a cloud environment, the financial
institution shall ensure that these environments are not running on the
same virtual host.

S 10.8 A financial institution must establish a sound methodology for a rigorous
system testing prior to deployment. The testing shall ensure that the
system meets user requirements and performs robustly. Where sensitive
test data is used, the financial institution must ensure proper
authorisation procedures and adequate measures to prevent their
unauthorised disclosure are in place.

G 10.9

The scope of system testing referred to in paragraph 10.8 may include
unit testing, integration testing, user acceptance testing, application
security testing, stress and load testing, regression, exception and
negative testing, where applicable.

S 10.10 A financial institution must ensure any changes to the source code of
critical systems are subject to adequate source code reviews to ensure
code is secure and developed in line with recognised coding practices
prior to introducing any system changes.

S

10.11 A

financial

institution must establish appropriate procedures

to
independently review and approve system changes. The financial
institution must also establish and test contingency plans in the event of
an unsuccessful implementation of material changes to minimise any
business disruption.

S 10.12

In relation to critical systems that are developed or maintained by third
party service provider, a financial institution must, through contractual
obligations, require third party service provider to:
(a) provide sufficient notice to the financial institution before any

changes are undertaken that may impact the IT system;

(b) demonstrate that it adopts secure by design principles in IT system
development methodology to mitigate cyber risks from propagating
across the supply chain; and

(c) ensure the source code continues to be readily accessible for

business continuity.

S

10.13 When decommissioning critical systems, a financial institution must
ensure minimal adverse impact on customers and business operations.
This includes establishing and testing contingency plans in the event of
unsuccessful system decommissioning.

G

10.14 A financial institution may deploy automated tools for software
development, testing, software deployment, change management, code
scanning and software version control to facilitate timely security

assessment of critical systems in keeping with growing complexity in IT
systems and emerging cyber threats.

G 10.15 Where a third party software is used, a financial institution should
consider the potential risks and impacts a cyber supply chain incident
may pose to its overall business operations and services. A financial
institution may consider-
(a) adopting Software-Bill-of-Materials (SBOM)18 to automate the
identification and continuous monitoring of potential security
vulnerabilities including security issues associated with third party
software components; and

(b) establishing open-source software security policy and procedures.
This includes ensuring secure access to source code repositories
in third party platforms, regular monitoring to prevent data leakages,
adoption of secure coding practices, robust testing of open-source
software and timely vulnerability assessment to mitigate security
vulnerabilities and propagation of malwares across supply chain.

S 10.16 A financial institution must develop and implement robust policies to

identify and reduce shadow IT19 risks.

 Patch and End-of-Life System Management

S 10.17 A financial institution must ensure that all systems including digital
services are not running with known security vulnerabilities20, on
outdated platform or end-of-life (EOL) technology systems. In this
regard, a financial institution must-
(a) maintain current security baseline for the security hardening of
technology components and ensure the security baseline is
accurate and up to date;

(b) continuously monitor and implement latest patch releases in a

(c)

timely manner;
identify, plan and implement remedial action for technology systems
that are approaching EOL; and

(d) obtain management approval for any exception permitting the
continued use of unsupported or outdated technology. This
exception must be substantiated by a thorough risk assessment
with clear timeline for phasing out the outdated technology and are
regularly reviewed at least on annual basis to ensure associated
risks are effectively managed.

18 Software-Bill-of-Materials (SBOM) refers to a formal record containing the details, and the various
components used in building a software product including its related supply chain relationships. SBOM
provides increased transparency, provenance, and speed at which vulnerabilities can be identified and
remediated across the SDLC.
19 Shadow IT refers to unauthorised use of hardware, software, or other systems and services within a
company, commonly without the IT department's approval, knowledge, or oversight.
20 Known security vulnerability refers to a documented flaw or weakness in a system that are publicly
disclosed or catalogued in databases such as the National Vulnerability Database (NVD) or Common
Vulnerabilities and Exposures (CVE) list.

S 10.18 A financial institution must establish a patch and EOL management

framework which addresses among others the following requirements:
(a)

identification and risk assessment of all technology assets for
potential vulnerabilities arising from undeployed patches or EOL
systems;
formulation of criteria, priority and turnaround time for patch
deployment according to the severity of the vulnerabilities identified;
(c) conduct of compatibility testing prior to the deployment of patches

(b)

to minimise disruption to connected systems;

(d) adherence to the workflow for end-to-end patch deployment
processes including approval, testing, monitoring and tracking of
activities; and

(e) end-user awareness for orderly transition.

S 10.19 A financial institution must continually monitor the effectiveness and
security of the technology in use, incorporating developments in
technology that may disrupt existing security controls21. A financial
institution shall-
(a) ensure its board receives advice on the potential impact to business

(b)

operation arising from evolving technology landscape;
formulate long-term strategy to address anticipated changes with
allocation of competent resources to manage associated risks,
including new cyber adversary tactics and techniques; and

(c) establish roadmap for system migration to preserve security and
reliability of the technology infrastructure in an orderly manner.

 Cryptography

S 10.20 A financial institution must establish a robust and resilient cryptography
policy to promote the adoption of strong cryptographic controls for
protection of important data and information. This policy, at a minimum,
shall address requirements for-
(a)

the adoption of industry standards for encryption algorithms,
message authentication, hash functions, digital signatures and
random number generation;
the adoption of robust and secure processes in managing
cryptographic key lifecycles which include generation, distribution,
renewal, usage, storage, recovery, revocation and destruction;
the periodic review, at least annually, of all cryptographic standards
and algorithms currently in use for critical systems, external linked
or transactional customer-facing applications to prevent exploitation
of weakened algorithms or protocols;
the expansion of IT asset inventory to include all cryptographic tools
and algorithms in use with pertinent information on the rationale for
each cryptographic method employed and its mapping to supported
application systems; and
the development and testing of compromise-recovery plans in the
event of a cryptographic key compromise. This must set out the
escalation process, procedures for keys regeneration, interim

(b)

(c)

(d)

(e)

21 Such as quantum computing.

changes

to business-as-usual protocols and
measures,
containment strategies or options to minimise the impact of a
compromise.

S 10.21 A financial institution must conduct due diligence and evaluate the
cryptographic controls associated with the technology used in order to
protect the confidentiality, integrity, authentication, authorisation and
non-repudiation of information. Additionally, a financial institution must
ensure the following:
(a) except for non-critical systems or applications that do not contain
customer information, the financial institution must retain ownership
and control of the encryption keys (themselves or with an
independent key custodian) to minimize the risk of unauthorised
access to the data;

(b) where the financial institution does not generate its own encryption
keys, the financial institution shall undertake appropriate measures
to ensure robust controls and processes are in place to manage
encryption keys securely including adhere to relevant industry
standard;

(c) where this involves a reliance on third party assessments22, the
financial institution shall consider whether such reliance is
consistent with the financial institution’s risk appetite and tolerance;
and
the financial institution must also give due regard to the system
resources required to support the cryptographic controls and the
risk of reduced network traffic visibility of data that has been
encrypted.

(d)

S 10.22 A financial institution must ensure cryptographic controls are based on
the effective implementation of suitable cryptographic protocols. The
protocols shall include secret and public cryptographic key protocols,
both of which shall reflect a high degree of protection to the applicable
secret or private cryptographic keys. The selection of such protocols
must be based on recognised international standards and tested
accordingly. Commensurate with the level of risk, secret cryptographic
key and private-cryptographic key storage and encryption / decryption
computation must be undertaken in a protected environment, supported
by a hardware security module (HSM), trusted execution environment
(TEE) or similarly secured devices.

22 For example, where the financial institution is not able to perform its own validation on embedded
cryptographic controls due to the proprietary nature of the software or confidentiality constraints.

S 10.23 A financial institution shall store public cryptographic keys in a certificate
issued by a Certificate Authority, as appropriate to the level of risk. Such
certificates associated with customers shall be issued by recognised
Certificate Authorities. The financial institution must ensure that the
implementation of authentication and signature protocols using such
certificates are subject to strong protection to ensure that the use of
private cryptographic keys corresponding to the user certificates are
legally binding and irrefutable. The initial issuance and subsequent
renewal of such certificates must be consistent with industry best
practices and applicable legal / regulatory specifications.

 Data Centre Resilience

S 10.24 A financial institution must specify the resilience and availability
objectives of its data centres to effectively support its business recovery
objectives.

S 10.25 A financial institution must ensure data centres have redundant capacity
components and multiple distribution paths serving the computer
equipment to eliminate any single point of failure for effective
achievement of the identified business recovery objectives.

S 10.26 A financial institution shall host critical systems in a dedicated space
intended for production data centre usage. The dedicated space must
be physically secured from unauthorised access and is not located in a
disaster-prone area. A financial institution must also ensure there is no
single point of failure in the design and connectivity for critical
components of the production data centres, including hardware
components, electrical utility, thermal management and data centre
infrastructure. A financial institution must also ensure adequate
maintenance, and holistic and continuous monitoring of these critical
components with timely alerts on faults and indicators of potential
issues.

S 10.27 A financial institution must establish adequate control procedures for its
data centre operations, including the deployment of relevant automated
tools for batch processing management to ensure timely and accurate
include
batch processes. These control procedures shall also
procedures for implementing changes in the production system, error
handling as well as management of other exceptional conditions.

S 10.28 A financial institution must segregate incompatible activities in the data
centre operations environment to prevent any unauthorised activity23. In
the case where vendors’ or programmers’ access to the production
environment is necessary, these activities must be properly authorised
and monitored.

23 For example, system development activities must be segregated from data centre operations.

 Service Availability

S 10.29 A financial institution must ensure its system capacity needs are well-
planned and managed with due regard to peak processing period,
business growth plans and technology architecture changes.

S 10.30 A financial institution must establish real-time monitoring mechanisms
to track capacity utilisation and performance of key processes and
services24. These monitoring mechanisms shall be capable of providing
actionable alerts to administrators to enable timely detection and
resolution of service interruptions. The monitoring scope, metrics and
thresholds shall be updated periodically to ensure they remain effective.

S 10.31 A financial institution shall enhance the resilience of key digital

services25 and delivery channels26 through the following measures:
(a)

implement effective mechanisms by 30 September 2027 to provide
early signals or warning of service degradation or intermittent
failures. This means the capability to:
(i) detect failed transactions and measure service availability27

more accurately;

(ii) monitor the number of affected customers and transaction
volumes during service disruptions to measure the extent and
severity customer impact; and

(iii) immediately escalating to senior management when service
disruptions affect 5% or more of expected daily customers or
transaction volumes;

(b) conduct regular reviews to identify and mitigate potentially
vulnerable IT system interdependencies to prevent simultaneous
interruptions to multiple digital services or delivery channels; and

(c) establish stand-in processing arrangement by 30 September 2027
and deploy such arrangement during disruptions to ensure
continuity of services during disruptions. A financial institution shall
prioritise deployment of this capability for digital services and
delivery channels which are least substitutable28, and ensure its
customers are well informed on the terms of use (such as the
transaction limit), associated risks and allocation of responsibilities
between parties and mitigation actions against fraud risks.

24 For example, batch runs and backup processes for the financial institution’s application systems and
infrastructure.
25 Key digital services include balance enquiry for deposit accounts, domestic interbank fund transfers,
DuitNow, FPX, RENTAS, bill payments and overseas fund transfers.
26 Key delivery channels include internet banking, mobile banking, debit card or ATM (where relevant).
27 For example, financial institutions should be able to distinguish between failed transactions caused
by technical problems and scenarios involving customer inactivity or customer decision to abort.
28 For example, customers may be unable to use ATM for large-value funds transfers when internet
banking is disrupted or easily switch from a debit card to online banking channel for cashless parking
payments or closed loop toll payments.

S 10.32 For critical systems, where there is a reasonable expectation for
immediate delivery of service
to customers or dealings with
counterparties, a financial institution must ensure that these systems are
designed for high availability with a cumulative unplanned downtime
affecting the interface with customers or counterparties of not more than
4 hours on a rolling 12 months basis and a maximum tolerable downtime
of 120 minutes per incident.

G 10.33 Eligible e-money issuers, non-bank registered merchant acquirers and
intermediary remittance institutions that have not been designated as a
National Critical Information Infrastructure (NCII) entity are encouraged
to implement the measures provided in paragraph 10.31.

S 10.34 A financial institution shall prioritise diversity29 in technology to enhance
resilience by ensuring critical systems infrastructure are not excessively
exposed to similar technology risks.

S 10.35 During an interruption of digital services or delivery channels, including
periods of performance degradation or intermittent failures, a financial
institution shall respond promptly and effectively to minimise the impact
on its customers. This includes but not limited to-
(a) ensure timely escalation and decision-making to resume services
promptly via alternative arrangements and stabilise performance
within the timeframe specified in paragraph 10.32 under all
plausible scenarios;

(b) define clear accountabilities

for managing performance
degradation issues and formalise arrangements with third party
service providers to ensure effective coordination and timely
recovery to normal performance levels;

(c) establish a communication plan for service interruptions to
immediately inform affected customers, properly manage a high
volume of customer feedback, and provide frequent updates on
recovery efforts, as well as actionable information on available
alternatives for customers with urgent needs;

(d) provide customers with a convenient means of checking the
availability of digital services, which may include publishing real-
time availability and performance status of its digital services on
the corporate website; and

(e) disclose the track record of service availability on a quarterly basis
within 15 calendar days of quarter-end, beginning from 15 October
2027.

 Network Resilience

S 10.36 A financial institution must design and implement a reliable, scalable
and secure enterprise network that is able to support its business
activities, including future growth plans.

29 Diversity in technology may include the use of different technology architecture designs and
applications, technology platforms and network infrastructure.

S 10.37 A financial institution must ensure the network services for its critical
systems are reliable and have no single point of failure in order to protect
the critical systems against potential network faults and cyber threats.

G 10.38 The control measures to prevent from network faults as referred to in
paragraph 10.37 are expected to include component redundancy,
service diversity and alternate network paths.

S 10.39 A financial institution must establish real-time network bandwidth
monitoring processes and corresponding network service resilience
metrics to flag any over utilisation of bandwidth and system disruptions
due to bandwidth congestion and network faults. This includes traffic
analysis to detect trends and anomalies.

S 10.40 A financial institution must ensure network services supporting critical
systems are designed and implemented to ensure the confidentiality,
integrity and availability of data.

S 10.41 A financial institution must establish and maintain a network design
blueprint identifying all of its internal and external network interfaces and
connectivity. The blueprint must highlight both physical and logical
connectivity between network components and network segmentations.

S 10.42 A financial institution must ensure sufficient and relevant network device
logs are retained for investigations and forensic purposes for at least
three years.

S 10.43 A financial institution must implement appropriate safeguards to
minimise the risk of a system compromise in one entity affecting other
entities within the group. Safeguards implemented may include
establishing logical network segmentation for the financial institution
from other entities within the group.

The rest of the page is intentionally left as blank

 System backup and restoration

S 10.44 A financial institution must establish a robust backup strategy and
procedures to meet business recovery objectives. At a minimum, a
financial institution shall-
(a) establish backup and restoration procedures to effectively manage

the backup data life cycle;

(b) maintain an adequate number of backup copies of all critical data,
the updated version of the operating system software, production
programs, system utilities, all master and transaction files and event
logs for recovery purposes;

(c) backup media must be stored in an environmentally secure and

access-controlled backup site;

(d) secure the storage and transportation of sensitive data in removable
media to meet minimum controls as specified in Appendix 1 or
equivalent;
test backup and restoration procedures periodically to validate
recovery capabilities. Remedial actions shall be taken promptly by
the financial institution to fix the root cause of unsuccessful
backups; and

(e)

(f) undertake an independent risk assessment of its end-to-end
backup storage and delivery management to ensure that existing
controls are adequate in protecting sensitive data at all times.

S 10.45 A financial institution shall establish a tamper-proof backup arrangement
and an isolated recovery environment to enable timely resumption of
critical banking and payment services within its tolerable level in the
event of destructive cyber-attacks such as widespread data loss caused
by ransomware.

 Third Party Service Provider Management

S 10.46 The board and senior management of the financial institution must
exercise effective oversight and address associated risks when
engaging third party service providers30 for critical technology functions
and systems. The
for
managing all risks that arise from engagement of third party service
providers, to ensure security and reliability of technology services in
compliance with all relevant regulatory requirements prescribed in this
policy document.

institution remains accountable

financial

S 10.47 A financial institution must conduct a due diligence on a third party
service provider prior its on-boarding or engagement and throughout the
service engagement to ensure achievement of business performance
and recovery objectives remain unimpaired, considering the latest risk
environment. At the minimum, a financial institution must consider the
range of risks outlined in Appendix 8.

30 The financial institution must adhere to the requirements in the policy document on Outsourcing for
engagements with third party service providers that meet the definition of outsourcing arrangement as
specified in the policy document.

S 10.48 A financial institution must establish a Service Level Agreement (SLA)
when engaging third party service provider. At a minimum, the SLA shall
contain the following:
(a) access rights for the regulator and any party appointed by the
financial institution to examine any activity or entity of the financial
institution. This shall include access to any record, file or data of
the financial institution, including management information and the
minutes of all consultative and decision-making processes;
requirements for the third party service provider to provide sufficient
prior notice to financial institutions of any sub-contracting which is
substantial;

(b)

(c) a written undertaking by the third party service provider on its
compliance with secrecy provisions under relevant legislations. The
SLA shall further clearly provide for the third party service provider
to be bound by integrity and confidentiality provisions stipulated
under the contract even after the engagement has ended;

(d) arrangements for disaster recovery and backup capability, where

applicable;

(g)

(e) service level objectives for uptime or availability;
(f) arrangements to secure business continuity in the event of an exit
or termination of the third party service provider, which includes
ensuring data residing in third party service providers are
recoverable in a timely manner;
responsibility of third party service providers to promptly disclose
and notify the financial institution31 of any service disruptions or
cyber incidents that affect the financial institution or its customer
data that occur within such service providers' or sub-contractors’
environment.
requirements for the third party service providers to comply with the
relevant internationally recognised standards and ensure their key
staff keep their skills up-to-date with the relevant certifications; and
requirements for third party service providers to participate in the
financial institution’s security awareness and education program,
where appropriate.

(h)

(i)

S 10.49 A financial institution must formulate a roadmap to achieve continuous
monitoring of a third party service provider’s cybersecurity posture to
obtain real-time insights for effective incident management. The
financial institution shall undertake the following:
(a) measure

the customer
information accessible to third parties, and regularly manage this
external stress state exposures to mitigate cyber-attack surfaces;
(b) adopt leading security policies and controls to mitigate product-

footprint and

infrastructure

the

IT

specific third party risks;

(c) ensure incident response plans incorporate protocols with third
party service providers to detect and contain adverse impact of
security vulnerabilities resulting from software updates;

31 This enables financial institutions to provide timely updates to the Bank and other relevant regulatory
bodies, subject to the applicable secrecy provisions under relevant legislations.

(d) define a priority set of security controls that require more frequent

assurance assertion from the third party service providers;

(e) monitor technology and cyber incidents information disclosed by

third party service providers at a higher frequency;
implement technology solutions to automate metric testing; and
(f)
(g) establish processes to respond to breached thresholds, including

investigating failed assertions and remedying control gaps.

 Cloud Services

S 10.50 A financial institution must fully understand the inherent risk of adopting
cloud services. In this regard, a financial institution shall conduct a
comprehensive risk assessment prior to cloud adoption which considers
the inherent architecture of cloud services that leverages on the sharing
of resources and services across multiple tenants over the Internet. The
assessment must specifically address risks associated with the
following:
(a) sophistication of the deployment model;
(b) migration of existing systems to cloud infrastructure;
(c)

location of cloud infrastructure including potential geo-political risks
and legal risks that may impede compliance with any legal or
regulatory requirements;

(d) multi-tenancy or data co-mingling;
(e) vendor lock-in and application portability or interoperability;
(f) ability

to customise security configurations of

the cloud
infrastructure to ensure a high level of data and technology system
protection;

(g) exposure to cyber-attacks via cloud service providers;
(h)

termination of a cloud service provider including the ability to
secure the financial institution’s data following the termination;
(i) demarcation of responsibilities, limitations and liability of the cloud

service provider; and

(j) ability to meet regulatory requirements and international standards

on cloud computing on a continuing basis.

G 10.51 For critical systems hosted on a public cloud32, a financial institution is
expected to consider common key risks and control measures as
specified in Appendix 10. A financial institution that relies on alternative
risk management practices that depart from the measures outlined in
Appendix 10 is expected to be prepared to explain and demonstrate
to the Bank that these alternative practices are at least as effective as,
or superior to, the measures in Appendix 10.

S 10.52 A financial institution must implement appropriate safeguards on
customer and counterparty information and proprietary data when using
cloud services to protect against unauthorised disclosure and access.
This shall include retaining ownership, control and management of all
data pertaining to customer and counterparty information, proprietary

32 Refer the Special Publication 800-145 on Definition of Cloud Computing issued by the National
Institute of Standards and Technology, U.S. Department of Commerce.

data and services hosted on the cloud, including the relevant
cryptographic keys management.

 Access Control

S 10.53 A financial institution must implement an access control policy for the
identification, authentication, and authorisation of all users to its IT
assets and data. The level of granularity defined in the access control
policy shall be commensurate with the level of risk of unauthorised
access to its IT assets.

S 10.54 A financial institution shall adhere to the following principles:

(a) adopt a “deny all” access control policy for users by default because

all access to IT assets must be explicitly authorised;

(b) employ “least privilege” access rights to ensure IT assets are
accessed on a “need-to-have” basis where only the minimum
sufficient permissions are granted to legitimate users to perform
their roles;

(c) employ time-bound access which restrict access to a specific

period based on the nature of work;

(d) employ segregation of incompatible functions where no single
person is responsible for an entire operation that may provide the
ability to independently modify, circumvent, and disable system
security features. This may include a combination of functions such
as:
(i)
(ii) security administration and system administration;
(iii) network operation and network security; and
(iv)

system development and technology operations;

IT operations environment;

(e) establish criteria for activities that require dual authorization control;

and

(f) adopt robust user authorization and authentication based on

criticality of IT assets as follows:
(i)

stronger authentication for critical activities and higher-risk
environment such as remote access;

(ii) ensure user credentials provisioned with robust identity
verification method to prevent impersonation risks; and
(iii) ensure online credential is uniquely linked to a single user to
ensure clear accountability in access to confidential IT assets.

S 10.55 A financial institution must employ a multi-factor authentication (MFA)
that can defend against social engineering attacks for authenticating
user access to critical systems. The MFA must combine two or more of
knowledge factors, inherent factors (e.g. biometric characteristics) or
possession factors (e.g. security keys, tokens).

S 10.56 A financial institution must establish a user access matrix to outline
access rights, user roles or profiles, and the authorising and approving
authorities. The access matrix must be periodically reviewed and
updated.

S 10.57 A financial institution must ensure-
(a) access controls

to enterprise-wide systems are effectively

managed and monitored;

(b) anomalies are flagged for prompt investigations to contain any

cyber incidents; and

(c) user activities in critical systems are logged for audit and
investigations. Activity logs must be maintained for at least three
years and regularly reviewed in a timely manner.

The rest of the page is intentionally left as blank

