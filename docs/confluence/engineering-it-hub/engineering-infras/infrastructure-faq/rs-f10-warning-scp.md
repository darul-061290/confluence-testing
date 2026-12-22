# RS/F10 WARNING, SCP Fails, Account setup prevents Kerberos Credential Forwarding

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="rs-f10-warning-scp.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840490/RS+F10+WARNING+SCP+Fails+Account+setup+prevents+Kerberos+Credential+Forwarding</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840490</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-02-22T15:54:30.969Z</td></tr><tr><th>Created by</th><td>Richard Adams</td></tr><tr><th>Last updated</th><td>2024-05-27T10:45:08.880Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, infrastructure, troubleshooting-article, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Error running RS/F10: WARNING, SCP Fails, Account setup prevents Kerberos Credential Forwarding

# Solution

To resolve this issue, see the following:

Your environment setup echo's back to standard out when you open a new terminal; this breaks Kerberos Ticket Forwarding.

Clean up your.alias,.cshrc.user,.cshrc.sup, or any other custom login files and/or anything you might have setup such that there is nothing echoed back to the terminal when opening a new window.

Any output from opening a new terminal can interfere with SCP.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047059"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
