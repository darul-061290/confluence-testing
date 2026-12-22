# [svn] Post install  "syntax error" on newly installed VM

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011681>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011681 |
| Sys ID | 168d0f3a2fca0f9021feb86e8ea4e357 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ETX |
| Service | Engineering Infrastructure |
| Service offering | Linux - CentOS/Redhat/Ubuntu |
| Workflow state | Published |
| Published | 2026-07-17T00:00:00 |
| Valid to | 2027-07-17T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 4.0 / 2.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ETX, Engineering Infrastructure, Linux - CentOS/Redhat/Ubuntu, Published |

*This page is a read-only copy. Edits belong on the original.*

**Post install  "syntax error" on newly installed VM**

**Problem** - I have encountered this error on couple of occassion on a newly installed user VDI at adbvddesign (Limerick) , the most evident symptom of the issue is user SSH'ing on the machine will notice a "syntax error" on the prompt and user will not be able to load CSCD modules using module load command.

**Cause** - System is not loading the required default environment variable which eveident on the way the prompt appears ( controlled by PS1) env variable and inability of the user to load CSCD modules .

Duplicate host entries causes some sort issue with puppet run due to which the default config is not applied to the system.

**Fix** - Please check /etc/hosts file for duplicate host entries 

      - Remove the duplicate entry from the hosts file

       - Execute 'puppet agent -t ' to apply the default configs.

       - Should prompt changing to default 'adbvdesign' style and module load being available again

![de8d4f3a-Pasted-image.png](../../../../assets/337281693/de8d4f3a-Pasted-image.png)
