# How do I add additional libraries?

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848844/How+do+I+add+additional+libraries>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848844 |
| Space | EEKMS |
| Created | 2024-08-01T09:07:28.418Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-06T12:48:52.430Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Use pman to add additional libraries, e.g. cell libraries. Pman can be used to view libhelp.

If you modify existing cad.paths file using pman, remember to check it in/out of sos first.  
module load sos ; soscmd co cad.paths ; pman ; soscmd ci cad.paths

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
