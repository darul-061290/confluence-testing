# Launching a GUI Application fails with X11 connection rejected because of wrong authentication

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840465/Launching+a+GUI+Application+fails+with+X11+connection+rejected+because+of+wrong+authentication](launching-a-gui-ap.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840465 |
| Space | EEKMS |
| Created | 2021-02-07T12:15:38.214Z |
| Created by | Pragul Rajendran |
| Last updated | 2025-02-27T05:49:00.634Z |
| Last updated by | Former user (Deleted) |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, infrastructure, engineering-infrastructure, troubleshooting-article, etx, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When user tries to invoke a GUI application in desktop environment on Centos, it fails with following Error message.

**"X11 connection rejected because of wrong authentication.  
E233: cannot open display  
Press ENTER or type command to continue "**

# Cause

The .Xauthority (not .xAuthority) file is found in each user's home directory and is used to store credentials in cookies used by xauth for authentication of X sessions.

The issue in question is encountered due to inability to store credentials cookies in .Xauthority  which is primarily caused by following two reason.

- The quota of home directory is a full
- Permissions of .Xauthority file is not correct

# Solution

To resolve this issue, do the following:

1. Check the utilization of /home directory of the user  using df -h command.  
   `#:df -h /home/<userid>`
2. If its full we should housekeep the directory . Identify files hogging the filesytem using below mentioned du command and try to delete heavy files or move them to /nobackup space.  
   `du -h --max-depth=1 $HOME --exclude=.snapshot | sort -n`
3. Check the permission for the .Xauthority file ,we should set to 600(ie.rw for the onwer) if its not.  
   `chmod 0600 ~/.Xauthority`
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1407882"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
