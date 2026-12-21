# [svn] adv --update command fails with error "ERROR:Workspace Error. Could not 'p4 sync' file(s)

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011216>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011216 |
| Sys ID | e507f1d693b19214f669377efaba10dd |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS End User Self-Help |
| Workflow state | Published |
| Published | 2024-11-13T00:00:00 |
| Valid to | 2025-11-13T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 0.0 / 21.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS End User Self-Help, Published |

*This page is a read-only copy. Edits belong on the original.*

# [adv --update command fails with error "ERROR:Workspace Error. Could not 'p4 sync' file(s) in your](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=50727268) [workspace:"](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=50727268)

**Affected Component:**

Advantage (ADV)

**Issue:**

when a user attempts to do update of the workspace using adv --update command its fails with error

**"ERROR:Workspace Error.  
Could not 'p4 sync' file(s) in your workspace:"**

Additionally, we see following error message like:

**Can't clobber writable file /proj/gxp2des/nravipal/dv/include\_test/mlb\_default\_in.dat**

**Root Cause:**

This occurs when read-only file is made writable. Perforce won't clobber this file, so it will skip over it when running a sync. This is a very important message, because it means that your workspace isn’t actually up to date.

**Solution:**

A solution to this is to run 'p4 sync -n' first to see changes that will be made to your workspace incase p4 sync is run. Then run the 'p4 sync' command.  Run 'p4 sync' command again till you see this message:

```
File(s) up to date.
```
