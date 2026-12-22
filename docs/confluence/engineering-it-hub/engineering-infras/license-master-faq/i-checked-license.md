# I checked license status utility and see some licenses are free, but my RS job is still in PEND status. Why?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843981/I+checked+license+status+utility+and+see+some+licenses+are+free+but+my+RS+job+is+still+in+PEND+status.+Why](i-checked-license.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843981 |
| Space | EEKMS |
| Created | 2024-10-03T12:16:36.601Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:58:00.808Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engineering-infrastructure, lm-faq, support-agent, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Run the "bjobs -l" option and have a closer look at the RP column. If the RP - reason pending column does not specify "l" then your RS jobs are not in PEND because of lack of  
licenses, you may be having other issues.

See more details using: bjobs(1) which explains various reasons for pending.

If you indeed see RP column having "l" and still see some of the licenses are free, it is quite possible that:

1. These licenses are reserved for interactive usage.
2. Your site has used significant number of licenses at this point in time so system might be fair sharing the remaining licenses across different sites.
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
