# [svn] "Password invalid " for p4 login on adv --login

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011673">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011673</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011673</td></tr><tr><th>Sys ID</th><td>2cbc4bb22fca0f9021feb86e8ea4e359</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS Technical KBs</td></tr><tr><th>Service</th><td>Design Management Tools</td></tr><tr><th>Service offering</th><td>Picache</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-07-17T00:00:00</td></tr><tr><th>Valid to</th><td>2027-07-17T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>14.0 / 42.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS Technical KBs, Design Management Tools, Picache, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**"Password invalid " for p4 login on adv --login**

In some very rare scenario user may encounter a Password invalid error when attempting to login to perforce using adv --login perl login wrapper ,the login attempt would fail with "Password invalid" "Need to login into p4" error .As in attached screenshot.

This scenarios is usually seen after user attempts to access ADV after changing his unix password.

![acbc0fb2-p4-invalid-login.png](../../../../assets/337281106/acbc0fb2-p4-invalid-login.png)

Cause :- The issue seems to be caused by expiry of password key for p4

Solution :- User should login to the advantage portal (<https://addm.web.analog.com/login>) which will essentially refresh the p4 password key and post that user's attempt to login to adv --login should work just fine.
