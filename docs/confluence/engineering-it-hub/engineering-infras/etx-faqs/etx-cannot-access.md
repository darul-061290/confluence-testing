# ETX-Cannot Access Shared Session

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="etx-cannot-access.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839024/ETX-Cannot+Access+Shared+Session</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109839024</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-09-07T08:15:56.326Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2024-11-21T06:10:33.175Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>10</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>etx, user, troubleshooting-article, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

When the user attempts to share their ETX session with a co-worker, the co-worker (with whom they have shared the session) encounters the following error while lunching:  
'Cannot Access Shared Session' 

![etx cannot access shared session.PNG](../../../assets/109839024/etx%20cannot%20access%20shared%20session.PNG)

# Solution

To resolve this issue, do the following:

1. The session on the profile of the engineer who shared it may be marked as 'Departed.'
   1. Click on " share " symbol of active profile.
   2. It observes that the 'Available status' is currently displayed as 'Departed'.
   3. Delete the profile and terminate the shared session as follows:  

      ![image-2023-9-7_15-18-2.png](../../../assets/109839024/image-2023-9-7_15-18-2.png)
2. Click on **Clear client cache** on the ETX page and save, as follows (This must be done on both the sender and receiver ETX pages):  

   ![image-2023-9-7_15-21-12.png](../../../assets/109839024/image-2023-9-7_15-21-12.png)
3. Now, re-sharing the session helps resolve the issue.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043880"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
