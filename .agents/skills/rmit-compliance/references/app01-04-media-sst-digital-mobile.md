# RMiT (BNM/RH/PD 028-98, issued 25 Sep 2026) — Appendices 1–4 (removable media, SSTs, digital services, mobile)

> Verbatim extract of the text-converted BNM PDF `pd-rmit-sep26.pdf`, lines 2604–3158. PDF-to-text layout: list markers like (a)/(b) and footnotes may be displaced; "S" = mandatory standard, "G" = guidance.

APPENDI CES

Appendix 1 Storage and Transportation of Sensitive Data in Removable Media

Financial institutions must ensure adequate controls and measures are implemented
for the storage and transportation of sensitive data in removable media, including:

1.

2.

deploying the latest industry-tested and accepted encryption techniques;

implementing authorised access control to sensitive data (e.g. password
protection, user access matrix);

3.

prohibiting unauthorised copying and reading from the media;

4. where there is a need to transport the removable media to a different physical

location, financial institutions must-

(a) strengthen the chain of custody processes for media management which

includes:
(i)
(ii)

the media must not be under single custody at any point of time;
the media must always be within sight of the designated custodians;
and
the media must be delivered to its target destination without
unscheduled stops or detours;
(b) use secure and official vehicle for transportation;
(c) use strong and tamper-proof containers for storing the media with high-

(iii)

security lock (e.g. dual key and combination lock); and
implement location tracking functionality for each media container; and

(d)

5.

ensuring third party service providers comply with the requirements in
paragraphs 1 to 4 of this Appendix, in the event third party services are required
in undertaking the storage management or transportation process of sensitive
data.

Appendix 2 Control Measures on Self-service Terminals (SSTs)

Cash SST

Cash SSTs are computer terminals provided by banking institutions such as
Automated Teller Machine, Cash Deposit Machine and Cash Recycler Machine that
provide cash transactions such as cash withdrawals and deposits including in foreign
currencies.

Financial institutions must ensure the adequacy of physical and logical security and
controls implemented on the Cash SST, which includes-

1.

2.

3.

4.

5.

6.

7.

8.

enforcing full hard disk encryption;

retaining cards or block access to Cash SST service when the following are
detected:

(a) exceed maximum PIN attempts;
(b)
invalid card authentication value;
(c) cash SST card unable to eject;
“deactivated” card status;
(d)
inactive account status such as “Dormant” or “Deceased”; and
(e)
cards tagged as “Lost” or “Stolen”;
(f)

deploying antivirus solution for Cash SST, ensure full virus scanning on all Cash
SSTs is performed periodically and ensuring timely update of signatures;

implementing a centralised management system to monitor and alert any
unauthorised activities on Cash SST such as unauthorised shutting-down of
operating system or deactivation of the white-listing programme;

ensuring effective control over the Cash SST lock and key by using a unique and
non-duplicable key to open the Cash SST PC Core compartment as well as
ensure proper safekeeping and custody of the key;

installing alarm system with triggering mechanism connected to a centralised
alert system to detect and alert bank’s staff of any unauthorised opening or
tampering of the physical component of the Cash SST, particularly the access to
the Cash SST PC Core;

securing physically the Cash SST PC Core by enclosing the central processing
unit (CPU) in a locked case;

enforcing pairing authentication for key Cash SST components, particularly
between cash dispenser and Cash SST controller;

9.

enforcing Basic Input Output System (BIOS) lock-down which includes:

(a) enabling unique password protection for accessing BIOS. The password

shall be held by financial institutions under strict control;

(b) disabling external input device and port such as CD-ROM, floppy disk and
USB port. The Cash SST operating system can only be booted from the
internal hard disk; and

(c) disabling automatic BIOS update;

10. ensuring proper configuration and hardening of the operating system and

application system, which includes:

(a) blocking any wireless network connection such as Bluetooth, Wi-Fi;
(b) disabling Microsoft default program system (such as Notepad, Internet
browser, Windows shortcut, file download, file sharing and command
prompt);

(c) disabling unnecessary services in the operating system such as the auto-

play features;

(d) concealing Start Bar or Tray Menu;
(e) enabling cache auto-deletion; and
(f)

disabling key combinations and right-click mouse functions;

11. enforcing secure system parameter setting, which includes-

(a) changing default passwords and other system security parameters setting

of the Cash SST;

(b) using a unique system administrator password for all Cash SSTs; and
(c) using lowest-level privileges for programmes and users’ system access;

12. enforcing and monitoring of Cash SST end-point protection such as installing
white-listing programmes. The end-point protection programme, at a minimum,
shall ensure only authorised Cash SST system processes and libraries are
installed and executed;

13. enforcing strict control procedures over installation and maintenance of Cash

SST operating systems and application systems, which includes-

(a) ensuring only authorised personnel have access to gold disk copy (master

copy of Cash SST installation software);

