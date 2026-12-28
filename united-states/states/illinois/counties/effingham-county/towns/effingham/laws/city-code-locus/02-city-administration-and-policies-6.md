---
code: us-il-effingham/code
place: us-il-effingham
chapter: "Chapter 2. City administration and policies (part 6 of 8)"
sections: "590-709"
source: "LOCUS v1.1, https://huggingface.co/datasets/LocalLaws/LOCUS-v1 (revision 33d79c3), document doc_296647df8b2ae85a3bf21ff4"
license: "Text via LOCUS, CC BY-NC 4.0 (see LICENSE.md in this folder); the law itself is public domain"
---

# Chapter 2. City administration and policies (part 6 of 8)

[United States](../../../../../../../../README.md) › [Illinois](../../../../../../README.md) › [Effingham County, IL](../../../../README.md) › [Effingham, IL](../../README.md) › [All chapters](README.md) › **Chapter 2. City administration and policies (part 6 of 8)**

Data backups, record retention, encryption, email, removable media scanning, IoT devices, VPN

111 sections. The law starts [below the list](#590): OCR text as LOCUS collected it, so check the official code before relying on a section.

## In this chapter

AI-written guide, not the law. Open a section for its exact words.

| Section | What it says |
| --- | --- |
| [§ 5.6 Organizational Protocol](#590) | IT may track external device connections and monitor user access without notice to find misuse or compromised accounts. |
| [Configuration management policy](#591) | Configuration management, or patch management, must be done routinely on all City machines, starting with the most critical. |
| [Administration](#592) | IT monitors security mailing lists and vendor notices for new patches and scans the City network for known vulnerabilities. |
| [Data security principal](#593) | Describes the City's data security goals and controls, and bars running servers in places without physical access controls. |
| [Administration](#594) | Requires a warning banner on network devices stating that unauthorized access is prohibited and activity may be logged. |
| [§ 4.1.4 Server Malware Protection](#595) | Servers that allow remote access, file sharing or internet access must run an approved malware scanner in real time. |
| [§ 4.1.4.1 Non-administrative users have remote access capability](#596) | Lists when a server needs EDR protection: remote user access, file serving, open shares, internet services or IT's judgment. |
| [§ 4.1.5 Mail Server EDR/XDR](#597) | Mail servers must scan all email and attachments with EDR/XDR, and automatic updates must be enabled and checked periodically. |
| [§ 4.1.6 Notable Exceptions](#598) | Exceptions to server malware rules may be allowed with documentation for SQL servers, dedicated mail servers and non-Windows systems. |
| [§ 4.1.6.1 The system is a SQL server](#599) | Lists SQL servers and dedicated mail servers as exceptions to the server malware rules. |
| [§ 4.1.6.3 The system is not a Windows based platform](#600) | Servers, routers and network gear must use a UPS battery backup giving at least 20 minutes of power. |
| [§ 4.2.1 Authorized Users](#601) | Workstations must be used so that sensitive information is seen only by authorized users. |
| [§ 4.2.2 Safeguards](#602) | The City will apply physical, administrative and technical safeguards to workstations that access confidential or sensitive data. |
| [§ 4.2.3 Appropriate measures include](#603) | Workstations must restrict physical access, lock after 20 minutes of inactivity, and be used only for City business. |
| [§ 4.2.4 Software Installation](#604) | Employees may not install software on City computers without IT approval; licenses are tracked by IT. |
| [§ 4.2.5 Malware Protection](#605) | All City computers must run approved EDR/XDR malware protection, and anyone who creates malicious programs may be criminally prosecuted. |
| [§ 4.3 Password Security. (See Password Construction Guidelines and Password Protection Policy)](#606) | Data on City systems belongs to the City, and confidential or sensitive information should be encrypted and classified. |
| [§ 4.4.2.2 Keep passwords secure and do not share accounts. Authorized users are responsible for the security of their passwords and accounts](#607) | Workstations need auto-locking screens after 20 minutes or less and weekly antivirus scans, and users must keep passwords private. |
| [Administration](#608) | Bars City devices for sexually harassing material, fraudulent offers, security breaches and unauthorized port scanning. |
| [§ 4.4.4 Wireless Access. Device Requirements - All wireless devices that reside at a City of Effingham site and connect to a City internal network m…](#609) | Wireless devices on City internal networks must be installed by IT, use approved authentication and be registered by MAC address. |
| [Administration](#610) | Bars spam, harassing messages, forged email headers, and using personal email accounts for City business. |
| [§ 4.6.2 E-mail Retention](#611) | Sorts City email into administrative and fiscal correspondence categories for retention, with Administration responsible for administrative email. |
| [Administration](#612) | Home routers used to reach the City network must use WPA-2 or WPA-3 Wi-Fi security, and split-tunneling is never allowed. |
| [§ 4.8.1 Persons Affected](#613) | The VPN policy applies to City employees, contractors, council members and any other user connecting through a VPN. |
| [§ 4.8.2 Connectivity](#614) | VPN access is user-managed: the user picks the internet provider, installs software and pays the associated fees. |
| [§ 4.8.3 Requirements](#615) | VPN logins require multi-factor authentication or a key with a strong passphrase, and connections are limited to 24 hours. |
| [§ 4.9.1 Reasons for Retention](#616) | The City keeps only data needed for its operations and legal compliance, such as financial reporting, incident investigation and litigation. |
| [§ 4.9.2 Data Retained](#617) | Sets retention rules for website user data and payment gateway tokens. |
| [§ 4.9.2.1](#618) | Website data is kept as long as the service needs it, and personal data is deleted on a user's request. |
| [§ 4.9.2.2](#619) | Payment gateway IDs and tokens for recurring payments must be stored encrypted with AES-CBC, using a 256-bit key. |
| [§ 4.10.1 Daily Backups](#620) | Backup software must run nightly to capture the previous day's changes, and backup logs must be checked for success. |
| [§ 4.10.2 Monthly Backups](#621) | A backup copy is stored off-site at each month's end, in a secure location set by IT, for disaster recovery. |
| [§ 4.10.3 Physical Backups](#622) | Hard drives are backed up daily and mobile devices weekly, or sooner on extended travel. |
| [§ 4.10.4 Documentation](#623) | Written backup procedures must be kept current for each staff role and given to each person. |
| [§ 4.10.5 Backup Configuration](#624) | Cloud and VPS infrastructure used by the City must have backup services enabled, with minimum settings. |
| [§ 4.10.5.1](#625) | Cloud servers need a weekly full snapshot of each server, kept for at least 2 months. |
| [§ 4.10.5.2](#626) | One monthly backup snapshot is kept as a long-term copy for at least one year, and restores are tested regularly. |
| [§ 4.11.1 Items Covered](#627) | Covers mobile computing and storage devices, including laptops, USB drives, smartphones and tablets, whether personal or City-owned. |
| [§ 4.11.2 Risks](#628) | Mobile devices are easily lost or stolen and can spread malicious software, so the City sets safeguards. |
| [§ 4.11.2.1](#629) | Bars copying confidential or sensitive information to USB flash drives or other unencrypted devices. |
| [§ 4.11.2.2](#630) | External hard drives and network storage holding City files must be self-encrypting with 256-bit AES unless IT approves otherwise. |
| [§ 4.11.3 Encryption](#631) | Portable computers and storage media holding confidential City information must use encryption while data is stored. |
| [§ 4.11.4 Database](#632) | City databases on the network may not be downloaded to mobile computing or storage devices. |
| [§ 4.11.5 Minimum Requirements](#633) | Lost or stolen mobile devices must be reported to IT, and non-City devices need IT approval to connect. |
| [§ 1.1 Electronic commerce](#634) | Defines electronic commerce as electronic financial services delivered over the Internet or other electronic means. |
| [§ 1.1.1 Internet/world wide web services](#635) | Covers City internet services such as answering email inquiries and publishing general information on the City website. |
| [Administration](#636) | Covers vendor data entry and file transfers of user information for direct mail projects or statements. |
| [§ 1.1.2 Web account access](#637) | Covers online account features such as viewing balances, transferring funds, applying for City services and receiving e-alerts. |
| [§ 1.2 Encryption](#639) | Defines encryption as converting data into ciphertext that unauthorized people cannot easily read. |
| [§ 1.3 Authentication](#640) | Defines authentication as confirming that someone or something is who it claims to be. |
| [§ 1.4 Firewall](#641) | Defines a firewall as hardware or software that examines network traffic against rules and blocks unauthorized access. |
| [§ 2 Overview](#642) | The City uses e-commerce to improve service, and all payment card transactions must comply with City IT security policies. |
| [§ 3 Purpose](#643) | States that the e-commerce policy is a guideline and overview for managing City electronic services. |
| [§ 4 Policy](#644) | City e-commerce covers its website, email, telephone system, ACH, ATM, online bill payment, and home banking, and safeguards user data. |
| [Administration](#645) | The City network uses automatically updated EDR/XDR virus protection on every PC, and email is scanned before delivery. |
| [§ 4.6 Physical Site Security/R](#646) | IT office uses card access, changes admin passwords after staff changes, and stores backups off-site. |
| [§ 4.7 Staff Training and Review](#647) | IT staff are trained and review all procedures at least annually or after major system changes. |
| [§ 4.8 User Password Maintenance/R](#648) | Staff passwords expire after 45 or 90 days, and access ends immediately after a status change. |
| [§ 4.9 Expert Assistance](#649) | The City will use a nationally recognized e-commerce security vendor for scheduled audit oversight. |
| [§ 4.10 Communications Network](#650) | The City's data lines are encrypted or password protected as needed, and suspected unauthorized access is reported to law enforcement. |
| [§ 1.9 Server](#651) | Defines a server as a program or computer that provides services to other programs. |
| [§ 1.10 Security Incident](#652) | Defines a security incident as an attempted or unauthorized entry, probing or attack on an information system. |
| [§ 1.11 E-mail](#653) | Defines e-mail as messages sent over electronic media by a communications application. |
| [§ 2 Overview](#654) | Sets out EDR/XDR malware management to reduce downtime and protect critical systems and user data. |
| [§ 2.1](#655) | States that the EDR/XDR policy creates practices for managing malware protection on City systems. |
| [§ 2.2](#656) | Defines key malware and EDR/XDR terms used in the City's endpoint protection policy. |
| [§ 2.3](#657) | Says the policy educates users on EDR/XDR duties and treats virus and malware terms as interchangeable. |
| [§ 3 Purpose](#658) | The EDR policy aims to prevent malware from infecting City computers, networks and systems and damaging data. |
| [§ 4 Scope](#659) | Applies to every system that connects to the City network, including desktops, laptops, servers and other equipment. |
| [§ 5 Policy](#660) | Devices on the City network must run current, automatically updated EDR/XDR software, which cannot be disabled without IT Office approval. |
| [§ 5.1.2 Delete spam, chain, or other junk mail without opening or forwarding the item](#661) | Requires users to delete spam and chain mail unopened and bars downloads from unknown or suspicious sources. |
| [§ 5.1.4 Always scan removable media (such as a CD or USB from a vendor), regardless of source, for viruses before using it](#662) | Removable media must be scanned for viruses before use, and critical data must be saved to network drives. |
| [Administration](#663) | Requires a current inventory of City-owned or leased assets, covering employees, contractors and City Council. |
| [§ 4.1.3 IT shall verify the enterprise asset inventory every on a regularly scheduled basis, in compliance with the City inventory process](#665) | IT checks the asset inventory on a schedule, and unknown devices on the network must be investigated, removed or added. |
| [§ 4.2.2 Users are required to connect their enterprise assets to the enterprise network on a weekly basis, where practical](#666) | Users must connect City devices to the network weekly where practical, and air-gapped systems require IT Office approval. |
| [§ 4.2.4 The IT Office must address unauthorized assets on a weekly basis at a minimum](#667) | IT must address unauthorized devices at least weekly by removing, blocking remote access to, or quarantining them. |
| [§ 4.4.2 IT Office shall make a copy of the user data, as required](#669) | When an asset is disposed of, IT copies user data if needed, securely erases storage and updates records. |
| [§ 4.5.1](#671) | Lost or stolen City devices must be reported immediately to the department head and IT Office. |
| [§ 4.5.2](#672) | Any City asset assumed stolen must be reported to law enforcement. |
| [§ 4.5.3](#673) | Lost or stolen devices must lose access to City data as soon as possible, then leave the inventory after investigation. |
| [§ 5.1 Compliance Measurement](#674) | The information security team checks compliance through business tool reports, internal and external audits, and feedback to the policy owner. |
| [§ 5.2 Exceptions](#675) | Any exception to the asset management policy must be approved in advance by the IT Office. |
| [§ 7.1 Asset](#677) | Defines asset, asset inventory, asset owner, cloud environment and enterprise assets for the asset management policy. |
| [§ 7.2 Asset inventory](#678) | Defines an asset inventory as a register or list of an enterprise's assets and details about them. |
| [§ 7.3 Asset owner](#679) | Defines an asset owner as the department, unit or person responsible for an enterprise asset. |
| [§ 7.4 Cloud environment](#680) | Defines a cloud environment as shared, on-demand computing resources, including SaaS, PaaS and IaaS services. |
| [Administration](#681) | Defines servers, users and virtual environments, including who counts as a user of City assets. |
| [Magef9sfile9999](#682) | Sets the naming format for City devices, with characters for company, site, network, device type, purpose and tag number. |
| [Administration](#683) | Defines firewall ruleset, host and network firewalls, Internet Protocol and network topology. |
| [§ 4.1.2 Application proxy: every packet is stopped at the proxy firewall and examined and compared to the rules configured into the firewall](#684) | City firewalls use application proxies or stateful inspection and protect against IP spoofing and denial-of-service attacks. |
| [§ 4.3.2 All traffic is authorized by Internet Protocol (IP) address and port](#686) | The IT Office reviews firewall rules and backs up their configurations to separate storage, keeping multiple generations. |
| [Administration](#687) | Firewall rule and backup media access is limited to those who administer and review them. |
| [§ 4.4 Responsibilities](#688) | The IT Office runs the City's firewalls, limits logon to a primary firewall administrator and designees, and sets password rules. |
| [IoT Device Usage Request Form](#689) | A form for requesting approval to use an IoT device, listing the manager, device type, date needed and reason. |
| [§ 1.1 Internet of Things (IoT): Refers to network or Internet connected devices such as appliances, thermostats, monitors, sensors, and portable i…](#690) | Defines Internet of Things (IoT) devices and data points, and says IoT devices may be City-provided or employee-owned. |
| [§ 4.1 IoT Device Procurement](#691) | IoT devices are bought and installed with IT's coordination; only manager-level employees and above may request them. |
| [Administration](#693) | Explains that IoT devices pose different cybersecurity and privacy risks than conventional IT, which the City must manage. |
| [§ 1 Definitions](#694) | Defines endpoints, network flows, IP and packets for the logging policy. |
| [§ 2 Overview](#695) | Describes how IT logs chronicle system activity and why logs from critical systems matter for forensic analysis. |
| [§ 3 Purpose](#696) | Logs track access, changes, malfunctions, resource use, security events and user activity. |
| [§ 4.7 Baseline behavior](#697) | IT must establish and track a baseline of normal system activity to detect unusual behavior that could signal an incident. |
| [§ 4.8 Investigation](#698) | After an incident, log records are retrieved and reported, and thresholds in a procedure decide the required staff response. |
| [§ 4.9 Log record life-cycle management](#699) | Log records that document City activity are administrative records, and must be managed, preserved and retrievable. |
| [§ 4.10 Retention](#700) | Log retention is meant to balance investigations, privacy protection and storage cost. |
| [§ 4.10.3 The cost of retaining the records](#702) | Unneeded log records should not be kept, since long retention is costly and can raise litigation review expenses. |
| [§ 4.11 Log management infrastructure](#703) | A log management infrastructure will be set up for common management of log records, with system-wide groups addressing key issues. |
| [§ 1.1 Virtual Private Network (VPN)](#705) | Defines a virtual private network (VPN) and user authentication for remote connections to City systems. |
| [Administration](#706) | Defines CHAP and DLCI, and says the VPN policy protects City information when staff connect remotely. |
| [§ 5.2.1 Requirements. Secure remote access must be strictly controlled. Control will be enforced with Multi-Factor Authentication (MFA)](#707) | Remote access to City systems requires multi-factor authentication, and devices must not connect to other networks at the same time. |
| [Administration](#708) | Remote users may not use personal email for City business, and non-standard remote access solutions need prior IT Office approval. |
| [§ 5.3 Virtual Private Network (VPN)](#709) | VPN connections over IPSec or L2TP are user-managed, and the VPN concentrator limits each connection to 24 hours. |

<!-- section us-il-effingham/code/590 -->
<a name="590"></a>

## 5.6 Organizational Protocol.

<sub>[us-il-effingham/code/590](#590)</sub>

5.6.1 The IT Office can and will establish audit trails and these will be accessed, published, and used without notice. Such trails will be able to track the attachment of an external device to a PC, and the resulting reports may be used for investigation of possible breaches and/or misuse. To identify unusual usage patterns or other suspicious activity, the end user agrees to and accepts that his or her access and/or connection to City of Effingham’s networks may be monitored to record dates, times, duration of access, etc. This is done to identify accounts/computers that may have been compromised by external parties. In all cases, data protection remains the City of Effingham’s highest priority.

5.6.2 The end user agrees to immediately report to their department manager and the IT Office any incident or suspected incidents of unauthorized data access, data loss, and/or disclosure of City of Effingham resources, databases, networks, etc.

5.6.3 The City of Effingham will not reimburse employees if they choose to purchase their own mobile devices, except in accordance with the Personal Device Acceptable Use and Security Policy. Users will not be allowed to expense mobile network usage costs.

5.6.4 The City of Effingham prohibits the unsafe and unlawful use of mobile devices, including but not limited to, texting, emailing, or any distracting activity while driving, and requires this audience to comply with all state laws in which one is currently operating, regarding same, hands-free requirements, etc.

5.6.5 Before being granted a device and access to City of Effingham resources, a mobile device user must understand and accept the terms and conditions of this policy.

---

<!-- section us-il-effingham/code/591 -->
<a name="591"></a>

## CONFIGURATION MANAGEMENT POLICY

<sub>[us-il-effingham/code/591](#591)</sub>

1. **Overview.** Configuration Management, often referred to as "patch management," at the City of Effingham is required to mitigate risk to the confidential data and the integrity of City of Effingham’s systems. Configuration management is an effective tool used to protect against vulnerabilities, a process that must be done routinely, and should be as all-encompassing as possible to be most effective. The City of Effingham must prioritize its assets and protect the most critical ones first; however, it is important to ensure patching takes place on all machines.
2. Purpose. Security vulnerabilities are inherent in computing systems and applications. These flaws allow the development and propagation of malicious software, which can disrupt normal business operations, in addition to placing the City of Effingham at risk. In order to effectively mitigate this risk, software "patches" are made available to remove a given security vulnerability. Given the number of computer workstations and servers that comprise the City of Effingham network, it is necessary to utilize a comprehensive configuration management solution that can effectively distribute security patches when they are made available. Effective security is a team effort involving the participation and support of every City employee, including the administrative and management staff. This policy is designed to assist in providing direction, establishing goals, enforcing governance, and to outline compliance.

3. Scope. This policy applies to all employees, contractors, consultants and other third parties, temporary employees, and any other end user at the City of Effingham. This policy applies to all equipment that is owned or leased by City of Effingham, such as all electronic devices, servers, application software, computers, peripherals, routers, and switches.

4. Policy. Many operating systems, such as Microsoft Windows, Linux, and others, include software application programs which may contain security flaws. Occasionally, one of those flaws permits a malicious actor to compromise a system. A compromised system threatens the integrity of the City of Effingham network, and all systems connected to it.

Almost all operating systems and software applications have periodic security patches, released by the vendor, that need to be applied. Patches, which are security related or critical in nature, should be installed as soon as possible:

- In the event that a critical or security related patch cannot be centrally deployed by the IT Office, it must be installed in a timely manner using the best resources available.

- Failure to properly configure new workstations is a violation of this policy. Disabling, circumventing, or tampering with configuration management protections and/or software constitutes a violation of policy.

4.1 Responsibility. The IT Office is responsible for providing a secure network environment for the City of Effingham. It is City of Effingham's policy to ensure all computer devices (including servers, desktops, laptops, smartphones, printers, etc.) connected to City of Effingham's network, have the most recent operating system, security, and application patches installed.

Every user that interacts with City systems is responsible for ensuring prudent and responsible use of computing and network resources. The IT Office is responsible for ensuring all known and reasonable defenses are in place to reduce network vulnerabilities, while keeping the network operating.

<!-- section us-il-effingham/code/592 -->
<a name="592"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/592](#592)</sub>

The IT Office is responsible for monitoring security mailing lists, reviewing vendor notifications and websites, social network pages, and researching specific public websites for the release of new patches. Monitoring will include, but not be limited to:

- Scheduled scanning (either internal or third-party) of City of Effingham's network to identify known vulnerabilities.
- Identifying and communicating identified vulnerabilities and/or security breaches to the IT Office.
- Monitoring notifications and websites of all vendors that have hardware or software operating on City of Effingham's network.

The IT Office is responsible for maintaining accuracy of patching procedures which detail the what, where, when, and how to eliminate confusion, establish routine, provide guidance, and enable practices to be auditable.

Documenting the implementation details provides the specifics of the configuration management process, which includes specific systems or groups of systems and the time frames associated with patching.

Once alerted to a new patch, the IT Office will download and review the new patch. The patch will be categorized by criticality to assess the impact and determine the installation schedule. Finally, IT Administrators will ensure that the patch has been distributed to require systems and that any subsequent vulnerabilities have been mitigated.

<!-- section us-il-effingham/code/593 -->
<a name="593"></a>

## DATA SECURITY PRINCIPAL

<sub>[us-il-effingham/code/593](#593)</sub>

1. **Overview.** The City of Effingham Data Security Principal is the formal document that describes the City's data security goals and specific data security controls which the organization has implemented. The ultimate goal of this principal is to ensure that IT best practices are being used to protect all data assets, vulnerabilities can be identified and remediated in a timely manner, breaches can be quickly detected and remediated, thereby reducing dwell time, and procedures are in place to enable fast and complete recovery from a security breach.

2. **Purpose.** The City of Effingham is entrusted with the responsibility to provide services to the community, suppliers and contractors, and other third parties, who provide us with confidential information. Inherent in this responsibility is an obligation to provide strong protection against theft of data and all other forms of cyber threats.

The purpose of this policy is to establish standards for the base configuration, and acceptable use of equipment and any software running on it that is owned and/or operated by the City of Effingham or equipment that accesses City of Effingham's internal systems.

Effective implementation of this policy will reduce the risk of unauthorized access to City of Effingham proprietary information and technology and protect confidential information.
3. Scope. This policy applies to equipment owned and/or operated by the City of Effingham, and to employees connecting to any City of Effingham-owned network domain or cloud applications that are used as part of projects or assignments managed by the City of Effingham.

4. Policy.

4.1 Network/Server Security.

4.1.1 Server Configuration Guidelines. The most recent security patches must be installed on all systems as soon as it is feasible to do so, the only exception being when immediate application would interfere with business requirements.

Servers should be physically located in an access-controlled environment or a cloud infrastructure environment with an IT infrastructure provider that has achieved and maintains a high level of compliance with IT standards such as ISO-27001.

Servers are specifically prohibited from being operated from locations without appropriate physical access controls.

4.1.2 Security-Related Events. Security-related events will be reported to the IT Office. Corrective measures will be prescribed as needed. Security-related events include, but are not limited to:

4.1.2.1 Evidence of port-scan or any other type of service scanning.

4.1.2.2 Evidence of unauthorized access to privileged or non-privileged accounts.

4.1.2.3 Service interruptions, error messages, or other anomalous occurrences such as that are not related to specific applications on the host.

4.1.3 Router Security. The administrator password on the router must be kept in a secure encrypted form in the location specified by the IT Office. The IT Office must be notified of any changes to the administrator password as soon as it is feasible to do so. The following types of traffic should be disallowed using in the firewall configuration:

4.1.3.1 IP directed broadcasts

4.1.3.2 Incoming packets at the router sourced with invalid addresses such as RFC1918 address

4.1.3.3 TCP small services

4.1.3.4 UDP small services

4.1.3.5 All source routing

Access rules are to be added only to meet the requirements of the network topography to sustain business operations. All changes made to the access rules of network devices must be documented in the location specified by the IT Office. The documentation must include the date and time that the changes were made and a detailed description of the process, including any shell commands executed to make the changes. Each router must have the following

<!-- section us-il-effingham/code/594 -->
<a name="594"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/594](#594)</sub>

statement posted in clear view: *UNAUTHORIZED ACCESS TO THIS NETWORK DEVICE IS PROHIBITED. You must have explicit permission to access or configure this device. All activities performed on this device may be logged, and violations of this policy may result in disciplinary action, and may be reported to law enforcement.*

<!-- section us-il-effingham/code/595 -->
<a name="595"></a>

## 4.1.4 Server Malware Protection.

<sub>[us-il-effingham/code/595](#595)</sub>

EDR/XDR (Endpoint/Extended Detection and Response) - All servers MUST have an approved EDR/XDR application installed and activated that offers real-time scanning protection to files and applications if the server meets one or more of the following conditions:

<!-- section us-il-effingham/code/596 -->
<a name="596"></a>

## 4.1.4.1 Non-administrative users have remote access capability

<sub>[us-il-effingham/code/596](#596)</sub>

4.1.4.2 The system is a file server
4.1.4.3 Share access is open to this server from systems used by non-administrative users
4.1.4.4 Any service access is open from the Internet
4.1.4.5 The IT Office deems it necessary.

<!-- section us-il-effingham/code/597 -->
<a name="597"></a>

## 4.1.5 Mail Server EDR/XDR.

<sub>[us-il-effingham/code/597](#597)</sub>

If the target system is a mail server, it MUST have either an external or internal EDR/XDR scanning application that scans all mail and file attachments destined to and from the mail server.

All EDR/XDR applications must have automatic updates enabled and the status of automatic updates must be periodically verified. If automatic updates are not being successfully applied, The IT Office must be notified immediately.

<!-- section us-il-effingham/code/598 -->
<a name="598"></a>

## 4.1.6 Notable Exceptions.

<sub>[us-il-effingham/code/598](#598)</sub>

Exceptions to above requirements may be deemed acceptable with proper documentation if one of the following notable conditions applies to this system:

<!-- section us-il-effingham/code/599 -->
<a name="599"></a>

## 4.1.6.1 The system is a SQL server

<sub>[us-il-effingham/code/599](#599)</sub>

4.1.6.2 The system is used as a dedicated mail server

<!-- section us-il-effingham/code/600 -->
<a name="600"></a>

## 4.1.6.3 The system is not a Windows based platform

<sub>[us-il-effingham/code/600](#600)</sub>

All on premises servers, routers, and other network appliances MUST be directly powered by a UPS (battery backup) appliance that can adequately provide surge protection and alternative power in case of power interruption. All UPS appliances should be tested annually and verified to be able to provide at least 20 minutes of alternate power source.

<!-- section us-il-effingham/code/601 -->
<a name="601"></a>

## 4.2.1 Authorized Users:

<sub>[us-il-effingham/code/601](#601)</sub>

Appropriate measures must be taken when using workstations to ensure that exposure of sensitive information is restricted to authorized users.

<!-- section us-il-effingham/code/602 -->
<a name="602"></a>

## 4.2.2 Safeguards:

<sub>[us-il-effingham/code/602](#602)</sub>

The City of Effingham will implement appropriate physical, administrative, and technical safeguards for all workstations that access data or information that is confidential or sensitive to restrict access to only authorized users.

<!-- section us-il-effingham/code/603 -->
<a name="603"></a>

## 4.2.3 Appropriate measures include:

<sub>[us-il-effingham/code/603](#603)</sub>

4.2.3.1 Restricting physical access to workstations to only authorized personnel.

4.2.3.2 Configuring screen-locks to automatically lock the screen after twenty (20) minutes of inactivity, and requiring personnel to manually enable screen-lock on workstations prior to leaving the area to prevent unauthorized access.

4.2.3.3 Providing personnel with documentation for all password policies and procedures, and verifying personnel compliance said password policies and procedures as defined by the IT Office.

4.2.3.4 Ensuring workstations are used for authorized business purposes, only.

4.2.3.5 Creating a documented list of authorized software applications for each classification of workstation determined by job requirements performed with that workstation, and providing personnel with this list that pertains to their role. Compliance should be verified by ensuring that no unauthorized software applications are installed on workstations.

4.2.3.6 Storing all confidential or sensitive information on network servers or authorized cloud resources whenever possible.

4.2.3.7 Applying full-disk encryption to all workstations and laptops that must store confidential or sensitive information as determined by the IT Office.

4.2.3.8 EDR/XDR -All workstations and laptops MUST have an approved EDR/XDR application installed and activated that offers real-time scanning protection to files and applications.

4.2.3.9 All EDR/XDR applications must have automatic updates enabled and the status of automatic updates must be periodically verified. If automatic updates are not being successfully applied, the IT Office must be immediately notified.

4.2.3.10 Ensuring that monitors are positioned away from public view. If necessary, install privacy screen filters or other physical barriers to hinder public viewing.

4.2.3.11 Ensuring workstations are left on, but logged off in order to facilitate after-hours updates. Exit running applications and close open documents.

4.2.3.12 Ensuring that all workstations use a surge protector (not just a power strip) or a UPS (battery backup).

4.2.3.13 If wireless network access is used, ensure access is secure by following the Wireless (Wi-Fi) Connectivity policy.

<!-- section us-il-effingham/code/604 -->
<a name="604"></a>

## 4.2.4 Software Installation:

<sub>[us-il-effingham/code/604](#604)</sub>

Employees may not install software on City of Effingham's computing devices operated within the City of Effingham internal network without explicit approval by the IT Office. Installed software must be selected from an approved software list, maintained by the IT Office, unless no selection on the list meets the requester's need. The IT Office will obtain and track the licenses, and test new software for conflict and compatibility before it is approved. This policy covers all computers, servers, and other computing devices operating within City of Effingham's internal network.

<!-- section us-il-effingham/code/605 -->
<a name="605"></a>

## 4.2.5 Malware Protection:

<sub>[us-il-effingham/code/605](#605)</sub>

EDR/XDR - All City of Effingham computers must have approved EDR/XDR software installed and scheduled to run at regular intervals. In addition, the EDR/XDR software and the virus pattern files must be kept up-to-date. Virus-infected computers must be removed from the network until they are verified as virus-free. Any activities with the intention to create and/or distribute malicious programs into the City of Effingham's internal network (e.g., viruses, worms, Trojan horses, e-mail bombs, etc.) are prohibited, and anyone caught in violation of this policy may be criminally prosecuted.

<!-- section us-il-effingham/code/606 -->
<a name="606"></a>

## 4.3 Password Security. (See Password Construction Guidelines and Password Protection Policy).

<sub>[us-il-effingham/code/606](#606)</sub>

4.4.1.1 The data created on the City systems remains the property of City of Effingham.
4.4.1.2 Any information deemed to be confidential or sensitive by City of Effingham administration, department managers, or the IT Office should be encrypted.
4.4.1.3 For security and network maintenance purposes, authorized individuals within City of Effingham may monitor equipment, systems and network traffic at any time.
4.4.2.1 The information contained on City of Effingham's systems should be classified as either confidential, sensitive, or public as defined by City confidentiality guidelines. Employees should take all necessary steps to prevent unauthorized access to confidential and sensitive information.

<!-- section us-il-effingham/code/607 -->
<a name="607"></a>

## 4.4.2.2 Keep passwords secure and do not share accounts. Authorized users are responsible for the security of their passwords and accounts.

<sub>[us-il-effingham/code/607](#607)</sub>

4.4.2.3 All desktops, laptops, and workstations should be secured with a password-protected screensaver with the automatic activation feature set at 20 minutes or less, and by logging-off when moving beyond direct visual contact with the device.

4.4.2.4 All desktops, laptops and workstations used by the employee that are connected to the City of Effingham internal network, whether owned by the employee or City of Effingham, shall have approved virus-scanning software configured to scan all incoming files and complete a complete device scan once per week with a current virus database unless overridden by departmental or group policy.

4.4.2.5 Employees must use extreme caution and common sense when opening e-mail attachments received from unknown senders, which may contain various types of malware that can negatively impact the City of Effingham's devices or network.

4.4.3 Unacceptable Use. The following activities are prohibited. The lists below are not exhaustive, but attempt to exemplify activities which fall into the category of unacceptable use.

4.4.3.1 Under no circumstances is an employee of the City of Effingham authorized to engage in any illegal activity as defined under local, state, federal or international law while utilizing City of Effingham-owned resources.

4.4.3.2 Violations of the rights of any person or corporation such as defamation, liable, trademark, copyright, patent or other intellectual property, trade secret, or similar laws or regulations, including, but not limited to, the installation or distribution of "pirated" or other software products that are not appropriately licensed for use by City of Effingham.

4.4.3.3 Unauthorized copying of copyrighted material including, but not limited to, digitization and distribution of photographs from magazines, books or other copyrighted sources, copyrighted music, and the installation of any copyrighted software for which City of Effingham or the end user does not have an active license is strictly prohibited.

4.4.3.4 Exporting software, technical information, encryption software or technology, in violation of international or regional export control laws, is illegal. The IT Office should be consulted prior to export of any material that is in question.

4.4.3.5 Introduction of malicious programs into the network or server (e.g., viruses, ransomware, or other malware, etc.).

4.4.3.6 Revealing your account password to others or allowing use of your account by others. This includes family and other household users when work is being done at home.

<!-- section us-il-effingham/code/608 -->
<a name="608"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/608](#608)</sub>

4.4.3.7 Using any City of Effingham device or network connection to actively engage in procuring or transmitting material that is in violation of sexual harassment or hostile workplace laws in the user's local jurisdiction.

4.4.3.8 Making fraudulent offers of products, items, or services originating from any City of Effingham account.

4.4.3.9 Activity that leads to security breaches or disruptions of network communication. Security breaches include, but are not limited to, accessing data of which the employee is not an intended recipient or logging into/accessing a server or account of which the employee is not authorized.

4.4.3.10 Port scanning or security scanning is expressly prohibited unless prior permission is granted by IT management.

4.4.3.11 Executing any form of network monitoring which will intercept data not intended for the employee's host, unless this activity is approved by the IT Office and deemed part of the employee's normal job/duty.

4.4.3.12 Circumventing or altering the normal user authentication process or security of any host, network, or account.

4.4.3.13 Interfering with or denying service to any user including the employee's own host (for example, denial of service attack).

4.4.3.14 Using any program/script/command, or sending messages of any kind, with the intent to interfere with any local network hosts or services or any external hosts or services via the Internet, whether or not they are owned and operated by City of Effingham.

4.4.3.15 Providing information about, or lists of, City of Effingham employees, internal hosts, or network configuration to parties outside City of Effingham.

4.4.3.16 Otherwise altering host or network configuration, or broadcasting any network communication data other than what is considered part of the employee's job/duty.

<!-- section us-il-effingham/code/609 -->
<a name="609"></a>

## 4.4.4 Wireless Access. Device Requirements - All wireless devices that reside at a City of Effingham site and connect to a City internal network must:

<sub>[us-il-effingham/code/609](#609)</sub>

4.4.4.1 Be installed, supported, and maintained by the IT Office.

4.4.4.2 Use City of Effingham approved authentication protocols and infrastructure.

4.4.4.3 Use City of Effingham approved authentication protocols, which may include the installation and use of RSA private and public key certificates to enable WPA2-Enterprise authentication.

4.4.4.4 Provide the device's manufacturer-issued media access control hardware address (MAC address) to the IT Office to whitelist the device for access to City of Effingham wireless network.
4.4.4.5 Maintain the original manufacturer issued media access control hardware address (MAC address) of the device.

4.4.5 Home Wireless Device Requirements. Wireless devices used at the employee's home such as WiFi routers, that are used in the process of accessing the City of Effingham internal network, must conform to the security protocols.

4.5 Encryption.

4.5.1 Standards. Proven, standard algorithms should be used as the basis for encryption technologies. These algorithms represent the actual cipher used for an approved application. Encryption algorithms that are considered weak by IT security industry standards should not be used, and disabled in all applications.

4.5.1.1 Key bit strength must be at least a minimum of 2048-bit keys for RSA public/private keypairs.

4.5.1.2 Symmetric encryption for data-in-transit and data-at-rest must use AES 256-bit keys unless otherwise specified by IT management.

4.5.1.3 City of Effingham's allowed encryption algorithms and key length requirements will be reviewed annually and upgraded as technology allows.

4.5.2 Mobile Device Encryption. Scope - All mobile devices containing stored confidential or sensitive data owned by City of Effingham must use an approved method of encryption to protect data at rest, such as full-disk encryption or application specific encryption as described below. Mobile devices are defined to include laptops, tablets, and smartphones.

4.5.2.1 Laptops - Laptops must employ full disk encryption with an encryption package approved by the IT Office. No City of Effingham data may exist on a laptop in clear text.

4.5.2.2 Tablets and smartphones - Any City of Effingham data stored on a tablet or smartphone must be saved to an encrypted file system using an encryption package approved by the IT Office. All City of Effingham tablets and smartphones shall also employ remote wipe technology to remotely disable and delete stored data in case of emergency such as a lost or stolen device.

Keys - All keys used for encryption and decryption must meet complexity requirements described in City of Effingham's Password Construction Guidelines and Password Protection Policy

4.6 E-mail.

4.6.1 Prohibited Use. The City of Effingham e-mail system shall not to be used for the creation or distribution of any disruptive or offensive messages, including offensive comments about race, gender, disabilities, age, sexual orientation, pornography, religious beliefs and practice, political beliefs, or national origin.

<!-- section us-il-effingham/code/610 -->
<a name="610"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/610](#610)</sub>

Employees who receive any e-mails with this content from any City of Effingham employee must immediately report the matter to their supervisor or Human Resources.

The following activities are strictly prohibited for e-mail, telephone, or any other messaging service or application:

4.6.1.1 Sending unsolicited messages, including the sending of "junk mail", "spam", or other advertising material.

4.6.1.2 Any form of harassment, whether through language, frequency, or size of messages.

4.6.1.3 Fraud, identity misrepresentation, or forging of e-mail protocol header information.

4.6.1.4 Using non-City of Effingham e-mail accounts (i.e., Gmail, Hotmail, Yahoo), or other external resources to conduct City of Effingham business.

<!-- section us-il-effingham/code/611 -->
<a name="611"></a>

## 4.6.2 E-mail Retention.

<sub>[us-il-effingham/code/611](#611)</sub>

4.6.2.1 Administrative Correspondence: City of Effingham Administrative Correspondence includes, though is not limited to clarification of established policy, including holidays, time card information, dress code, workplace behavior and any legal issues. All e-mail with the information sensitivity label Administration, Only shall be treated as Administrative Correspondence. City of Effingham Administration is responsible for e-mail retention of administrative Correspondence.

4.6.2.2 Fiscal Correspondence: City of Effingham Fiscal Correspondence is all information related to revenue and expense for City of Effingham. City of Effingham's finance department is responsible for all fiscal correspondence.

4.6.2.3 General Correspondence: City of Effingham General Correspondence covers information that relates to interaction with community users and the operational decisions of the business. The City of Effingham is responsible for e-mail retention of General Correspondence.

4.6.2.4 Ephemeral Correspondence: City of Effingham Ephemeral Correspondence is by far the largest category and includes requests for recommendations or review, e-mail related to product development, updates, and status reports.

4.6.2.5 Recovering Deleted e-mail via backup Media: The City of Effingham maintains back-ups from the e-mail server, and once per quarter a set of back-ups is moved to an off-site location for long-term storage. No effort will be made to remove e-mail from the off-site backups. Opening any e-mail that has been labeled as "spam" and placed into the "spam" is
strictly prohibited. If a legitimate business-related e-mail is found to be in the spam folder, it must not be opened, and the incident must be reported to the IT Office for review.

4.6.3 Monitoring. City of Effingham employees shall have no expectation of privacy in anything they store, send, or receive on the City of Effingham's e-mail system. The City may monitor messages without prior notice. The City of Effingham is not obliged to monitor e-mail messages.

4.7 Remote Access.

4.7.1 Persons Affected. All City of Effingham employees, consultants, contractors, City Council, and other end users who use mobile computing and storage devices on the network at the City of Effingham.

4.7.2 General Standards. It is the responsibility of City of Effingham employees, contractors, vendors, and other end users with remote access privileges to the City's network to ensure that their remote access connection is given the same consideration as the user's on-site connection.

4.7.3 Requirements. Secure remote access must be strictly controlled. Control will be enforced via one-time password or public/private keys with strong passphrases and will always be supplemented when possible with multi-factor authentication (MFA) that supplies a one-time-password to a mobile MFA authenticator application that has been approved by the IT Office. For information on creating a strong passphrase, see Password Protection Policy and Password Construction Guidelines.

At no time should any City of Effingham employee provide their login or e-mail password to anyone, inside or outside the organization. In the case that IT support needs to access an employee's account directly, the IT support shall change the user's password using admin privileges, and after finished, will provide the user with a temporary password, which will be required to be changed when the user accesses their account.

Remote access to the City of Effingham internal network is only allowed by connecting directly via an employee's home internet connection provided by an authorized ISP. Under no circumstances may an employee connect to the City of Effingham internal network by connecting via a tethered connection to another device, or from any public WiFi connections such as a restaurant or coffee shop, a library, hotel, or other publicly available WiFi networks unless explicit permission has been provided by IT management.

When traveling for business, City of Effingham employee's may be provided authorization to connect to City of Effingham internal network connections from a list of approved WiFi connections such as hotel WiFi. Alternatively, an employee may be provided with a mobile device or SIM card with mobile internet access, and instructions on how they may tether their laptop, such that they can connect to the City of Effingham internal network securely.

<!-- section us-il-effingham/code/612 -->
<a name="612"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/612](#612)</sub>

Home routers used to access to the City of Effingham internal network must meet the minimum configuration requirements described below:

4.7.3.1 Admin and user authentication passwords used to connect to the WiFi services on the router must meet the requirements as specified in the Password Construction Guidelines and Password Protection Policy

4.7.3.2 The router must be configured to use WPA-2 or WPA-3 for authentication to WiFi services. WPA (1) and WEP WiFi authentication protocols must not be used.

Reconfiguration of a home user's equipment for the purpose of split-tunneling or dual homing is not permitted at any time. Non-standard hardware configurations must be approved by the IT Office, and the City of Effingham must approve security configurations for access to hardware. All desktop computers, laptops, and workstations that are connected to City of Effingham internal network via remote access technologies must have approved and fully updated EDR/XDR software installed and configured to immediately scan all incoming files and configured to conduct a complete scan of all files on the device at least once per week. Personal equipment that is used to connect to City of Effingham's internal network must meet the requirements of City-owned equipment for remote access as defined by the IT Office. Individuals who wish to implement non-standard remote access solutions to the City of Effingham production network must obtain prior approval from the IT Office.

<!-- section us-il-effingham/code/613 -->
<a name="613"></a>

## 4.8.1 Persons Affected.

<sub>[us-il-effingham/code/613](#613)</sub>

This policy applies to all City of Effingham employees, contractors, consultants, City Council, and any other end user utilizing VPNs to access the City of Effingham internal network.

<!-- section us-il-effingham/code/614 -->
<a name="614"></a>

## 4.8.2 Connectivity.

<sub>[us-il-effingham/code/614](#614)</sub>

Approved City of Effingham employees and authorized third parties (customers, vendors, etc.) may utilize the benefits of VPNs, which are a "user managed" service. This means that the user is responsible for selecting an Internet Service Provider (ISP), coordinating installation, installing any required software, and paying associated fees.

<!-- section us-il-effingham/code/615 -->
<a name="615"></a>

## 4.8.3 Requirements.

<sub>[us-il-effingham/code/615](#615)</sub>

It is the responsibility of employees with VPN privileges to ensure that unauthorized users are not allowed access to City of Effingham internal network by protecting any devices used to connect to the City's internal network.

VPN authentication is to be controlled using either a multi-factor authentication (MFA) one-time password provided by an approved authenticator app or another physical token based MFA device, or a public/private key authentication with a strong passphrase. The method of authentication will be approved by the IT Office and provided to the employee when they are provisioned credentials and other information about the VPN connection.
When actively connected to the corporate network, VPNs will force all traffic to and from the client device over the VPN tunnel (known as a full-tunnel): all other traffic will be dropped.

Dual (split) tunneling is NOT permitted; only one network connection is allowed. VPN gateways will be set up and managed by the IT Office.

All computers connected to the City of Effingham internal network via VPN or any other technology must use the most up-to-date EDR/XDR software that has been approved by the IT Office, including personal computers.

VPN users will be automatically disconnected from City of Effingham's internal network after thirty (30) minutes of inactivity. The user must then login again to reconnect to the network. Pings or other artificial network processes MUST NOT be used to keep the connection open.

The VPN concentrator is limited to an absolute connection time of 24 hours. Users of computers that are not City-owned equipment must configure the equipment to comply with the City of Effingham's VPN and Network policies. Only City of Effingham-approved VPN clients may be used.

By using VPN technology with personal equipment, users must understand that their machines are a de facto extension of City of Effingham's internal network, and as such are subject to the same rules and regulations that apply to City of Effingham-owned equipment, i.e., their machines must be configured to comply with the City of Effingham's IT security policies.

<!-- section us-il-effingham/code/616 -->
<a name="616"></a>

## 4.9.1 Reasons for Retention.

<sub>[us-il-effingham/code/616](#616)</sub>

The City of Effingham retains only the data that is necessary to effectively conduct its business operations and activities, and to remain compliant with applicable laws and regulations.

Reasons for data retention include:

- 4.9.1.1 Providing ongoing services to registered users, customer, and clients
- 4.9.1.2 Compliance with applicable laws and regulations associated with financial reporting by the City of Effingham
- 4.9.1.3 Compliance with applicable labor, tax, and immigration laws
- 4.9.1.4 Other regulatory requirements
- 4.9.1.5 Compliance with industry standards certification
- 4.9.1.6 Investigation of a security incident
- 4.9.1.7 Restoration of data from a security incident
- 4.9.1.8 Intellectual property preservation
- 4.9.1.9 Defense against potential litigation

<!-- section us-il-effingham/code/617 -->
<a name="617"></a>

## 4.9.2 Data Retained.

<sub>[us-il-effingham/code/617](#617)</sub>

The City of Effingham has set the following specifications for types of data that shall be retained:

<!-- section us-il-effingham/code/618 -->
<a name="618"></a>

## 4.9.2.1

<sub>[us-il-effingham/code/618](#618)</sub>

Website registered and non-registered guest's data will be retained as long as necessary to provide the service requested/initiated through the City of Effingham website, unless in the case that any registered or non-registered user requests that their collected personally identifiable information (PII) be deleted. In such a case, any PII data associated with the requesting party will be deleted as soon as feasibly possible.

<!-- section us-il-effingham/code/619 -->
<a name="619"></a>

## 4.9.2.2

<sub>[us-il-effingham/code/619](#619)</sub>

Any IDs or tokens provided by the financial payment gateway provider to identify a user or process recurring payments will be stored in a database field encrypted with AES-CBC with a 256-bit key and 128-bit initialization vector (IV).

<!-- section us-il-effingham/code/620 -->
<a name="620"></a>

## 4.10.1 Daily Backups.

<sub>[us-il-effingham/code/620](#620)</sub>

Backup software shall be scheduled to run nightly to capture all incremental backup data from the previous day. Backup logs are to be reviewed to verify that the backup was successfully completed.

<!-- section us-il-effingham/code/621 -->
<a name="621"></a>

## 4.10.2 Monthly Backups.

<sub>[us-il-effingham/code/621](#621)</sub>

One full copy of "off-site" backup data shall be properly labeled and stored in a secure location other than the City of Effingham's premises at the end of each month. In case of a disaster, these off-site backups should be available for retrieval. This off-site location shall be specified by the IT Office.

<!-- section us-il-effingham/code/622 -->
<a name="622"></a>

## 4.10.3 Physical Backups.

<sub>[us-il-effingham/code/622](#622)</sub>

Data on hard drives will be backed up daily, and mobile devices shall be brought in to be backed up on a weekly basis or as soon as practical if on an extended travel arrangement.

<!-- section us-il-effingham/code/623 -->
<a name="623"></a>

## 4.10.4 Documentation.

<sub>[us-il-effingham/code/623](#623)</sub>

Written documentation shall be maintained and updated that are relevant to each specific personnel role in the backup procedure. These instructions shall be provided to each personnel as a reference to their role and responsibilities as they pertain to backups.

<!-- section us-il-effingham/code/624 -->
<a name="624"></a>

## 4.10.5 Backup Configuration.

<sub>[us-il-effingham/code/624](#624)</sub>

Backup services shall be enabled on any cloud infrastructure / VPS infrastructure used by City of Effingham. The minimum backup configuration is as follows:

<!-- section us-il-effingham/code/625 -->
<a name="625"></a>

## 4.10.5.1

<sub>[us-il-effingham/code/625](#625)</sub>

Cloud-server backup snapshots shall be configured to maintain one full backup of each server separately at least once per week. These weekly backups shall be maintained for at least 2 months.

<!-- section us-il-effingham/code/626 -->
<a name="626"></a>

## 4.10.5.2

<sub>[us-il-effingham/code/626](#626)</sub>

Each month, one full backup snapshot will be maintained as a long-term backup. Each long-term backup shall be maintained for at least one year.

Backup restoration process shall be tested regularly

<!-- section us-il-effingham/code/627 -->
<a name="627"></a>

## 4.11.1 Items Covered.

<sub>[us-il-effingham/code/627](#627)</sub>

Mobile computing and storage devices include, but are not limited to: laptop computers, plug-ins, Universal Serial Bus (USB) port devices, Compact Discs (CDs), Digital Versatile Discs (DVDs), flash drives (also known as a "thumb-drive"), smartphones, tablets, wireless networking cards, and any other existing or future mobile computing or storage device, either personally owned or City of Effingham owned, that may connect to or access the information systems at the City.

<!-- section us-il-effingham/code/628 -->
<a name="628"></a>

## 4.11.2 Risks.

<sub>[us-il-effingham/code/628](#628)</sub>

Mobile computing and storage devices are easily lost or stolen, presenting a high risk for unauthorized access and introduction of malicious software to the network at the City of Effingham. These risks must be mitigated to acceptable levels as described below:

<!-- section us-il-effingham/code/629 -->
<a name="629"></a>

## 4.11.2.1

<sub>[us-il-effingham/code/629](#629)</sub>

Under no circumstances should confidential or sensitive information be copied to a USB flash drive or other unencrypted device. Files that must be transferred between devices may be transferred via a direct e-mail or by an approved cloud-storage service via a protected URL link to the resource that requires authentication.

<!-- section us-il-effingham/code/630 -->
<a name="630"></a>

## 4.11.2.2

<sub>[us-il-effingham/code/630](#630)</sub>

If files are stored on a removable hard-disk or network attached storage (NAS) device, the device must be a self-encrypting device (SED) that is capable of encrypting all stored data with an AES algorithm that uses 256-bit key strength unless otherwise approved by IT management.

<!-- section us-il-effingham/code/631 -->
<a name="631"></a>

## 4.11.3 Encryption.

<sub>[us-il-effingham/code/631](#631)</sub>

Portable computing devices and portable electronic storage media that contain confidential or sensitive City of Effingham information must use encryption to protect the data while it is being stored.

<!-- section us-il-effingham/code/632 -->
<a name="632"></a>

## 4.11.4 Database.

<sub>[us-il-effingham/code/632](#632)</sub>

Databases or portions thereof, which reside on the network at the City of Effingham, shall not be downloaded to mobile computing or storage devices.

<!-- section us-il-effingham/code/633 -->
<a name="633"></a>

## 4.11.5 Minimum Requirements.

<sub>[us-il-effingham/code/633](#633)</sub>

Report lost or stolen mobile computing and storage devices to the IT Office. Non City-owned devices that may connect to the City of Effingham internal network must first be approved by the IT Office.

---

<!-- section us-il-effingham/code/634 -->
<a name="634"></a>

## 1.1 Electronic commerce.

<sub>[us-il-effingham/code/634](#634)</sub>

Electronic financial services delivered via electronic means including, but not limited to, the Internet or other electronic delivery vehicles.

Specific examples of e-commerce activities include:

<!-- section us-il-effingham/code/635 -->
<a name="635"></a>

## 1.1.1 Internet/world wide web services

<sub>[us-il-effingham/code/635](#635)</sub>

- Email inquiries and responses
- Publishing of general information on City of Effingham website

<!-- section us-il-effingham/code/636 -->
<a name="636"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/636](#636)</sub>

- Data entry or verification by staff on a vendor's data processing system
- File transfers of user information for direct mail projects or statement generation

<!-- section us-il-effingham/code/637 -->
<a name="637"></a>

## 1.1.2 Web account access

<sub>[us-il-effingham/code/637](#637)</sub>

- Viewing loan transaction history and balances
- Transferring funds between accounts, transfers to other financials, or Person to Person Transfers (PTP)
- Requesting a check withdrawal from a share or loan
- Applying for City of Effingham services through applications or forms
- E-mail statements
- Electronic retrieval of check copies
- E-alerts

<!-- section us-il-effingham/code/639 -->
<a name="639"></a>

## 1.2 Encryption

<sub>[us-il-effingham/code/639](#639)</sub>

The conversion of data into a form, called a cipher text, which cannot be easily understood by unauthorized people.

<!-- section us-il-effingham/code/640 -->
<a name="640"></a>

## 1.3 Authentication

<sub>[us-il-effingham/code/640](#640)</sub>

The process of determining whether someone or something is, in fact, who or what it is declared to be. Depending on the transactions, a more stringent authentication process may be required.

<!-- section us-il-effingham/code/641 -->
<a name="641"></a>

## 1.4 Firewall

<sub>[us-il-effingham/code/641](#641)</sub>

Any hardware and/or software designed to examine network traffic using policy statements (ruleset) to block unauthorized access while permitting authorized communications to or from a network or electronic equipment.

<!-- section us-il-effingham/code/642 -->
<a name="642"></a>

## 2. Overview

<sub>[us-il-effingham/code/642](#642)</sub>

The City of Effingham recognizes the importance of electronic commerce (e-commerce) activities to its operations. The City of Effingham is committed to using e-commerce activities in a cost-effective manner that promotes accuracy, safety, security, and efficiency. These activities bring automation and efficiency to traditional manual tasks and allow quicker access to information resulting in improved user service. Additionally, all commerce that involves the Payment Card Industry (PCI), i.e. credit/debit card, data will comply with all City of Effingham IT security policies.

<!-- section us-il-effingham/code/643 -->
<a name="643"></a>

## 3. Purpose

<sub>[us-il-effingham/code/643](#643)</sub>

This e-commerce policy is to be used as both a guideline and an overview in the management of City of Effingham's electronic services.

<!-- section us-il-effingham/code/644 -->
<a name="644"></a>

## 4. Policy

<sub>[us-il-effingham/code/644](#644)</sub>

The City of Effingham is committed to enhancing services through the use of many forms of e-commerce activities. Electronic commerce activities include City of Effingham's web site, email, telephone access system, ACH transactions, ATM system, online bill payment, and home banking services. They also include business-to-business
transactions where interaction is conducted electronically between City of Effingham and its business partners using the Internet as the communications network. It is the practice of the City of Effingham to safeguard user data at all times, including the processing of e-commerce transactions. Information must be protected at both the sending and receiving ends of each transaction. To accomplish this, there are several levels of protection applied to e-commerce activities.

4.1 Encryption. Encrypting transactions provides security by ensuring that no portion of a transaction is readable except by the parties at each end of the transmission. This ensures that data can be transmitted securely without concern that another party could intercept all or part of the transaction. Encryption also makes certain that the transaction is not tampered with as it routes from point to point and data is received exactly as it was sent. The City of Effingham will use a minimum of 128b encryption. This also applies to vendors that host City of Effingham user data.

4.2 Authentication. After a secure connection is established, the initiating party must prove his/her identity prior to conducting the transaction. This is typically handled with user IDs or account numbers, along with password or PIN combinations. Additionally, encryption certificates are also employed to validate the authenticity of both servers and users. System administrators control system access by assigning users different levels of access for applications and data. These access levels are determined by senior management and are specific to each job function. This ensures that access to applications and specific types of transactions are only granted as job functions require.

4.3 Multi-factor Authentication (MFA). For online banking, MFA offers more than one form of authentication to verify the legitimacy of a transaction. The layered defense makes it more difficult for an unauthorized person to gain access.

4.4 Firewalls. The City of Effingham will deploy and utilize firewalls as necessary to protect internal systems from threats originating from the Internet, as well as those that might be present when connecting to vendors' networks. Firewall operating systems and configurations will be reviewed periodically to ensure maximum protection. An audit log will be maintained, tracking all attempts to access un-configured (blocked) services. Firewalls and other access devices will be used, as needed, to limit access to sites or services that are deemed inappropriate or non-corporate in nature. Vendor hosted solution firewalls will be reviewed prior to implementation.

4.5 Network Traffic Rules and Restrictions.

4.5.1 Intra-network traffic is subject to distinct operating rules and restrictions. Through the use of firewall technology, outside parties are directed only to approved, internal resources. An example of this is web page services that allow certain types of traffic from the Internet (web page browsing) but have other types of traffic blocked (i.e. administrative tasks). This strategy dramatically reduces the risk of any party gaining unauthorized access to a protected server.

<!-- section us-il-effingham/code/645 -->
<a name="645"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/645](#645)</sub>

4.5.2 The internal network is also protected from virus attacks through the use of network-level EDR/XDR software that is updated automatically on a regular basis. These regular updates are loaded automatically to each PC, as they are available. This provides the most up to date virus protection and security available. E-mail is also scanned prior to delivery, reducing the potential of a virus entering the network in this manner.

<!-- section us-il-effingham/code/646 -->
<a name="646"></a>

## 4.6 Physical Site Security/R.

<sub>[us-il-effingham/code/646](#646)</sub>

4.6.1 The entire IT Office is protected by a card access entry system allowing only authorized personnel into the Department. Sensitive data, hardware, and software are secured in the City of Effingham data center, which is secured with a card access entry point and is monitored throughout the day by IT staff. Access to the data center is further limited to a small number of authorized personnel. It is City of Effingham's practice to change administrative passwords and immediately remove card access privileges after any change in IT staff.

4.6.2 In addition to on-site storage of data, City of Effingham stores overnight backups of critical systems data and replicated Storage Area Network (SAN) storage to a secure, off-site location. This ensures that data is available in the event of a disaster or other critical situation.

<!-- section us-il-effingham/code/647 -->
<a name="647"></a>

## 4.7 Staff Training and Review.

<sub>[us-il-effingham/code/647](#647)</sub>

IT staff receives training and reviews all procedures at least annually or as major system additions or changes are implemented.

<!-- section us-il-effingham/code/648 -->
<a name="648"></a>

## 4.8 User Password Maintenance/R.

<sub>[us-il-effingham/code/648](#648)</sub>

Staff passwords, on the host data processing system, expire after 45 or 90 days, forcing users to modify their passwords. This control, along with a strict City of Effingham policy prohibiting users from sharing or disclosing their passwords, is intended to prohibit unauthorized access to systems and data. After receiving a change in status from the Human Resources Department or other management team users, IT staff immediately removes user access codes from appropriate systems.

<!-- section us-il-effingham/code/649 -->
<a name="649"></a>

## 4.9 Expert Assistance.

<sub>[us-il-effingham/code/649](#649)</sub>

The City of Effingham recognizes that e-commerce security issues change daily. New threats to security, safety, and accuracy appear daily and system vendors publish updates and patches regularly to eliminate the threat. To assist in the ongoing maintenance of key components of system security, the City will engage, at a regularly scheduled interval, in consulting and audit oversight with a nationally recognized leader in the area of e-commerce security. This vendor may also provide technical assistance as new e-commerce related features are added to the system to ensure the continued safety and security of existing systems.

<!-- section us-il-effingham/code/650 -->
<a name="650"></a>

## 4.10 Communications Network.

<sub>[us-il-effingham/code/650](#650)</sub>

The City employs the use of several types of data communication lines including dial-up phone lines, direct point-to-point circuits, and other private and public network connections. Data transmissions are secured, encrypted, and/or password protected, as needed.
4.11 Response Program. In the event the City of Effingham suspects or detects that unauthorized individuals have gained access to user information systems, the City will report such actions to appropriate regulatory and law enforcement agencies according to the City's information security response procedures.

ENDPOINT/EXTENDED DETECTION AND RESPONSE

1. Definitions.

1.1 Virus. A program that attaches itself to an executable file or vulnerable application and delivers a payload that ranges from annoying to extremely destructive. A file virus executes when an infected file is accessed. A macro virus infects the executable code embedded in Microsoft Office programs that allows users to generate macros.

1.2 Trojan Horse. Destructive programs, usually viruses or worms, which are hidden in an attractive or innocent looking piece of software, such as a game or graphics program. Victims may receive a Trojan Horse program by e-mail or removable media, often from another unknowing victim, or may be urged to download a file from a website or download site.

1.3 Worm. A program that makes copies of itself elsewhere in a computing system. These copies may be created on the same computer or may be sent over networks to other computers. Some worms are security threats using networks to spread themselves against the wishes of the system owners and disrupting networks by overloading them. A worm is similar to a virus in that it makes copies of itself, but different in that it need not attach to particular files or sectors at all.

1.4 Spyware. Programs that install and gather information from a computer without permission and reports the information to the creator of the software or to one or more third parties.

1.5 Malware. Short for malicious software, a program or file that is designed to specifically damage or disrupt a system, such as a virus, worm, or a Trojan horse.

1.6 Adware. Programs that are downloaded and installed without user's consent or bound with other software to conduct commercial advertisement propaganda through pop-ups or other ways, which often lead to system slowness or exception after installing.

1.7 Keyloggers. A computer program that captures the keystrokes of a computer user and stores them. Modern keyloggers can store additional information, such as images of the user's screen. Most malicious keyloggers send this data to a third party remotely (such as via email).

1.8 Ransomware. A type of malware that prevents or limits users from accessing their system, either by locking the system's screen or by locking the users' files, unless a ransom is paid.

<!-- section us-il-effingham/code/651 -->
<a name="651"></a>

## 1.9 Server

<sub>[us-il-effingham/code/651](#651)</sub>

A computer program that provides services to other computer programs in the same or other computers. A computer running a server program is frequently referred to as a server, although it may also be running other client (and server) programs.

<!-- section us-il-effingham/code/652 -->
<a name="652"></a>

## 1.10 Security Incident

<sub>[us-il-effingham/code/652](#652)</sub>

In information operations, a security incident is an assessed event of attempted entry, unauthorized entry, or an information attack on an automated information system. It includes unauthorized probing and browsing; disruption or denial of service; altered or destroyed input, processing, storage, or output of information; or changes to information system hardware, firmware, or software characteristics with or without the user's knowledge, instruction, or intent.

<!-- section us-il-effingham/code/653 -->
<a name="653"></a>

## 1.11 E-mail

<sub>[us-il-effingham/code/653](#653)</sub>

Abbreviation for electronic mail, which consists of messages sent over any electronic media by a communications application.

<!-- section us-il-effingham/code/654 -->
<a name="654"></a>

## 2. Overview

<sub>[us-il-effingham/code/654](#654)</sub>

Malware threats must be managed to mitigate downtime realized by City of Effingham’s systems and prevent risk to critical systems and user data. This policy is established to:

<!-- section us-il-effingham/code/655 -->
<a name="655"></a>

## 2.1

<sub>[us-il-effingham/code/655](#655)</sub>

Create prudent and acceptable practices regarding EDR/XDR (Endpoint/Extended Detection and Response) management.

<!-- section us-il-effingham/code/656 -->
<a name="656"></a>

## 2.2

<sub>[us-il-effingham/code/656](#656)</sub>

Define key terms regarding malware and EDR/XDR protection.

<!-- section us-il-effingham/code/657 -->
<a name="657"></a>

## 2.3

<sub>[us-il-effingham/code/657](#657)</sub>

Educate individuals, who utilize City of Effingham system resources, on the responsibilities associated with EDR/XDR protection.

**Note:** The terms virus and malware, as well as EDR/XDR and anti-virus/malware, may be used interchangeably.

<!-- section us-il-effingham/code/658 -->
<a name="658"></a>

## 3. Purpose

<sub>[us-il-effingham/code/658](#658)</sub>

This policy is established to help prevent infection of City of Effingham computers, networks, and technology systems from malware and other malicious code. This policy is intended to help prevent damage to user applications, data, files, and hardware.

<!-- section us-il-effingham/code/659 -->
<a name="659"></a>

## 4. Scope

<sub>[us-il-effingham/code/659](#659)</sub>

This policy applies to all systems connecting to the City of Effingham network for communications, file sharing, etc. This includes, but is not limited to, desktop devices, laptop devices, servers, and any other equipment connecting to the City of Effingham network.

<!-- section us-il-effingham/code/660 -->
<a name="660"></a>

## 5. Policy

<sub>[us-il-effingham/code/660](#660)</sub>

All devices connected to the City of Effingham network and networked resources shall have EDR/XDR software installed and configured so that the virus definition files are current and are routinely and automatically updated. The EDR/XDR software must be actively running on these devices.

The EDR/XDR software must not be disabled or bypassed without IT Office approval, and if approved, will have a documented justification, approved device usage, and a specified date/time at which the protection will be re-enabled. The approved device usage during the disabled/bypassed shall be limited to a narrow scope and shall not be connected to any sensitive/critical organizational data unless absolutely necessary, with documented approval/consent of the risk that is assumed.
The settings for the virus protection software shall not be altered in a manner that will reduce the effectiveness of the software.

The automatic update frequency of the virus protection software shall not be altered to reduce the frequency of updates.

Each file server attached to the City of Effingham network shall utilize City of Effingham IT Office approved virus protection software and shall be set-up to detect and clean viruses that may infect City of Effingham resources.

Each e-mail gateway must utilize City of Effingham IT Office approved e-mail virus and phishing protection software. All files on systems will be scanned periodically for malware.

Every virus that is not automatically cleaned by the virus protection software constitutes a security incident and must be reported to the IT Office. If deemed necessary to prevent propagation across and/or detrimental effects to connected system, the network and/or sensitive data, an infected system may be disconnected from the City of Effingham network until the infection has been removed.

5.1 Users should:

5.1.1 Avoid viruses by NOT opening any files or macros attached to an e-mail from an unknown, suspicious, or untrustworthy source. Delete these attachments immediately then remove them from the Trash or Recycle Bin.

<!-- section us-il-effingham/code/661 -->
<a name="661"></a>

## 5.1.2 Delete spam, chain, or other junk mail without opening or forwarding the item.

<sub>[us-il-effingham/code/661](#661)</sub>

5.1.3 Never download files from unknown or suspicious sources.

<!-- section us-il-effingham/code/662 -->
<a name="662"></a>

## 5.1.4 Always scan removable media (such as a CD or USB from a vendor), regardless of source, for viruses before using it.

<sub>[us-il-effingham/code/662](#662)</sub>

5.1.5 Back-up critical data on a regular basis and store the data in a safe place. Critical City of Effingham data shall be saved to network drives and shall be backed up on a periodic basis. Contact the IT Office for details.

ENTERPRISE ASSET MANAGEMENT POLICY

1. Overview. Enterprise asset management is the process of procuring, identifying, tracking, maintaining, and disposing of an asset owned by an organization of any size/shape/structure (i.e. this policy is not limited to large "enterprise" structured organizations). Managing assets at the enterprise (organizational) level is a difficult problem for an organization of any size. New assets are constantly acquired, others are retired, whereas some assets are simply lost. With work from home becoming more prominent, enterprise assets may disappear from the main enterprise network, only to reappear months later, or never again. There are multiple types of enterprise assets that often need to be managed differently. Enterprises may perform asset management in a manual fashion, may employ a database or spreadsheet, or may use dedicated asset management software.

<!-- section us-il-effingham/code/663 -->
<a name="663"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/663](#663)</sub>

2. **Purpose.** The Enterprise Asset Management Policy provides the processes and procedures for governing the enterprise asset lifecycle while an enterprise is using an asset. An inventory must be created and maintained to support the enterprise's mission. This inventory must be current and reflect the current assets owned and operated by the enterprise.

3. **Scope.** This policy applies to employees, contractors, consultants, City Council, and other end users at the City of Effingham, including all personnel affiliated with third parties who are issued or use assets that are owned or leased by the City of Effingham.

4. **Policy.**

<!-- section us-il-effingham/code/665 -->
<a name="665"></a>

## 4.1.3 IT shall verify the enterprise asset inventory every on a regularly scheduled basis, in compliance with the City inventory process.

<sub>[us-il-effingham/code/665](#665)</sub>

4.2 Discovery.

4.2.1 Any Enterprise asset found on the network, but not included within the inventory must be investigated, as these assets may be unauthorized. This is specifically related to device that connect to the network and/or store data. Accessory devices such as keyboard, mice, monitors are not specifically addressed in this policy, however some organizations may choose to inventory these as well.

4.2.1.1 Assets not owned by the enterprise must be removed from the network unless temporary access is granted by the IT business unit.

4.2.1.2 Assets owned by the enterprise but not kept within the enterprise asset inventory must be added to the inventory.

<!-- section us-il-effingham/code/666 -->
<a name="666"></a>

## 4.2.2 Users are required to connect their enterprise assets to the enterprise network on a weekly basis, where practical.

<sub>[us-il-effingham/code/666](#666)</sub>

4.2.3 Permanently air-gapped systems must be approved by the IT Office

<!-- section us-il-effingham/code/667 -->
<a name="667"></a>

## 4.2.4 The IT Office must address unauthorized assets on a weekly basis at a minimum.

<sub>[us-il-effingham/code/667](#667)</sub>

4.2.5 The IT Office must choose to remove the unauthorized asset from the network, deny the asset from connecting remotely to the network, or quarantine the asset.

4.3 Usage. Refer to the Acceptable Use Policy for further clarification on the use of managed assets.

4.4 Controlled Disposal.

<!-- section us-il-effingham/code/669 -->
<a name="669"></a>

## 4.4.2 IT Office shall make a copy of the user data, as required.

<sub>[us-il-effingham/code/669](#669)</sub>

4.4.3 The IT Office shall be responsible for the secure erasure of the primary memory storage device within the enterprise asset, to include a Certificate of Destruction where applicable.

4.4.4 The IT Office shall be responsible for updating the status of the enterprise asset within all enterprise management systems. The IT Office must also ensure that records are retained in compliance with the Records Retention Policy.

<!-- section us-il-effingham/code/671 -->
<a name="671"></a>

## 4.5.1

<sub>[us-il-effingham/code/671](#671)</sub>

All lost or stolen enterprise assets must be immediately reported to the appropriate department head and the IT Office. If the loss occurs during non-business hours, the reporting party should try to provide an initial alert of the loss to the City, but if that is not possible or prudent, the reporting party shall inform the City immediately upon starting the next business day.

<!-- section us-il-effingham/code/672 -->
<a name="672"></a>

## 4.5.2

<sub>[us-il-effingham/code/672](#672)</sub>

A report must be filed with law enforcement for all enterprise assets assumed stolen.

<!-- section us-il-effingham/code/673 -->
<a name="673"></a>

## 4.5.3

<sub>[us-il-effingham/code/673](#673)</sub>

Lost and stolen enterprise assets must have their access to enterprise data revoked as soon as possible. The enterprise assets must then also be removed from the inventory once the investigation is complete.

<!-- section us-il-effingham/code/674 -->
<a name="674"></a>

## 5.1 Compliance Measurement.

<sub>[us-il-effingham/code/674](#674)</sub>

The information security team shall verify compliance to this policy through various methods, including but not limited to, business tool reports, internal and external audits, and feedback to the policy owner.

<!-- section us-il-effingham/code/675 -->
<a name="675"></a>

## 5.2 Exceptions.

<sub>[us-il-effingham/code/675](#675)</sub>

Any exception to the policy must be approved in advance by the IT Office.

<!-- section us-il-effingham/code/677 -->
<a name="677"></a>

## 7.1 Asset.

<sub>[us-il-effingham/code/677](#677)</sub>

Anything that has value to an organization, including, but not limited to, another organization, person, computing device, information technology (IT) system, IT network, IT circuit, software (both an installed instance and a physical instance), and virtual computing platforms (common in cloud and virtualized computing). Other related hardware (e.g., locks, cabinets, keyboards, mice, monitors, etc...) may be included, however, they do not directly fall under the purview of this policy.

<!-- section us-il-effingham/code/678 -->
<a name="678"></a>

## 7.2 Asset inventory.

<sub>[us-il-effingham/code/678](#678)</sub>

An asset inventory is a register, repository, or comprehensive list of an enterprise’s assets and specific information about those assets.

<!-- section us-il-effingham/code/679 -->
<a name="679"></a>

## 7.3 Asset owner.

<sub>[us-il-effingham/code/679](#679)</sub>

The department, business unit, or individual responsible for an enterprise asset.

<!-- section us-il-effingham/code/680 -->
<a name="680"></a>

## 7.4 Cloud environment.

<sub>[us-il-effingham/code/680](#680)</sub>

A virtualized environment that provides convenient, on-demand network access to a shared pool of configurable resources such as network, computing, storage, applications, and services. There are five essential characteristics to a cloud environment: on-demand self-service, broad network access, resource pooling, rapid elasticity, and measured service. Some services offered through cloud environments include Software as a Service (SaaS), Platform as a Service (PaaS), and Infrastructure as a Service (IaaS).
7.5 Enterprise assets. Assets with the potential to store or process data. For the purpose of this document, enterprise assets include end-user devices, network devices, non-computing/Internet of Things (IoT) devices, and servers in virtual, cloud-based, and physical environments.

7.6 End-user devices. Information technology (IT) assets used among users of an enterprise during work, off-hours, or any other purpose. End-user devices include mobile and portable devices such as laptops, smartphones, and tablets as well as desktops and workstations. For the purpose of this document, end-user devices are a subset of enterprise assets.

7.7 Enterprise asset identifier. Often a sticker or tag with a unique number or alphanumeric string that can be tracked within an enterprise asset inventory.

7.8 Mobile end-user devices. Small, enterprise-issued end-user devices with intrinsic wireless capability, such as smartphones and tablets. Mobile end-user devices are a subset of portable end-user devices, including laptops, which may require external hardware for connectivity. For the purpose of this document, mobile end-user devices are a subset of end-user devices.

7.9 Network devices. Electronic devices required for communication and interaction between devices on a computer network. Network devices include wireless access points, firewalls, physical/virtual gateways, routers, and switches. These devices consist of physical hardware as well as virtual and cloud-based devices. For the purpose of this document, network devices are a subset of enterprise assets.

7.10 Non-computing/Internet of Things (IoT) devices. Devices embedded with sensors, software, and other technologies for the purpose of connecting, storing, and exchanging data with other devices and systems over the internet. While these devices are not used for computational processes, they support an enterprise’s ability to conduct business processes. Examples of these devices include printers, smart screens, physical security sensors, industrial control systems, and information technology sensors. For the purpose of this document, non-computing/IoT devices are a subset of enterprise assets.

7.11 Physical environment. Physical hardware parts that make up a network, including cables and routers. The hardware is required for communication and interaction between devices on a network.

7.12 Portable end-user devices. Transportable, end-user devices that have the capability to wirelessly connect to a network. For the purpose of this document, portable end-user devices can include laptops and mobile devices such as smartphones and tablets, all of which are a subset of enterprise assets.

7.13 Remote devices. Any enterprise asset capable of connecting to a network remotely, usually from public internet. This can include enterprise assets such as end-user devices, network devices, non-computing/Internet of Things (IoT) devices, and servers.

<!-- section us-il-effingham/code/681 -->
<a name="681"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/681](#681)</sub>

7.14 **Servers.** A device or system that provides resources, data, services, or programs to other devices on either a local area network or wide area network. Servers can provide resources and use them from another system at the same time. Examples include web servers, application servers, mail servers, and file servers.

7.15 **User.** Employees (both on-site and remote), third-party vendors, contractors, service providers, consultants, or any other user that operates an enterprise asset.

7.16 **Virtual environment.** Simulates hardware to allow a software environment to run without the need to use a lot of actual hardware. Virtualized environments are used to make a small number of resources act as many with plenty of processing, memory, storage, and network capacity. Virtualization is a fundamental technology that allows cloud computing to work.

<!-- section us-il-effingham/code/682 -->
<a name="682"></a>

## MAGEF9SFILE9999

<sub>[us-il-effingham/code/682](#682)</sub>

Company | 1st- 3rd Characters |
Location/Site/Branch | 4th - 5th Characters |
Network/VLAN/Subnet | 6th Character |
Device Type | 7th Character |
Purpose/Name/Team | 8th – 11th Characters |
Assigned Tag Number | Last 4 Characters |

[1-3] City
[4-5] Location/Site/Branch
[6] Network/VLAN/Subnet
0 - Infrastructure/Management
1 - Sensitive/Critical/Protected
2 - Servers
3 - Data
4 - Voice/Telephony/Video
5 - Printers
6 - Cameras/Security
7 -
8 -
9 - Public/Guest/Untrusted
[7] Device Type (by purpose, not form-factor)
A - AWS/Azure (i.e. Cloud Based)
D - Desktop (Standard End-User Computing Device)
W - Workstation (Power PC, non-standard services/applications)
I - IOT/ICS
K - Kiosk
L - Laptop
H - Hypervisor
M - Virtualized Host (VM running host OS)
N - Network Device (Firewall, Router, Switch, VPN)
P - Printer
S - Server (Traditional Server OR device serving Critical Business Application[s])
V - VOIP/Telephony/Video Conferencing
Z - Other

[8-11] Purpose/Name/Team/Department
[12-15] Magoo SVC Tag (in rare occasions, can provide extension of Purpose/Name/Team/Department for non-tagged devices like VMs)

Server Example: A City has a public facing SFTP file server at their Effingham location
Hostname: MAGEF9SFILE9999

Printer Example: A City has a several Xerox printers at their Terre Haute location
Hostname: DENTH5PXERX8888

Router/Switch/Firewall/VPN Example: This is a City's SonicWall Firewall located at their Annex location, managed by the Network team.
Hostname: JRCSL0NSWFW7777

Router/Switch/Firewall/VPN Example: This is a City's GrandStream POE Switch located at their Annex location, managed by the Network team.
Hostname: JRCSL0NSWPO6666

Computer Examples:
Laptop: Municipality's has an admin Laptop at City Hall
Hostname: COECH3LADM15555

Desktop: City Desktop, working for Sales team at the Companies 2nd Springfield office.
Hostname: CPYS23DSAL14444

Desktop(2): County's "Dispatch 1" for this Dispatch Center located at the Police Dept.
Hostname: CCOPD1DDIS13333

Kiosk Example: City's Kiosk1 at the Effingham Branch
Hostname: PYMED9KKSK12222

Cloud Based VM Example: City hosts a knowledge wiki on a VM in Azure Cloud
Hostname: MAGAW3ASESH1111

FIREWALL POLICY

1. Definitions.

1.1 Firewall. Any hardware and/or software designed to examine network traffic using policy statements (ruleset) to block unauthorized access while permitting authorized communications to or from a network or electronic equipment.

1.2 Firewall configuration. The system setting which affects the operation of a firewall appliance.

<!-- section us-il-effingham/code/683 -->
<a name="683"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/683](#683)</sub>

1.3 **Firewall ruleset.** A set of policy statements or instructions used by a firewall to filter network traffic.

1.4 **Host firewall.** A firewall application that addresses a separate and distinct host, such as a personal computer.

1.5 **Internet Protocol (IP).** Primary network protocol used on the Internet.

1.6 **Network firewall.** A firewall appliance attached to a network for the purpose of controlling traffic flows to and from single or multiple hosts or subnet(s).

1.7 **Network topology.** The layout of connections (links, nodes, etc.) of a computer network.

1.8 **Simple Mail Transfer Protocol (SMTP).** An Internet standard for electronic mail (e-mail) transmission across Internet Protocol (IP) networks.

1.9 **Virtual private network (VPN).** A network that uses a public telecommunication infrastructure, such as the Internet, to provide remote offices or individual users with private, secure access to their organization's network.

2. **Overview.** The City of Effingham operates network firewalls between the Internet and its private internal network to create a secure operating environment for the City of Effingham's computer and network resources. A firewall is just one element of a layered approach to network security.

3. **Purpose.** This policy governs how the firewalls will filter Internet traffic to mitigate the risks and losses associated with security threats to the City of Effingham's network and information systems.

The firewall will (at minimum) perform the following security services:

3.1 Access control between the trusted internal network and untrusted external networks

3.2 Block unwanted traffic as determined by the firewall ruleset

3.3 Hide vulnerable internal systems from the Internet

3.4 Hide information, such as system names, network topologies, and internal user IDs, from the Internet

3.5 Log traffic to and from the internal network

3.6 Provide robust authentication

3.7 Provide virtual private network (VPN) connectivity
4. Policy. All network firewalls, installed and implemented, must conform to the current standards as determined by City of Effingham's IT Office. Unauthorized or non-standard equipment is subject to immediate removal, confiscation, and/or termination of network connectivity without notice. The approach adopted to define firewall rulesets is that all services will be denied by the firewall unless expressly permitted in this policy.

4.1 The firewalls will provide:

4.1.1 Packet filtering: selective passing or blocking of data packets as they pass through a network interface. The most often used criteria are source and destination address, source and destination port, and protocol.

<!-- section us-il-effingham/code/684 -->
<a name="684"></a>

## 4.1.2 Application proxy: every packet is stopped at the proxy firewall and examined and compared to the rules configured into the firewall.

<sub>[us-il-effingham/code/684](#684)</sub>

4.1.3 Stateful Inspection: a firewall technology that monitors the state of active connections and uses this information to determine which network packets to allow through the firewall.

4.2 The firewalls will protect against:

4.2.1 IP spoofing attacks - the creation of IP packets with a forged source IP address with the purpose of concealing the identity of the sender or impersonating another computing system.

4.2.2 Denial-of-Service (DoS) attacks - the goal is to flood the victim with overwhelming amounts of traffic and the attacker does not care about receiving responses to the attack packets.

4.2.3 Any network information utility that would reveal information about the City of Effingham domain. A change control process is required before any firewall rules are modified. Prior to implementation, any involved third party vendor or other involved parties is required to have the modifications approved by the IT Office. All related documentation is to be retained for three (3) years. All firewall implementations must adopt the position of "least privilege" and deny all inbound traffic by default. The ruleset should be opened incrementally to only allow permissible traffic.

4.3 Firewall rulesets and configurations require periodic review to ensure they afford the required levels of protection:

<!-- section us-il-effingham/code/686 -->
<a name="686"></a>

## 4.3.2 All traffic is authorized by Internet Protocol (IP) address and port.

<sub>[us-il-effingham/code/686](#686)</sub>

The IT Office must review all network firewall rulesets and configurations during the initial implementation process and periodically thereafter. Firewall rulesets and configurations must be backed up frequently to alternate storage (not on the same device). Multiple generations must be captured and retained,

<!-- section us-il-effingham/code/687 -->
<a name="687"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/687](#687)</sub>

to preserve the integrity of the data, should restoration be required. Access to rulesets and configurations and backup media must be restricted to those responsible for administration and review.

<!-- section us-il-effingham/code/688 -->
<a name="688"></a>

## 4.4 Responsibilities:

<sub>[us-il-effingham/code/688](#688)</sub>

The IT Office is responsible for implementing and maintaining City firewalls, as well as for enforcing and updating this policy. Logon access to the firewall will be restricted to a primary firewall administrator and designees as assigned. Firewalls will be configured to allow access only on internal/trusted networks. Password construction for the firewall will be consistent with the strong password creation practices outlined in the City of Effingham Password Protection Policy. The specific guidance and direction for information systems security is the responsibility of the IT Office, and this department will manage the City's firewalls and are responsible for the following:

- 4.4.1 Retention of the firewall rules
- 4.4.2 Configuration/Patch Management
- 4.4.3 Backing up the firewalls
- 4.4.4 Review the firewall logs for:
- 4.4.5 System errors
- 4.4.6 Blocked web sites
- 4.4.7 Attacks
- 4.4.8 Sending alerts to the Deputy City Administrator and other relevant management staff users in the event of attacks or system errors that disrupt service.

**Note:** If City of Effingham has contracted with a third party vendor/IT consultant to manage the external firewalls, then this vendor will be responsible for the above described tasks and will send alerts to the City's IT Office in the event of attacks or system errors that disrupt service.

---

<!-- section us-il-effingham/code/689 -->
<a name="689"></a>

## IoT Device Usage Request Form

<sub>[us-il-effingham/code/689](#689)</sub>

Date
_________________________

Manager Name
_________________________

Type of Device
_________________________

Date Needed
_________________________
Describe the need for this device.

<!-- section us-il-effingham/code/690 -->
<a name="690"></a>

## 1.1 Internet of Things (IoT): Refers to network or Internet connected devices such as appliances, thermostats, monitors, sensors, and portable items that can measure, store, and transmit information. The IoT connects billions of devices to the Internet and involves the use of billions of data points, all of which need to be secured.

<sub>[us-il-effingham/code/690](#690)</sub>

1.2 Data points: A discrete unit of information. Any single fact is a data point.
2. Overview. IoT devices may be business oriented, consumer based, or a hybrid of both. The devices may be City provided or employee owned, as addressed in the Personal Device Use Policy.
3. Purpose. The purpose of this policy is to establish a defined IoT structure to ensure that data and operations are properly secured. IoT devices continue making inroads in the business world; therefore, it is necessary for the City of Effingham to have this structure in place.

<!-- section us-il-effingham/code/691 -->
<a name="691"></a>

## 4.1 IoT Device Procurement.

<sub>[us-il-effingham/code/691](#691)</sub>

- IoT devices that are to be used for City operations should be purchased and installed in coordination with the IT Office.
- Employee-owned IoT devices used for business purposes must be used in accordance with the Personal Device Use Policy.
- The use of all IoT devices, whether City provided or employee owned, should be requested via Addendum A, IoT Device Usage Request Form and submitted to the IT Office for approval. Only manager level employees and above may request the usage and/or procurement of IoT devices.

The IT Office is responsible for identifying compatible platforms, purchasing equipment, and supporting organization provided and authorized IoT devices.

<!-- section us-il-effingham/code/693 -->
<a name="693"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/693](#693)</sub>

usage and possible future usage will assist the City in understanding how the characteristics of IoT affect managing cybersecurity and privacy risks, especially in terms of risk response.

It is important for the City to manage cybersecurity and privacy risks of IoT devices versus conventional IT devices, determining how those risk considerations might impact risk management in general, risk response and particularly mitigation, and identifying basic cybersecurity and privacy controls that the City of Effingham may want to consider, adapt, and potentially include in requirements when acquiring IoT devices.

<!-- section us-il-effingham/code/694 -->
<a name="694"></a>

## 1. Definitions.

<sub>[us-il-effingham/code/694](#694)</sub>

1.1 End points: Any user device connected to a network. End points can include personal computers, personal digital assistants, scanners, etc.

1.2 Flow: The traffic that corresponds to a logical connection between two processes in the network.

1.3 IP: Internet Protocol is the method or protocol by which data is sent from one computer to another on the Internet.

1.4 Packet: The unit of data that is routed between an origin and a destination on the Internet or any other packet-switched network.

<!-- section us-il-effingham/code/695 -->
<a name="695"></a>

## 2. Overview.

<sub>[us-il-effingham/code/695](#695)</sub>

Most components of the IT infrastructure at the City of Effingham are capable of producing logs which chronicle their activity over time. These logs often contain very detailed information about the activities of applications and the layers of software and hardware that support those applications. Logging from critical systems, applications, and services can provide key information and potential indicators of compromise and is critical to possess for forensics analysis.

<!-- section us-il-effingham/code/696 -->
<a name="696"></a>

## 3. Purpose.

<sub>[us-il-effingham/code/696](#696)</sub>

Log management can be of great benefit in a variety of scenarios, with proper management, to enhance security, system performance, resource management, and regulatory compliance. The IT Office will perform a periodic risk assessment to determine what information may be captured from the following:

3.1 Access - who is using services.

3.2 Change Monitoring - how and when services were modified.

3.3 Malfunction - when services fail.

3.4 Resource Utilization - how much capacity is used by services.

3.5 Security Events - what activity occurred during an incident, and when.

3.6 User Activity - what people are doing with services.
4. Policy.

4.1 Log generation. Depending on the volume of activity and the amount of information in each log entry, logs have the potential of being very large. Information in logs often cannot be controlled by application, system, or network administrators, so while the listed items are highly desirable, they should not be viewed as absolute requirements.

4.2 Application logs. Application logs identify what transactions have been performed, at what time, and for whom. Those logs may also describe the hardware and operating system resources that were used to execute that transaction.

4.3 System logs. System logs for operating systems and services, such as web, database, authentication, print, etc., provide detailed information about their activity and are an integral part of system administration. When related to application logs, they provide an additional layer of detail that is not observable from the application itself. Service logs can also aid in intrusion analysis when an intrusion bypasses the application itself. Change management logs, that document changes in the IT or business environment, provide context for the automatically generated logs.

Other sources, such as physical access or surveillance logs, can provide context when investigating security incidents. Client workstations also generate system logs that are of interest, particularly for local authentication, malware detection, and host-based firewalls.

4.4 Network logs. Network devices, such as firewalls, intrusion detection/prevention systems, routers, and switches are generally capable of logging information. These logs have value of their own to network administrators, but they also may be used to enhance the information in application and other logs.

Many components of the IT infrastructure, such as routers and network-based firewalls, generate logs. All the logs have potential value and should be maintained. These logs typically describe flows of information through the network, but not the individual packets contained in that flow.

Other components for the network infrastructure, such as Dynamic Host Configuration Protocol (DHCP) and Domain Name System (DNS) servers, provide valuable information about network configuration elements, such as IP addresses, that change over time.

4.5 Time synchronization. One of the important functions of a log management infrastructure is to relate records from various sources by time. Therefore, it is important that all components of the IT infrastructure have synchronized clocks. The City of Effingham uses Network Time Protocol (NTP) for time synchronization.

4.6 Use of log information. Logs often contain information that, if misused, could represent an invasion of the privacy of the users of the City IT system. While it is necessary for IT Office to perform regular collection and monitoring of these logs, this activity should be done in the least invasive manner.

<!-- section us-il-effingham/code/697 -->
<a name="697"></a>

## 4.7 Baseline behavior

<sub>[us-il-effingham/code/697](#697)</sub>

It is essential that a baseline of activity, within the IT infrastructure, be established and tracked as it changes over time. Understanding baseline behavior allows for the detection of anomalous behavior, which could indicate a security incident or a change in normal usage patterns. Procedures will be in place to ensure that this information is reviewed on a regular and timely basis.

<!-- section us-il-effingham/code/698 -->
<a name="698"></a>

## 4.8 Investigation

<sub>[us-il-effingham/code/698](#698)</sub>

When an incident occurs, various ad hoc questions will need to be answered. These incidents may be security related, or they may be due to a malfunction, a change in the IT infrastructure, or a change in usage patterns. Whatever the cause of the incident, it will be necessary to retrieve and report log records. Thresholds shall be established that dictate what level of staff or management response is required for any given log entry or group of entries and detailed in a procedure.

<!-- section us-il-effingham/code/699 -->
<a name="699"></a>

## 4.9 Log record life-cycle management

<sub>[us-il-effingham/code/699](#699)</sub>

When logs document or contain valuable information related to activities of the City of Effingham’s information resources or the people who manage those resources, they are City of Effingham administrative records, subject to the requirements of City to ensure that they are appropriately managed and preserved and can be retrieved as needed.

<!-- section us-il-effingham/code/700 -->
<a name="700"></a>

## 4.10 Retention

<sub>[us-il-effingham/code/700](#700)</sub>

To facilitate investigations, as well as to protect privacy, the retention of log records should be well defined to provide an appropriate balance among the following:

<!-- section us-il-effingham/code/702 -->
<a name="702"></a>

## 4.10.3 The cost of retaining the records.

<sub>[us-il-effingham/code/702](#702)</sub>

Care should be taken not to retain log records that are not needed. The cost of long-term retention can be significant and could expose the City of Effingham to high costs of retrieving and reviewing the otherwise unneeded records in the event of litigation.

<!-- section us-il-effingham/code/703 -->
<a name="703"></a>

## 4.11 Log management infrastructure

<sub>[us-il-effingham/code/703](#703)</sub>

A log management infrastructure will be established to provide common management of log records. To facilitate the creation of log management infrastructures, system-wide groups will be established to address the following issues:

<!-- section us-il-effingham/code/705 -->
<a name="705"></a>

## 1.1 Virtual Private Network (VPN)

<sub>[us-il-effingham/code/705](#705)</sub>

A private network that extends across a public network or internet. It enables users to send and receive data across shared or public
networks as if their computing devices were directly connected to the private network. Some VPNs allow employees to securely access a corporate intranet while located outside the office.

1.2 User Authentication: A method by which the user of a system can be verified as a legitimate user independent of the computer or operating system being used.

1.3 Multi-Factor Authentication: A method of computer access control in which a user is granted access only after successfully presenting several separate pieces of evidence to an authentication mechanism - typically at least two of the following categories:

- Knowledge (something they know)
- Possession (something they have)
- Inherence (something they are)

1.4 Dual Homing: Having concurrent connectivity to more than one network from a computer or network device. Examples include:

- Being logged into the corporate network via a local Ethernet connection, and dialing into an Internet Service Provider (ISP)
- Being on a City of Effingham provided remote access home network, and connecting to another network, such as a spouse's remote access
- Configuring an Integrated Services Digital Network (ISDN) router to dial into City Of Effingham and an ISP, depending on packet destination

1.5 DSL: Digital Subscriber Line (DSL) is a form of high-speed Internet access competing with cable modems. DSL works over standard phone lines and supports data speeds of over 2 Mbps downstream (to the user) and slower speeds upstream (to the Internet).

1.6 ISDN: There are two flavors of ISDN: BRI and PRI. BRI is used for home/office/remote access. BRI has two "Bearer" channels at 64kb (aggregate 128kb) and 1 D channel for signaling information.

1.7 Remote Access: Any access to the City's network through a non-City of Effingham controlled network, device, or medium.

1.8 Split-tunneling: Simultaneous direct access to a non-City of Effingham network (such as the Internet, or a home network) from a remote device (PC, PDA, WAP phone, etc.) while connected into the City network via a Virtual Private network (VPN) tunnel. VPN is a method for accessing a remote network via "tunneling" through the Internet.

1.9 IPSec Concentrator: A device in which VPN connections are terminated.

1.10 Cable Modem: Cable companies provide Internet access over Cable TV coaxial cable. A cable modem accepts this coaxial cable and can receive data from the Internet at over 1.5 Mbps.

<!-- section us-il-effingham/code/706 -->
<a name="706"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/706](#706)</sub>

1.11 CHAP: Challenge Handshake Authentication Protocol is an authentication method that uses a one-way hashing function. Data Link Connection Identifier (DLCI) is a unique number assigned to a Permanent Virtual Circuit (PVC) end point in a frame relay network. DLCI identifies a particular PVC endpoint within a user's access channel in a frame relay network and has local significance only to that channel.

2. Overview. This policy is designed to protect the City of Effingham's electronic information from being inadvertently compromised by authorized personnel connecting to the City's network locally and remotely via VPN.

3. Purpose. The purpose of this policy is to define standards for connecting to the City of Effingham's network from any host. These standards are designed to minimize the potential exposure to the City from damages, which may result from unauthorized use of City of Effingham resources. Damages include the loss of sensitive or confidential data, intellectual property, damage to public image, damage to critical City of Effingham internal systems, etc. Remote access implementations that are covered by this policy include, but are not limited to, dial-in modems, ISDN, DSL, VPN, SSH, and cable modems, etc.

4. Scope. This policy applies to all City of Effingham employees, City Council, contractors, vendors, and any other user with a computer or workstation used to connect to the City of Effingham network. This policy applies to remote access connections used to do work on behalf of City of Effingham, including reading or sending email and viewing intranet resources.

5. Policy.

5.1 Network Security.

- Users are permitted to use only those network addresses assigned to them by the IT Office.

- All remote access to the City's IT system will either be through a secure VPN connection on a City of Effingham-owned device that has up-to-date EDR/XDR (Endpoint/Extended Detection and Response) software, or on approved mobile devices (see the City of Effingham Owned Mobile Device Acceptable Use Policy and the Personal Device Acceptable Use Policy).

- Remote users may connect to the City's Information Systems using only protocols approved by the IT Office. Users inside the City of Effingham firewall may not be connected to the City's network at the same time a remote connection is used to an external network.

- Users must not extend or re-transmit network services in any way. This means a user must not install a router, switch, hub, or wireless access point to the City of Effingham network without City of Effingham IT approval.
- Users must not install network hardware or software that provides network services without City of Effingham IT Office approval. Non-City of Effingham computer systems that require network connectivity must be approved by the IT Office.

- Users must not download, install, or run security programs or utilities that reveal weaknesses in the security of a system. For example, City of Effingham users must not run password cracking programs, packet sniffers, network mapping tools, or port scanners while connected in any manner to the City of Effingham network infrastructure. Only the IT Office is permitted to perform these actions.

- Users are not permitted to alter network hardware in any way.

5.2 Remote Access. It is the responsibility of City of Effingham users with remote access privileges to the City network, to ensure that their remote access connection is given the same consideration as the user's on-site connection to City of Effingham.

General access to the Internet through the City of Effingham network is permitted for employees who have flat-rate services and only for business purposes. City of Effingham employees are responsible to ensure that they:

- Do not violate any City of Effingham policies

- Do not perform illegal activities

- Do not use the access for outside business interests

City of Effingham employees bear responsibility for the consequences should access be misused.

Employees are responsible for reviewing the following topics (listed elsewhere in this policy) for details of protecting information when accessing the corporate network via remote access methods and acceptable use of City of Effingham's network:

- Virtual Private Network (VPN)

- Wireless Communications

Dial-in modem usage is not a supported or acceptable means of connecting to the City of Effingham network.

<!-- section us-il-effingham/code/707 -->
<a name="707"></a>

## 5.2.1 Requirements. Secure remote access must be strictly controlled. Control will be enforced with Multi-Factor Authentication (MFA).

<sub>[us-il-effingham/code/707](#707)</sub>

City of Effingham employees, volunteers/directors, and contractors should never provide their login or email password to anyone, including family users.

City of Effingham employees, volunteers/directors, and contractors with remote access privileges:

- Must ensure that their computer, which is remotely connected to the City of Effingham's network, is not connected to any other network at the same time, with the exception of personal networks that are under the complete control of the user.

<!-- section us-il-effingham/code/708 -->
<a name="708"></a>

## ADMINISTRATION

<sub>[us-il-effingham/code/708](#708)</sub>

- Must not use non-City of Effingham email accounts (i.e. Hotmail, Yahoo, AOL), or other external resources to conduct City of Effingham business, thereby ensuring that employee business is never confused with personal business.

- Reconfiguration of a home user's equipment for split-tunneling or dual homing is not permitted at any time.

- For remote access to City of Effingham hardware, all hardware configurations must be approved by the IT Office.

- All hosts that are connected to City internal networks, via remote access technologies, must use up-to-date, EDR/XDR software applicable to that device or platform.

- Organizations or individuals who wish to implement non-standard remote access solutions to the City of Effingham production network must obtain prior approval from the IT Office.

<!-- section us-il-effingham/code/709 -->
<a name="709"></a>

## 5.3 Virtual Private Network (VPN)

<sub>[us-il-effingham/code/709](#709)</sub>

The purpose of this section is to provide guidelines for Remote Access IPSec or L2TP Virtual Private Network (VPN) connections to the City of Effingham corporate network. This applies to implementations of VPN that are directed through an IPSec Concentrator.

Approved City of Effingham employees, City Council, and authorized third parties (customers, vendors, etc.) may utilize the benefit of a VPN on a City of Effingham device, which is a "user managed" service. This means that the user is responsible for selecting an Internet Service Provider (ISP), coordinating installation, and paying associated fees.

The following guidelines will also apply:

- It is the responsibility of the user with VPN privileges to ensure that unauthorized users are not allowed access to City of Effingham internal networks.

- VPN use is controlled using a multi-factor authentication paradigm.

- When actively connected to the corporate network, VPNs will force all traffic to and from the PC over the VPN tunnel; all other traffic will be dropped.

- VPN gateways will be set up and managed by the IT Office.

- All computers connected to City internal networks via VPN or any other technology must use up-to-date, EDR/XDR software applicable to that device or platform.

- VPN users will be automatically disconnected from the City of Effingham's network after thirty (30) minutes of inactivity. The user must then log-on again to reconnect to the network. Pings or other artificial network processes are not to be used to keep the connection open.

- The VPN concentrator is limited to an absolute connection time of 24 hours.
- To ensure protection from viruses, as well as protection of user data, only City of Effingham-owned equipment or non-City of Effingham devices in accordance with the Personal Device Use Policy will have VPN and remote access.

- Only IT Office approved VPN clients may be used.

- By using VPN technology, users must understand that their machines are an extension of the City's network and as such are subject to the same rules and regulations, as well as monitoring for compliance with this policy.

5.3.1 VPN Encryption and Authentication. All computers with wireless LAN devices must utilize a City of Effingham approved VPN configured to drop all unauthenticated and unencrypted traffic and will be provisioned with split-tunneling disabled. As with all City of Effingham computers, Windows or other OS and/or browser Internet proxy settings will be enabled to effectively route Internet access to the device through City of Effingham firewalls and Internet filters. To comply with this policy, wireless implementations must maintain point to point hardware encryption of at least 128 bits, support a hardware address that can be registered and tracked (i.e. a MAC address), and support and employ strong user authentication, which checks against an external database such as TACACS+, iDiTJS, or something similar. Any deviation from this practice will be considered on a case-by-case basis.

5.3.2 VPN Approval, Acceptable Use Review and Acceptance. Approval from a staff director or higher authority is required for a user's VPN access account creation. An acceptable use form is attached to the VPN procedure maintained by Information Technology and shall be reviewed and signed by each approved user to acknowledge having read and understood the policy (see Exhibit A). This form shall in turn be approved, collected, and retained by IT management prior to the user's VPN account use.

5.4 Wireless Communications. Access to City of Effingham networks is permitted on wireless systems that have been granted an exclusive waiver by IT for connectivity to City of Effingham's networks. This section covers any form of wireless communication device capable of transmitting packet data. Wireless devices and/or networks without any connectivity to City of Effingham's networks do not fall under the review of this policy.

5.4.1 Register Access Points and Cards. All wireless Access Points/Base Stations connected to the City network must be registered and approved by the IT Office. If they are installed in City PCs, all wireless Network Interface Cards (i.e. PC cards) used in corporate laptop or desktop computers must be registered with the IT Office.
