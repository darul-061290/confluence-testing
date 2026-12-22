# Launching a GUI Application fails with X11 connection rejected because of wrong authentication

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="launching-a-gui-ap.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840465/Launching+a+GUI+Application+fails+with+X11+connection+rejected+because+of+wrong+authentication</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840465</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2021-02-07T12:15:38.214Z</td></tr><tr><th>Created by</th><td>Pragul Rajendran</td></tr><tr><th>Last updated</th><td>2025-02-27T05:49:00.634Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>9</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, infrastructure, engineering-infrastructure, troubleshooting-article, etx, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table class="relative-table" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
