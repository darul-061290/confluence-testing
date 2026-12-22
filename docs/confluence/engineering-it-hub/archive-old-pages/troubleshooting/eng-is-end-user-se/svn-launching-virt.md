# [svn] Launching virtuoso fails with error "Unreadable: restricted group 'tsmctf'"

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011218>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011218 |
| Sys ID | 13358e5e93b59214f669377efaba1028 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS End User Self-Help |
| Workflow state | Published |
| Published | 2024-11-13T00:00:00 |
| Valid to | 2025-11-13T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 1.0 / 28.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS End User Self-Help, Published |

*This page is a read-only copy. Edits belong on the original.*

**Launching virtuoso fails with error "Unreadable: restricted group 'tsmctf'"**

**Affected Component:**

Virtuoso

**Issue:**

When an user tries to launch virtuoso, the launch crashes with as similar error as below.

**"Unreadable: rwxr-x-x adicad tsmctf /cad/adi/cadlib/l50\_mixsig\_tsmctf\_1p6m\_1p8v\_5v/31.40/bin/pcds61 ? restricted group 'tsmctf'"**

**Root cause:**

When an user tries to launch virtuoso, the launch crashes with as similar error as below.

**Resolution:**

1. Check if the user in question is a member of the project group using id command

          # id drosario  
uid=57044(drosario) gid=1107(cavite) groups=1107(cavite),2031(ad5772r),2206(adv\_krypton),2566(c\_1222),4958(lagan),4974(c\_14355),4701(c\_13979),8704(c\_11209),6061(bolt),9145(c\_8837),9146(c\_8839)

    2.If the user is not a part of the group, EE-IS team needs to be engaged to add the user to the required group.
