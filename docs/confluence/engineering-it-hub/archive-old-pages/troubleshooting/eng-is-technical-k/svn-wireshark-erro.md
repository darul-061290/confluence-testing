# [svn] Wireshark error

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011231>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011231 |
| Sys ID | b4e8e5c5938ed210f669377efaba1035 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS Technical KBs |
| Workflow state | Published |
| Published | 2024-11-25T00:00:00 |
| Valid to | 2025-11-21T00:00:00 |
| Author | Venkat Avvari |
| Views / uses | 0.0 / 0.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS Technical KBs, Published |

*This page is a read-only copy. Edits belong on the original.*

**Wireshark error****Error:**

>module load wireshark/adi/3.4.3 >wireshark &

>15:09:23.442 Main Warn Could not find the Qt platform plugin "xcb" in ""

[4] Abort wireshark (core dumped)

**Solution:**The "mdx" module seems to set a strange "qt" path which breaks other applications. If you do a "module unload mdx" (or just a fresh terminal that you haven't loaded it in yet) it should work
