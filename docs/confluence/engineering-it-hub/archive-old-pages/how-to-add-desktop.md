# How to add Desktops/workspaces on VDI taskbar?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847808/How+to+add+Desktops+workspaces+on+VDI+taskbar](how-to-add-desktop.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847808 |
| Space | EEKMS |
| Created | 2024-07-24T10:20:28.240Z |
| Created by | Govardhan Mallangi |
| Last updated | 2024-07-25T10:05:55.326Z |
| Last updated by | Former user (Deleted) |
| Version | 5 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engineering-infrastructure, user, troubleshooting-article, vdi, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

This template will help us in fix the issue, which were desktops/workspaces missing on the VDI taskbar? and also, to extend the number of desktops on the VDI's Taskbar.

*[attachment not copied: image-2024-7-24\_15-55-13.png]* [open the file](../../assets/109847808/image-2024-7-24_15-55-13.png)

# Issue

This issue won't impact work; however, when a user launches multiple tabs, it creates confusion for the user in identifying the respective tab or terminal.

# Cause

The issue may have been due to KDE corruption or because the number of desktops was set to zero or not enabled in the settings.

# Solution

To resolve this issue:

The solution was to add new or extend the desktops/workspaces on the VDI taskbar if they were missing.

- To add desktops/workspaces to the VDI taskbar, click on "Kickstart Off."

  *[attachment not copied: image-2024-7-24\_16-10-15-1.png]* [open the file](../../assets/109847808/image-2024-7-24_16-10-15-1.png)
- Search for "desktops" and select "Virtual Desktops."

  *[attachment not copied: image-2024-7-24\_16-16-49-1.png]* [open the file](../../assets/109847808/image-2024-7-24_16-16-49-1.png)

- Enter the number of desktops needed:

  - Number of Desktops: Enter the required number of desktops in numeric form (e.g., 6).
  - Number of Rows: Specify how many rows to arrange (e.g., if the value is 2, desktops will be arranged in a 3x3 format).
  - Desktop Names: Rename the desktops as desired.

    *[attachment not copied: image-2024-7-24\_16-10-51-1.png]* [open the file](../../assets/109847808/image-2024-7-24_16-10-51-1.png)

- Apply the settings and click "OK." Finally, it will display as follows:

  *[attachment not copied: image-2024-7-24\_16-19-1.png]* [open the file](../../assets/109847808/image-2024-7-24_16-19-1.png)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1178293"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
