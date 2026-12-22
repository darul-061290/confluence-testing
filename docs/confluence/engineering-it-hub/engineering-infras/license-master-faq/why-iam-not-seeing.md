# Why Iam not seeing the jobs running in the queue?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843827/Why+Iam+not+seeing+the+jobs+running+in+the+queue](why-iam-not-seeing.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843827 |
| Space | EEKMS |
| Created | 2024-10-03T12:17:30.413Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:33:22.561Z |
| Last updated by | Former user (Deleted) |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | faq-article, engineering-infrastructure, license-master, support-agent, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Question

bqueues indicates LALLOT column for IES:289 but I do not see 289 jobs running in this queue, why?

# Answer

Run the "bqueues" command to see that if there are multiple RS queues with license IES configured. The license allotment is for the entire RS cluster and not limited to a single queue.

Further the license allotment number can be greater than the number of running jobs in the system. If lots of licenses are free, then additional licenses are allotted to the RS to enable future jobs to grab them swiftly.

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
