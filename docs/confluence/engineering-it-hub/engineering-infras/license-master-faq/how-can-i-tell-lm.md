# How can I tell LM that a typical MMSIM jobs might pull out more than 4 licenses?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843863/How+can+I+tell+LM+that+a+typical+MMSIM+jobs+might+pull+out+more+than+4+licenses](how-can-i-tell-lm.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843863 |
| Space | EEKMS |
| Created | 2024-10-03T11:54:44.657Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-03T11:55:48.005Z |
| Last updated by | Sidhartha Mohanty |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | license-master, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

LM supports server side dynamic scale factor: Meaning say if you plot a histogram of all the MMSIM jobs

in ADI against their license needed per job,  and say typical is 4 licenses per job. Then we can set:

RULE DYNAMIC\_SCALE 4   KEY Virtuoso\_Multi\_Mode\_Simulation

This would be used as scaling factor:     Number of MMSIM jobs allowed  =   Total MMSIM licenses owned / 4.

Say if 12 licenses are free then only 3 jobs are dispatched.

So effectively, it does control the RS jobs flooding and prevent few users grabbing hundreds of licenses because each job may take N licenses.

Currently default is 1 license per job. DYNAMIC\_SCALE = 1 which works well for IES.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333963"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
