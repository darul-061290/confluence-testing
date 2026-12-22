# How to enable debugging?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849013/How+to+enable+debugging](how-to-enable-debu.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849013 |
| Space | EEKMS |
| Created | 2024-08-01T09:45:05.418Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T07:16:39.112Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

The receiver script (netapp\_quota.sh) takes an argument '-d' which causes it to save the raw trap data to a file in /tmp.

You can alter the snmptrapd.conf file so that the script is called with -d. You can view the trap data or to manually run any of the scripts you can cat the file and pipe the contents to either the receiver script or any of the handlers.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216850"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
