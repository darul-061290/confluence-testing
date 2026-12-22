# How do I know that RS is not running a job because licenses are not granted?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843929/How+do+I+know+that+RS+is+not+running+a+job+because+licenses+are+not+granted](how-do-i-know-that.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843929 |
| Space | EEKMS |
| Created | 2024-10-03T12:13:27.767Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:57:24.746Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | lm-faq, engineering-infrastructure, support-agent, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

>bjobs -l  
Look at the RP code (reason pending), If it says "l" then RS  
didnot find sufficient licenses to run your job.

Look at LM's webpage: [http://license-master.spd.analog.com](http://license-master.spd.analog.com/)  
Click on LICENSE ALLOTMENTS tab to see allotments and consumption  
across all clusters.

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
