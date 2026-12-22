# Why is “DYNAMIC_SCALE” named that way when it seems to be a static rule, and what about it is “dynamic”?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109846790/Why+is+DYNAMIC\_SCALE+named+that+way+when+it+seems+to+be+a+static+rule+and+what+about+it+is+dynamic](why-is-dynamic-sca.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109846790 |
| Space | EEKMS |
| Created | 2024-10-03T12:01:15.236Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-25T06:53:57.052Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, engineering-infrastructure, license, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To know more about it, see the following reasons:

- It’s not static number because LM scales the job dispatch based on the real consumption of licenses and available free licenses.
  - LM looks at the real license consumption and then scales the job count based on free licenses which is dynamically changing number.
- At a later point if I think I see value I can also scale the I want to sweep the scale factor from single number to a range (0-4) on the fly to throttle utilization or cut back in-rush consumption.
  - This is not there yet.

The number of jobs dispatched per allotment cycle is:  k\*SiteWeight\*(1-SiteUsage) \* FreeLicenses/ScaleFactor.  Where k is allocation constant.

So, this means even if 12 licenses are available it may dispatch 3 jobs (with scale=4) or less (1 or 2) when site at question is already using up some of the licenses, hence it's dynamic to some extent now based on the current usage of licenses by the site in the question.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333991"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