(b) ensuring the gold disk copy is scanned for virus / malware prior to

installation into Cash SST; and

(c) enforcing dual control for installation and maintenance of Cash SST

software; and

14.

installing closed-circuit cameras and transaction triggered cameras at strategic
locations with adequate lighting in order to ensure high quality and clear closed-
circuit television images of cardholder performing a transaction as well as any
suspicious activities.

Non- Cash SST

Non-cash SSTs are computer terminals such as desktops, laptops, tablets, kiosks or
machines that provide non-cash transactions such as cheque deposits, balance
enquiries, fund transfers, card replacements, utilities bill payments or insurance
quotations.

Financial institutions must ensure the adequacy of physical and logical security and
controls implemented on the self-service terminals, which includes-

1.

2.

3.

4.

5.

6.

7.

8.

enforcing the use of lock and key on the computer terminal’s CPU at all times;

deploying closed-circuit television to monitor the usage of self-service terminals;

disabling the use of all input devices (such as USB, CD and DVD), application
system (such as Notepad, Microsoft Word, and Microsoft PowerPoint) and file
download as well as command prompt on the kiosk;

disabling browser scripting, pop-ups, ActiveX, Windows shortcut;

concealing Start Bar or Tray Menu;

enabling cache auto-deletion;

disabling key combinations and right-click mouse functions; and

restricting use of Internet browser i.e. only to be used to access the financial
institution’s internet website.

Appendix 3 Control Measures for Digital Services

1. A financial institution must ensure the adequacy of security controls implemented

for digital services, which include the following, where relevant:

(a) ensure registration or enrolment of digital services is subject to robust

authentication and verification;

(b) ensure transactions are performed over secured channels such as the

latest version of Transport Layer Security (TLS);

(c) ensure that both client and host application systems encrypt all confidential

information prior to transmission over the network;

(d)

implement strong mutual authentication between the users’ end-point
devices and financial institutions’ servers, such as the use of the latest
version of Extended Validation SSL certificate (EV SSL);

(e) ensure secure user and session handling management;

(f)

ensure sufficient and relevant digital service logs are retained for
investigations and forensic purposes for at least three years;

(g) put in place additional authentication protocols to enable customers to
identify the financial institution’s genuine website such as deploying image
or word verification authentication or similar controls. The system shall
require the customer to acknowledge that the image or word is correct
before the password box is displayed to the customer;

(h) ensure resilience against brute-force attacks39;

(i)

(j)

for new customers, the default transfer limit shall be set at a conservatively
low level (such as RM1,000 per day). However, customers shall be
provided with the option to change the limit via secure channels (e.g. online
with multi-factor authentication (MFA) or at branches); and

apply appropriate verification and cooling-off period for first time enrolment
of digital services or secure device, transaction limit increase or other
activities which deemed necessary.

2. A financial institution must ensure technology used in identity proofing and

authentication methods are -
(a) secure, highly resistant to cyber threats40 affecting customer devices,
including but not limited to malware, phishing, unauthorised access and
data leakage;

(b) accurate, have a minimal false acceptance rate to ensure confidentiality,
integrity and non-repudiation of transactions across all authentication
methods, including biometrics, tokenized processes, and contactless
systems; and

(c) compliant with internationally recognised standards where available and
ensuring consistency and reliability in the security and performance of
digital services.

39 A brute-force attack is a method used by attackers to gain unauthorised access to a system by
systematically trying possible combinations or attempting to guess passwords or encryption keys.
40 This includes but not limited to malware, phishing, transaction fraud or data leakage.

3. A financial institution must strengthen security controls for registration and update
of mobile device and customer details (such as mobile number, email and postal
address) used for authentication of digital service transactions to prevent
fraudsters from initiating funds transfers using stolen credentials. This shall
include-
(a) ensure secure binding and unbinding processes for restricting that
authentication of digital service transactions by default to one mobile device
or secure device per account holder (or to designated devices in the case
of joint or business accounts), except when specifically requested by
customers who understand and accept the risks of dispensing with this
control;

(b) ensure all customers are immediately alerted upon detecting access to the
customer’s account from a new device, or when customer details are
changed;

(c) ensure that the registration of new mobile phone number or replacement of
existing mobile phone number is only processed after applying robust
verification methods to confirm the authenticity of the customer;

(d) adopt efficient measures to promptly verify and assist customers who need

to change devices or update their personal details; and

(e) apply appropriate verification and cooling-off period for first time enrolment
of digital services or secure device and multiple successive high-volume
transactions or other abnormal transaction patterns. Transaction limit
increase must also be subject to appropriate verification.

4. A financial institution must implement controls to authenticate devices and users,
authorise transactions, and support non-repudiation and accountability for
transactions performed via digital services. These measures must include, at a
minimum, the following:
(a) adopt MFA for financial and high-risk non-financial transactions. This
includes when registering an account as a “favourite” beneficiary and, for
all subsequent funds transfer to the favourite beneficiary;
(b)
request users to verify details of the transaction prior to execution; and
(c) provide timely notification to customers that is sufficiently descriptive of the

