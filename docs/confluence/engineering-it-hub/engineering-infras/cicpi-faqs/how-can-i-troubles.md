# How can I troubleshoot issues with the project command?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-can-i-troubles.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848727/How+can+I+troubleshoot+issues+with+the+project+command</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109848727</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-01T10:14:58.592Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-06T11:18:27.447Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, faq-article, engineering-infrastructure, cicpi-faq, cicpi, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
