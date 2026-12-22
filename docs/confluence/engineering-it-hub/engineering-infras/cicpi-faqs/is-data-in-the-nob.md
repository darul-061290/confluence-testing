# Is data in the nobackup area actually backed up?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849372/Is+data+in+the+nobackup+area+actually+backed+up](is-data-in-the-nob.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849372 |
| Space | EEKMS |
| Created | 2024-08-01T10:58:23.079Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T12:30:22.421Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

**No, data in the nobackup area is not backed up.** It is intended to be used as scratch space.

The nobackup area has a quota for each user. If your quota is full, you will not be able to write more data.

To check your quota, run **`quota -v`** or **`df -kh /nobackup/<userid>`** (replace `<userid>` with your user ID).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1217091"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
