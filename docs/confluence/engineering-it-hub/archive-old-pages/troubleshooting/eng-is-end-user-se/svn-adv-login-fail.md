# [svn] adv –login fails with Error: Can't create directory

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011215>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011215 |
| Sys ID | e693440b93795e14f669377efaba10a7 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS End User Self-Help |
| Workflow state | Published |
| Published | 2024-11-25T00:00:00 |
| Valid to | 2025-11-15T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 0.0 / 33.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS End User Self-Help, Published |

*This page is a read-only copy. Edits belong on the original.*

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
