# We upgraded the amount of RAM on one of our SOS/admin servers. How do I configure CICPI to take advantage of the additional RAM?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847945/We+upgraded+the+amount+of+RAM+on+one+of+our+SOS+admin+servers.+How+do+I+configure+CICPI+to+take+advantage+of+the+additional+RAM](we-upgraded-the-am.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847945 |
| Space | EEKMS |
| Created | 2024-08-01T10:03:39.081Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T13:24:02.397Z |
| Last updated by | Former user (Deleted) |
| Version | 6 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | support-agent, how-to-article, engineering-infrastructure, cicpi, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To configure CICPI to take advantage of the additional RAM:

1. Click on the *Admin*button on the upper right hand corner of the page.
2. Click on the *Edit CICPID*button.
3. Scroll down to the server for with the upgraded RAM. Click the *Edit Config*link in the Config column.
4. Change the number for *How many slots (job threads) the daemon should run [slots]*to match the new number of GBs of RAM the server has.
5. Click the *Update*button.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216897"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
