# I’m not sure if DYNAMIC_SCALE is all that useful, if it would apply the same scaling number to all jobs and if some of these jobs needs 1 to 10 licenses.

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109846522/I+m+not+sure+if+DYNAMIC\_SCALE+is+all+that+useful+if+it+would+apply+the+same+scaling+number+to+all+jobs+and+if+some+of+these+jobs+needs+1+to+10+licenses.](i-m-not-sure-if-dy.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109846522 |
| Space | EEKMS |
| Created | 2024-10-03T11:59:26.195Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-25T09:40:38.900Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, engineering-infrastructure, license, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

RS-LM can’t predict licensing requirement per job and even if we can that’s overkill, as we don’t need ideal system.

If you are a fan of statistics, you would be surprised to see how better the overall system would improve if decision is based on the mean value, especially when standard deviation isn’t so bad, instead of basing decisions per sample.

I believe that DYNAMIC\_SCALE may not be good for individual job, however as a bunch of 1, 2, 4,…N licenses need jobs all over ADI it would be sufficiently good because they tend to help each other:  say if 100 licenses are free, I dispatched 25 jobs with DYNAMIC\_SCALE=4.

Out of these 25 some may be need-1-licenses and some may be need-16-licenses, so the spare licenses from these 1-license jobs would now be pulled by 16-license jobs.

The probability of all these jobs running smoothly with required licenses goes up and point to note is that at the same time utilization isn’t affected badly.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333987"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
