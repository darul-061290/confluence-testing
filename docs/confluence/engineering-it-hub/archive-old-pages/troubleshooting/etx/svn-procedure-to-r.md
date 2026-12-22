# [svn] Procedure to restart the  windows manager  KDE

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011924">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011924</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011924</td></tr><tr><th>Sys ID</th><td>1c4e8bbe2fca0f9021feb86e8ea4e30e</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ETX</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>Other - Engineering Development Environment</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-07-17T00:00:00</td></tr><tr><th>Valid to</th><td>2027-07-17T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>1.0 / 7.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ETX, Engineering Infrastructure, Other - Engineering Development Environment, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
