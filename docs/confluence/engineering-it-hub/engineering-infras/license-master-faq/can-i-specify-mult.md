# Can I specify multiple licenses in the RS config for a QUEUE?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843839/Can+I+specify+multiple+licenses+in+the+RS+config+for+a+QUEUE](can-i-specify-mult.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843839 |
| Space | EEKMS |
| Created | 2024-10-03T12:18:45.860Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:36:01.416Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engineering-infrastructure, license-master, support-agent, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Yes.   
See: rs\_admin(1) queue configuration section.  
To enable both IES and MMSIM checks on a queue:  
LICENSES = "IES MMSIM" ;

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1108695"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
