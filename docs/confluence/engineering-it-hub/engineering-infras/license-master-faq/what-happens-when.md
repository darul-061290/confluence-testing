# What happens when RS goes down and comes up after few minutes?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843997/What+happens+when+RS+goes+down+and+comes+up+after+few+minutes](what-happens-when.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843997 |
| Space | EEKMS |
| Created | 2024-10-03T12:15:42.361Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:59:43.790Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engineering-infrastructure, lm-faq, support-agent, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

RS can go down for many reasons, unintended crash or for an upgrade etc..

1. If RS goes down LM is no longer connected to RS. LM knows that an active connected cluster went down.
2. If say LM had allotted 100 licenses to the cluster and 50 jobs were running (RUN state), these jobs would continue to run and fetch the licenses till their completion.
3. If any other cluster whose demands were not met LM would reallocate the license allotments to remaining clusters. The disconnected RS cluster no longer has any allotments.
4. When the RS comes up, it now knows it has 50 PEND jobs which needs licenses, and it connects to LM and requests the same.

RS does not keep its allotment history and come back alive with its last allotment number which may be very-very stale now.  
So, based on the current situation, LM would freshly allot licenses using its allocation algorithm.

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
