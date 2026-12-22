# [svn] adv –login fails with Error: Can't create directory

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011215">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011215</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011215</td></tr><tr><th>Sys ID</th><td>e693440b93795e14f669377efaba10a7</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS End User Self-Help</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-15T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>0.0 / 33.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS End User Self-Help, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**adv –login fails with Error: Can't create directory**

**Affected Component:**

Advantage (ADV)

**Issue:**

When a user attempts to login into advantage using adv --login command it fails with below message:

**Error: Can't create directory /home/nshah2/.adv**

    

**Root Cause:**

The issue is caused by lack of disk space for /home directory for the user.

**Resolution:**

1. **Check the utilization of /home directory of the user using df -h command.**

#:df -h /home/<userid>

   

     2. **If the home directory is full we should housekeep the directory. Identify files hogging the filesytem using below mentioned du command and try to delete big files or move them to /nobackup space.**

         du -h --max-depth=1 $HOME --exclude=.snapshot | sort -n
