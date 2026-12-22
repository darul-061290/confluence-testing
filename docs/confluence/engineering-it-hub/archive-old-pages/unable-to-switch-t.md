# Unable to switch tabs using "Left Alt + Tab"

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842980/Unable+to+switch+tabs+using+Left+Alt+Tab](unable-to-switch-t.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109842980 |
| Space | EEKMS |
| Created | 2024-03-04T04:50:18.996Z |
| Created by | Govardhan Mallangi |
| Last updated | 2025-02-27T07:19:55.091Z |
| Last updated by | Former user (Deleted) |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, vdi, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When user was using the " Left Alt+Tab " it is not working inside the VDI, it is taking outside the VDI (i.e.: Windows)

# Cause

The possible cause for this issue was due to ALT settings on ETX profile.

# Solution

To resolve this issue, do the following:

1. Create a copy session of the ETX profile (windows Mode or Multi Monitor Mode)

   *[attachment not copied: image-2024-3-4\_11-34-47.png]* [open the file](../../assets/109842980/image-2024-3-4_11-34-47.png)
2. Enter to "**Edit**" option on profile and then select "**Advance mode**".

   *[attachment not copied: image-2024-3-4\_11-36-27.png]* [open the file](../../assets/109842980/image-2024-3-4_11-36-27.png)
3. Go to **Input** column and make changes of Alt option as " **Both Remote.** "

   *[attachment not copied: image-2024-3-4\_11-33-15.png]* [open the file](../../assets/109842980/image-2024-3-4_11-33-15.png)
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1091241"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | Govardhan Mallangi |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
