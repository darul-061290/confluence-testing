# How do I run cicpid in debug mode to diagnose recent failures?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849007/How+do+I+run+cicpid+in+debug+mode+to+diagnose+recent+failures](how-do-i-run-cicpi.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849007 |
| Space | EEKMS |
| Created | 2024-08-01T10:13:17.582Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T06:57:50.176Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

**Note**: Continuously running cicpid in debug mode will significantly increase the size of the cicpid.log file.

To diagnose recent failures:

1. Ensure that there are no jobs running on the server. You can do this via the following:
   1. Click on the *Admin*button on the upper right hand corner of the page.
   2. Click on the *Edit CICPID*button.
   3. Scroll down to the server whose daemon you need to upgrade.
   4. Click the *jobs*link on the right to see if there are any jobs currently running.
   5. If it says *Running: 0*, you can continue. If there are jobs running, wait until there are no jobs running to continue.
2. From a terminal, login to the server *as root*. Stop the cicpid process if you haven't already done so.
3. Run the command `source /cad/adi/etc/cad.bashrc`
4. Run `module load perl`
5. To turn on extra debug logging, run

   ```
   /cad/adi/apps/adi/cicpi/bin/cicpid -level=3
   ```
6. Use the *-fg*option if you want to keep the process in the foreground  
   `/cad/adi/apps/adi/cicpi/bin/cicpid -level=3 -fg`
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216840"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
