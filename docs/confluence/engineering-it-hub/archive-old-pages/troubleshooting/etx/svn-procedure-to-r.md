# [svn] Procedure to restart the  windows manager  KDE

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011924>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011924 |
| Sys ID | 1c4e8bbe2fca0f9021feb86e8ea4e30e |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ETX |
| Service | Engineering Infrastructure |
| Service offering | Other - Engineering Development Environment |
| Workflow state | Published |
| Published | 2026-07-17T00:00:00 |
| Valid to | 2027-07-17T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 1.0 / 7.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ETX, Engineering Infrastructure, Other - Engineering Development Environment, Published |

*This page is a read-only copy. Edits belong on the original.*

**Procedure to restart the windows manager KDE**

This KB article is intended to walk you though the procedure required to restart the system manager to deal with the situation wherein the display seems to be in a frozen state .

1. Login as the user in question using su - <username>

2. Set the DSIPLAY to DISPLAY the user was using while the display manager was frozen.

setenv DISPLAY :2

3.Stop the display manager   
    kquitapp plasma-desktop

4.Start the display manager  
kstart plasma-desktop

It may take several runs to set the DISPLAY free --

This took several runs to completely kick the session free,
