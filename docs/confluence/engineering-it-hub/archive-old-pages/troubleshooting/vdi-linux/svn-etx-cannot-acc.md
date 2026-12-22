# [svn] ETX-Cannot Access Shared Session

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012069">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012069</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012069</td></tr><tr><th>Sys ID</th><td>35ff02c70f6c8bd0f6e733d300d1b250</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>VDI/Linux</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>VDI/Linux</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-05-19T00:00:00</td></tr><tr><th>Valid to</th><td>2027-05-04T00:00:00</td></tr><tr><th>Author</th><td>Govardhan Mallangi</td></tr><tr><th>Views / uses</th><td>2.0 / 19.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**ETX - Cannot Access Shared Session**

**Indication:**

 When one user attempts to share their ETX session with a co-worker, the co-worker (who they have shared the session with) encounters an error message that states, 'Cannot Access Shared Session' while trying to launch it.

![etx cannot access shared session.PNG](https://analog.atlassian.net/wiki/download/attachments/50730037/etx%20cannot%20access%20shared%20session.PNG?version=1&modificationDate=1694075424311&api=v2)

**Resolution:**

The following below steps will helps us to fix the issue.

1. The session on the profile of the engineer who shared it may be marked as 'Departed.'
   1. click on " share " symbol of active profile.
   2. We can observe that the 'Available status' is currently displayed as 'Departed'.
   3. We need to delete the profile and terminate the shared session as follows:

 ![image-2023-9-7_15-18-2.png](https://analog.atlassian.net/wiki/download/attachments/50730037/image-2023-9-7_15-18-2.png?version=1&modificationDate=1694080084511&api=v2) 

2. Then, 'clear client cache' on the ETX page and save, as shown below. (This should be done on both the sender and receiver ETX pages)

![image-2023-9-7_15-21-12.png](https://analog.atlassian.net/wiki/download/attachments/50730037/image-2023-9-7_15-21-12.png?version=1&modificationDate=1694080278072&api=v2)

3. Now, resharing the session will help resolve the issue.
