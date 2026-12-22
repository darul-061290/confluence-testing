# ETX-Cannot Access Shared Session

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839024/ETX-Cannot+Access+Shared+Session](etx-cannot-access.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109839024 |
| Space | EEKMS |
| Created | 2023-09-07T08:15:56.326Z |
| Created by | Govardhan Mallangi |
| Last updated | 2024-11-21T06:10:33.175Z |
| Last updated by | Former user (Deleted) |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | etx, user, troubleshooting-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When the user attempts to share their ETX session with a co-worker, the co-worker (with whom they have shared the session) encounters the following error while lunching:  
'Cannot Access Shared Session' 

*[attachment not copied: etx cannot access shared session.PNG]* [open the file](../../../assets/109839024/etx%20cannot%20access%20shared%20session.PNG)

# Solution

To resolve this issue, do the following:

1. The session on the profile of the engineer who shared it may be marked as 'Departed.'
   1. Click on " share " symbol of active profile.
   2. It observes that the 'Available status' is currently displayed as 'Departed'.
   3. Delete the profile and terminate the shared session as follows:  

      *[attachment not copied: image-2023-9-7\_15-18-2.png]* [open the file](../../../assets/109839024/image-2023-9-7_15-18-2.png)
2. Click on **Clear client cache** on the ETX page and save, as follows (This must be done on both the sender and receiver ETX pages):  

   *[attachment not copied: image-2023-9-7\_15-21-12.png]* [open the file](../../../assets/109839024/image-2023-9-7_15-21-12.png)
3. Now, re-sharing the session helps resolve the issue.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043880"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
