# [svn] Wireshark error

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011231">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011231</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011231</td></tr><tr><th>Sys ID</th><td>b4e8e5c5938ed210f669377efaba1035</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS Technical KBs</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-21T00:00:00</td></tr><tr><th>Author</th><td>Venkat Avvari</td></tr><tr><th>Views / uses</th><td>0.0 / 0.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS Technical KBs, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Wireshark error****Error:**

>module load wireshark/adi/3.4.3 >wireshark &

>15:09:23.442 Main Warn Could not find the Qt platform plugin "xcb" in ""

[4] Abort wireshark (core dumped)

**Solution:**The "mdx" module seems to set a strange "qt" path which breaks other applications. If you do a "module unload mdx" (or just a fresh terminal that you haven't loaded it in yet) it should work
