# [svn] Launching a GUI Application fails with X11 connection rejected because of wrong authentication

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011217>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011217 |
| Sys ID | c55d2e62933dd614f669377efaba10d9 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS End User Self-Help |
| Workflow state | Published |
| Published | 2024-11-25T00:00:00 |
| Valid to | 2025-11-14T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 0.0 / 5.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS End User Self-Help, Published |

*This page is a read-only copy. Edits belong on the original.*

**Launching a GUI Application fails with X11 connection rejected because of wrong authentication**

**Issue:**

When a user tries to invoke a GUI application in desktop environment, it fails with following Error message.

**"X11 connection rejected because of wrong authentication.  
E233: cannot open display  
Press ENTER or type command to continue "**

**Root Cause:**

The .Xauthority (not .xAuthority) file can be found in each user home directory and is used to store credentials in cookies used by xauth for authentication of X sessions.

The issue in question is encountered due to inability to store credentials cookies in .Xauthority  which is primarily caused by following two reason.

       - The quota of home directory is full 

       - Permissions of .Xauthority file is not correct 

**Resolution:**

1. **Check the utilization of /home directory of the user using df -h command.**

#:df -h /home/<userid>  
          

      2. **If its full we should housekeep the directory. Identify files hogging the filesytem using below mentioned du command and try to delete heavy files or move them to /nobackup space.**

         du -h --max-depth=1 $HOME --exclude=.snapshot | sort -n

     3. **Check the permission for the .Xauthority file, we should set to 600(ie.rw for the onwer) if it's not.**

         chmod 0600 ~/.Xauthority
