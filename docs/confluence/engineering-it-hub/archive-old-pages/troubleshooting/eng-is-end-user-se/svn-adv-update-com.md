# [svn] adv --update command fails with error "ERROR:Workspace Error. Could not 'p4 sync' file(s)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011216">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011216</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011216</td></tr><tr><th>Sys ID</th><td>e507f1d693b19214f669377efaba10dd</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS End User Self-Help</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-13T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-13T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>0.0 / 21.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS End User Self-Help, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# adv --update command fails with error "ERROR:Workspace Error. Could not 'p4 sync' file(s) in yourworkspace:"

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
