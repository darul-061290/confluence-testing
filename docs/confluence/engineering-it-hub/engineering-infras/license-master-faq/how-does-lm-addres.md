# How does LM address interactive users' issues?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109846490/How+does+LM+address+interactive+users+issues](how-does-lm-addres.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109846490 |
| Space | EEKMS |
| Created | 2024-10-03T11:52:39.158Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:52:29.063Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | lm-faq, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

   LM supports KEEP\_FREE rule to leave certain number of licenses for interactive use

- If these many licenses aren’t free, then new batch jobs are not dispatched.
  - LM tags each batch job with unique ID, to indicate Masterlock that it’s a batch job.
  - ML can have RS\_MAX rule which is a rule to limit the total number of licenses grabbed by the batch jobs across ADI.

- If we have 480, and RS\_MAX is set to 400, 80 is always left free for interactive jobs.
- If let’s say any new RS jobs (after 400) comes in ML denies the licenses for the same.
  - LM always prioritizes the interactive job over batch job.

- LM during contention will not let batch jobs to run and hence they do not end up in FlexLM queue.
- LM allows the interactive job without any rules, which means they are pushed ahead of all these batch jobs in the FlexLM queue.

- So even if license isn’t free the interactive queues move up ahead in FlexLM queues and grab one when it becomes free.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333959"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