nature of the transaction.

5. A financial institution must ensure the MFA solution used to authenticate financial
transactions are adequately secure and resistant to phishing attacks, which
includes the following:
(a) activation of MFA must be subject to robust verification by the financial

(b)

institution;
timely notification to customers of any activation of and changes to the MFA
solution via the customers’ verified communication channel; and

(c) deployment of MFA technology and channels that are more secure than

unencrypted SMS.

6. A financial institution must ensure that the security controls of MFA solutions

include adherence to the following requirements:
(a)

the MFA solution is resistant to interception or manipulation by any third
party throughout the authentication process;

(b) payer / sender must be made aware and prompted to confirm details of the

identified beneficiary and amount of the transaction;

(c) authentication code must be initiated and generated locally by the payer /

sender using MFA;

(d) authentication code generated by payer / sender must be specific to the

confirmed identified beneficiary and amount;

(e) secure underlying

technology must be established

the
authentication code accepted by the financial institution corresponds to the
confirmed transaction details; and
notification must be provided to the payer / sender of the transaction.

to ensure

(f)

7. Where a

financial

institution deploys OTP as an additional

factor of

authentication, the following features must be implemented:
(a) OTP must be dynamic where it changes each time it is required and time-

bound;

(b) binding of the transaction details to the OTP generated by the device (e.g.

beneficiary account number, amount of transaction); and

(c) generation of the OTP from the customer’s device and not from the bank’s
server to mitigate the risk of manipulating OTP in the financial institution’s
infrastructure and increase customer control over authentication process.

8. Where a financial institution decides not to adopt MFA for financial transactions
below RM10,000 to customer’s own account, the financial institution must
implement adequate safeguards to protect customer from digital fraud. This shall
include-
(a) SLA of T+3 calendar days (or less), T being the date of event reported by
customer, for reversal of any unauthorised first-party transactions reported
by customer;

(b) set appropriate limits on a per-transaction basis, and on a cumulative basis;
(c) provide a convenient means for customers to reduce the limits described in

paragraph (b) or to opt for MFA; and

(d) provide its customers with adequate notice of the safeguards set out in

paragraphs (a) to (c).

9. A financial institution must offer to its customer a robust cryptographic key-based
authentication41 such as digital certificate or passwordless as an alternative to
existing password based authentication method to mitigate the risk of credential
of password being compromised or stolen. The enrolment of this method must
be subject to robust verification and resilient against cyber threats and fraud
techniques.

41 Cryptographic-key-based authentication is a method used to verify the identity of a user or system
through the use of cryptographic keys, typically involving a challenge-response handshake to prove
one’s identity.

Appendix 4 Control Measures for Mobile Applications and Devices

1. A financial institution that offers digital services must be aware of the risks
associated with mobile applications. To mitigate these risks, a financial institution
shall continuously assess and perform risk assessment to ensure that the threats
associated with mobile applications is addressed.

2. A financial institution must ensure digital services involving sensitive customer
and counterparty information offered via mobile devices are adequately secured.
This includes the following:
(a) design the mobile application to operate in a secure and tamper-proof
environment42 within the mobile devices to protect users against cyber
threats such as malware and unauthorised access;

(b) prohibit mobile applications from storing customer and counterparty
information used for authentication with the application server such as PIN
and passwords. Authentication and verification of unique key and PIN must
be centralised at the host;

(c) activation of the mobile application must be subject to robust authentication

by the financial institution;

(d) ensure secure provisioning and deprovisioning process of mobile

application in the customer’s device;

(e) undertake proper due diligence processes to ensure the application
distribution platforms used to distribute the mobile application are reputable;
ensure proper controls are in place to access, maintain and upload the
mobile application on application distribution platforms; and

(f)

(g) monitor the application distribution platforms to identify and address the

distribution of fake applications in a timely manner.

3. A financial institution must also ensure the following measures are applied
specifically for applications running on mobile devices used by the financial
institution, appointed agents or intermediaries for the purpose of processing
customer and counterparty information:
(a) mobile device to be adequately hardened and secured;
(b) ensure the capability to automatically wipe data stored in the mobile devices

in the event the device is reported stolen or missing;

(c) comply with industry standards processed in card payments to mitigate

risks of unauthorised data access, identity theft and fraud43;

(d) enforce masking of sensitive customer and counterparty information when

(e)

displayed on mobile devices; and
limit the storage of customer and counterparty information for soliciting
insurance and takaful businesses in mobile devices to 30 days.

42 Such as have not been compromised, jailbroken or rooted.
43 This includes risks associated with malwares that enable keystroke logging, PIN harvesting and other
malicious forms of customer and counterparty information downloading.

