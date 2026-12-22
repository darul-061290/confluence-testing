# [svn] Global - AZCG (Labview) Installation Issue

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011344>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011344 |
| Sys ID | e46f66c1839f1e5002cb9ff16daad3a7 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Device Apps Store |
| Service offering | LabVIEW |
| Workflow state | Published |
| Published | 2025-01-28T00:00:00 |
| Valid to | 2026-01-23T00:00:00 |
| Author | Joseph Vito |
| Views / uses | 0.0 / 111.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Device Apps Store, LabVIEW, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global -  AZCG (Labview) Installation Issue**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | **IT Service Desk** | **Service** | **Device Apps Store** |
| **L2** | **[adisupport@solitontech.com](mailto:adisupport@solitontech.com)** | **Service Offering** | **LabVIEW** |

## Table of Contents

- [Purpose](#purpose)
- [Background](#background)
- [Process](#process)
  - [L1 Support](#l1-support)
    - [Unable to Locate the LabVIEW Run-Time Engine](#unable-to-locate-the-labview-run-time-engine)
- [Relevant KBs](#relevant-kbs)
- [Version History](#version-history)

# **Purpose**

This article is a guide on how to resolve AZCG installation issues.

# **Background**

When a user is getting the following error when installing AZCG:

![a86f2ac1-Pasted-image.png](../../../../assets/337281136/a86f2ac1-Pasted-image.png)

![ec6f2ac1-Pasted-image.png](../../../../assets/337281136/ec6f2ac1-Pasted-image.png)

# **Process**

## **L1 Support**

### **Unable to Locate the LabVIEW Run-Time Engine**

- 1. Uninstall the NI package manager and National Instruments from Programs and Features then reboot.
  2. After reboot, delete deleting National Instruments folder from Drive C and reinstall AZCG
  3. If the user still getting an error, refer the user to AZCG developer team [adisupport@solitontech.com](mailto:adisupport@solitontech.com) and  close the ticket

**Helpful Links that you can provide to users:**

https://analog.atlassian.net/wiki/display/ADIZCGS/Troubleshooting+Issues+During+AZCG+Installation

<span id="relevant-kbs"></span><span id="version-history"></span>

| **Relevant KBs** | **Version History** |
| --- | --- |
| - [How to Install Labview?](https://analogdevicesprod.service-now.com/kb_view.do?sys_kb_id=3657e7ec87f55190587c31573cbb35cf&sysparm_rank=2&sysparm_tsqueryId=d4aa51c1872bd9506cae8b9acebb350e) - [Global - NI LabVIEW Support and Licensing](https://analogdevicesprod.service-now.com/kb_view.do?sys_kb_id=89f825ff87d30514cf034197cebb3597&sysparm_rank=1&sysparm_tsqueryId=d4aa51c1872bd9506cae8b9acebb350e) - [Labview License User Support](https://analogdevicesprod.service-now.com/kb_view.do?sys_kb_id=9a9f986d87095590aef9db573cbb3551&sysparm_rank=3&sysparm_tsqueryId=d4aa51c1872bd9506cae8b9acebb350e) | - *JC 12/2 - Updated KB* - *JLA -1/23/2025 - Updated KB format.* |
