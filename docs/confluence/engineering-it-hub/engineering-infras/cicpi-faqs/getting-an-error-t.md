# Getting an error to join a project using project -p

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849329/Getting+an+error+to+join+a+project+using+project+-p](getting-an-error-t.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849329 |
| Space | EEKMS |
| Created | 2024-08-01T11:07:47.337Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T12:18:32.094Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

I have used project -p to join a project but I am getting the following error message:

Can not setup working directory. Please check group permissions for /proj/ad1234.

# Cause

This usually happens when the UNIX permissions are different between the originator of the project and a member, usually from another group, trying to join.

# Solution

To resolve this issue, contact your SysAdmin group.

They will ensure both people are in the same UNIX group. Once this is fixed, retry the `project -p`command.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1217065"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
