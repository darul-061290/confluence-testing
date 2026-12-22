# How does the LM KEEP_FREE rule work?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843926/How+does+the+LM+KEEP\_FREE+rule+work](how-does-the-lm-ke.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843926 |
| Space | EEKMS |
| Created | 2024-10-03T11:56:15.295Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:54:19.388Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | license-master, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Question

If LicenseMaster  had  KEEP\_FREE rule set to say 10% (i.e. 48), would LicenseMaster keep free 10% of the licenses (for interactive usage)?

Or, would LicenseMaster be counting just"80", and think 480-80=420 MMSIM licenses were still free?

# Answer

Yes - 10% is kept for non RS-LM jobs because LM sees real usage not just its counting.

When I say non RS-LM jobs, there could be jobs on other queues (other than spectreRF) on which LM checks aren’t set, to handle these queue violations - LM can send email notifications to users and admins if, some designers run spectre jobs (>configurable limits) outside of spectreRF queue (valid RS-LM queue).

This means that when LM can only dispatch RS jobs to consume a maximum of 90% of licenses.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333979"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
