# [svn] Launching a GUI Application fails with X11 connection rejected because of wrong authentication

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011217">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011217</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011217</td></tr><tr><th>Sys ID</th><td>c55d2e62933dd614f669377efaba10d9</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS End User Self-Help</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-14T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>0.0 / 5.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS End User Self-Help, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
