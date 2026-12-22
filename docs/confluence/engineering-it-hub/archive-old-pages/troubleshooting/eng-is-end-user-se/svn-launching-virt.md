# [svn] Launching virtuoso fails with error "Unreadable: restricted group 'tsmctf'"

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011218">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011218</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011218</td></tr><tr><th>Sys ID</th><td>13358e5e93b59214f669377efaba1028</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS End User Self-Help</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-13T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-13T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>1.0 / 28.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS End User Self-Help, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
