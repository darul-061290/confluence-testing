# How do I upgrade cicpid when there is a new version available?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848970/How+do+I+upgrade+cicpid+when+there+is+a+new+version+available](how-do-i-upgrade-c.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848970 |
| Space | EEKMS |
| Created | 2024-08-01T10:02:21.490Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T06:22:49.488Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To upgrade cicpid when there is a new version:

1. Click on the *Admin*button on the upper right hand corner of the page.
2. Click on the *Edit CICPID*button.
3. Scroll down to the server whose daemon you need to upgrade.
4. Click the *jobs*link on the right to see if there are any jobs currently running.
5. If it says *Running: 0*, you can continue. If there are jobs running, wait until there are no jobs running to continue.
6. Go back to the *Edit CICPID*page. Click the *hup*link to HUP the daemon. It will also restart the daemon and use the updated one.
7. In a couple of minutes, you can refresh the page. You should then be able to see that the daemon has been updated on the *Edit CICPID*page.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216808"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
