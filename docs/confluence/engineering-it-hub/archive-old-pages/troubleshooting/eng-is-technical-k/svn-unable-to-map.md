# [svn] Unable to MAP the Network drive

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012064>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012064 |
| Sys ID | 9d5ce0b12f8f4f1021feb86e8ea4e36f |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS Technical KBs |
| Service | Engineering Infrastructure |
| Service offering | Samba/CIFS |
| Workflow state | Published |
| Published | 2026-09-01T00:00:00 |
| Valid to | 2027-09-01T00:00:00 |
| Author | Satyanarayana Nalla |
| Views / uses | 3.0 / 62.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS Technical KBs, Engineering Infrastructure, Samba/CIFS, Published |

*This page is a read-only copy. Edits belong on the original.*

****MAP Network Drive using CIFS Path****

<span id="escalation"></span><span id="categorization"></span>

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | Engineering Development Environment |
| **L2** | ENG IS | **Service Offering** | Samba/CIFS |

**I****ssue: Unable to MAP Network drive using CIFS path.**

**![555ce0b1-Network-drive.png](../../../../assets/337281221/555ce0b1-Network-drive.png)**

**Reason**: Sometimes issue due to user member of too many **Linux** groups more than **1024** then user not able to access CIFS shares. 

**Command to check number of groups:**

ldap search -xLLLb ou=engus1, ou=nis,dc=analog,dc=com member Uid=rglenn cn | grep ^cn | wc -l

or 

groups username | wc -w

**Troubleshooting Pathway and Process / Resolution:**

User will need to remove himself from some of groups using below steps.

User can use the Advantage web portal tool to manage their groups membership.

Go to the ADDM web page: <https://addm.web.analog.com/>

Navigate to user profile and click "Manage Unix Groups"

If user click on a project group, all associated components will be selected.

Users could remove themself from all ADDM groups and then submit a member management job to restore access to the project that you want access to.

![dd5ce0b1-Profile.png](../../../../assets/337281221/dd5ce0b1-Profile.png)

After removed unwanted groups then user able to access CIFS paths and able to Map the network drive.
