# How does LM address over allocation and prevent the FlexLM queue?

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843924/How+does+LM+address+over+allocation+and+prevent+the+FlexLM+queue>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843924 |
| Space | EEKMS |
| Created | 2024-10-03T11:46:08.962Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-03T11:52:16.018Z |
| Last updated by | Sidhartha Mohanty |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | license-master, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

The main root causes for over allocations are:

- Jobs needing >1 licenses but the pre-execs not understating this demand.
  - LM addresses using DYNAMIC\_SCALE.
- Race conditions, typically if two sites/users query using pre-exec they both see N free licenses  and hence both their jobs are let through.
  - LM addresses this as it knows world’s view centrally.
- Inrush of jobs which eventually grab all of the licenses.

- LM addresses this using allocation\_constant rule, such that it allows slowly controlling rate of job dispatch.

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
