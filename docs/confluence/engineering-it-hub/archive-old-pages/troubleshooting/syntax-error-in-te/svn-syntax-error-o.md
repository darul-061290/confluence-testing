# [svn] "Syntax Error" on prompt post install of new VM

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012094>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012094 |
| Sys ID | a19b8d789324f290f669377efaba1046 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Syntax error in terminal |
| Service | Engineering Infrastructure |
| Service offering | ETX |
| Workflow state | Published |
| Published | 2025-10-27T00:00:00 |
| Valid to | 2026-10-10T00:00:00 |
| Author | Sagar Gharge |
| Views / uses | 1.0 / 0.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Syntax error in terminal, Engineering Infrastructure, ETX, Published |

*This page is a read-only copy. Edits belong on the original.*

***Problem** - I have encountered this error on couple of occassion on a newly installed user VDI at caidesign (Cairo), the most evident symptom of the issue is user SSH'ing on the machine will notice a "syntax error" on the prompt and user will not be able to load CSCD modules using module load command.*

***Cause** - System is not loading the required default environment variable which evident on the way the prompt appears (controlled by PS1) env variable and inability of the user to load CSCD modules.*

*Duplicate host entries causes some sort issue with puppet run due to which the default config is not applied to the system.*

***Fix - Please check /etc/hosts file for duplicate host entries***

***- Remove the duplicate entry from the hosts file***

***- Execute 'puppet agent -t ' to apply the default configs.***

***- Should prompt changing to default 'caidesign' style and module load being available again.***

**-: Error & Result Images -:**

**1)**

***![ed9b8d78-error-1.jpg](../../../../assets/337281219/ed9b8d78-error-1.jpg)***

**2)**

***![ed9bcd78-error-2.jpg](../../../../assets/337281219/ed9bcd78-error-2.jpg)***

**3)**

***![a19bcd78-result-1.jpg](../../../../assets/337281219/a19bcd78-result-1.jpg)***

**4)**

***![259bcd78-result-2.jpg](../../../../assets/337281219/259bcd78-result-2.jpg)***

***===>>> After Delete duplicate entries from /etc/hosts file. issue was fixed.***
