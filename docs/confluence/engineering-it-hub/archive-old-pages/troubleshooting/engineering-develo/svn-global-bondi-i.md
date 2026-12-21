# [svn] Global - Bondi Install or Upgrade Issues

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010254>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010254 |
| Sys ID | 699564880f0d07d8f6e733d300d1b20d |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Device Apps Store |
| Service offering | Bondi |
| Workflow state | Published |
| Published | 2026-05-19T00:00:00 |
| Valid to | 2027-05-19T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 1.0 / 28.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Device Apps Store, Bondi, Published |

*This page is a read-only copy. Edits belong on the original.*

<span id="mcetoc_1jovnj602oa"></span>

# Bondi Install/Upgrade Issues

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk Team | **Service** | Device Apps Store |
| **L2** | L2: For Installation issue, escalate to Regional Endpoint Productivity Devices Support  L2: Refer the user to for any tools related issue [bondi@analog.com](mailto:bondi@analog.com) or open ticket EEHelp  [Software EE - Internally Developed Tools - Engineering Enablement Helpdesk - Service project (analog.com)](https://jira.analog.com/servicedesk/customer/portal/15/create/116?q=bondi&q_time=1706885429803) | **Service Offering** | Bondi |

---

## Table of Contents

- [Bondi Install/Upgrade Issues](#mcetoc_1jovnj602oa)
- [Process](#mcetoc_1jovnj602ob)
- [Troubleshooting Pathway:](#mcetoc_1jovnj602oc)

<span id="mcetoc_1jovnj602ob"></span>

# Process

This document assist users with Bondi use issues after upgrading or installing. Bondi on the Windows platform is self-updating. When Bondi is launched it will run the existing version installed on the machine (v1.3.26 in this case) and if a newer version is available, it will download and install this in the background. However, if Bondi is closed before the update is complete, the update will be cancelled until the next time Bondi is run.  

<span id="mcetoc_1jovnj602oc"></span>

# **Troubleshooting Pathway:**

|  |
| --- |
| **L1 Steps:**  1.     Have the User run Bondi  2.     Leave it open for a few minutes  3.     Then try re-starting it  4.     It should launch the latest version on restart.   There have been reports that on some sites it can take longer than expected for the download to complete, even though the size of the update is small ~60MB.      For additional troubleshooting and all other issues, refer the user to [bondi@analog.com](mailto:bondi@analog.com) |
