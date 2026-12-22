# How can I troubleshoot issues with the project command?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848727/How+can+I+troubleshoot+issues+with+the+project+command](how-can-i-troubles.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848727 |
| Space | EEKMS |
| Created | 2024-08-01T10:14:58.592Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-06T11:18:27.447Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, engineering-infrastructure, cicpi-faq, cicpi, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Common reasons fort the project command failing are:

- Project is sensitive and user does not have permission to access the project.
- Project directory is missing, suggesting that the project is not available at the user's site.
- Group permissions, the user is not in the correct project UNIX group. Check that the user is an active member of the project and is in the correct UNIX group, (shown on the Member Management page for the project).

If the user islisted as being in the correct UNIX group, but is still having problems, you can do the following:

- Run the command getent group | grep <project-name></project-name> to check that the user is listed in the UNIX group for the project in LDAP
- Ask the user to run the command `groups`on their workstation to ensure it has the correct group information for the user. If the user is not showing as being in the correct group ask them to log into another machine and run `groups`again.
- Ensure that the exports information for the user's work station is correct, i.e. that it can access auto-mount points from the appropriate filer.
- Reboot the user's machine to ensure that the NSCD cache is wiped and there are no stale NFS mounts etc on the workstation.

To further help diagnose issues with the command *project,* ask the user to run the command in verbose mode.

For example, project -v <project-name></project-name>

The -v (verbose) option will give additional information, you should send this information on to the CICPI CAD group for further investigation.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216186"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
