# [svn] "Password invalid " for p4 login on adv --login

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011673>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011673 |
| Sys ID | 2cbc4bb22fca0f9021feb86e8ea4e359 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS Technical KBs |
| Service | Design Management Tools |
| Service offering | Picache |
| Workflow state | Published |
| Published | 2026-07-17T00:00:00 |
| Valid to | 2027-07-17T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 14.0 / 42.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS Technical KBs, Design Management Tools, Picache, Published |

*This page is a read-only copy. Edits belong on the original.*

**"Password invalid " for p4 login on adv --login**

In some very rare scenario user may encounter a Password invalid error when attempting to login to perforce using adv --login perl login wrapper ,the login attempt would fail with "Password invalid" "Need to login into p4" error .As in attached screenshot.

This scenarios is usually seen after user attempts to access ADV after changing his unix password.

![acbc0fb2-p4-invalid-login.png](../../../../assets/337281106/acbc0fb2-p4-invalid-login.png)

Cause :- The issue seems to be caused by expiry of password key for p4

Solution :- User should login to the advantage portal (<https://addm.web.analog.com/login>) which will essentially refresh the p4 password key and post that user's attempt to login to adv --login should work just fine.
