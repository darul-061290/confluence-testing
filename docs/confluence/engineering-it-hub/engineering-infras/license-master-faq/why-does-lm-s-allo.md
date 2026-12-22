# Why does LM's allotment table show HUGE PEND jobs but LM is not alloting more licenses for this cluster?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109844280/Why+does+LM+s+allotment+table+show+HUGE+PEND+jobs+but+LM+is+not+alloting+more+licenses+for+this+cluster](why-does-lm-s-allo.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109844280 |
| Space | EEKMS |
| Created | 2024-10-03T12:14:28.640Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-03T12:15:21.733Z |
| Last updated by | Sidhartha Mohanty |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | lm-faq, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Currently, this PEND number is sum of all PEND jobs in RS needing a license to run. RS does not discount those PEND jobs which cannot be run due to other reasons (RP) like USER\_JOB\_LIMIT, SLOTS limit, JOB\_GROUP\_LIMIT etc.. hence the PEND number is HUGE.

LM is intelligent to watch and learn RS's behavior, LM allots few additional licenses and checks if RS can make use of these, if not then it would not wastefully allot more licenses unless RS breaks this behaviour.

If you see that "badmin licenses" reporting allotment>in-use, then RS is not able to run jobs even if licenses are granted.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1334023"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
