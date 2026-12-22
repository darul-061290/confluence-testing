# How to rename, copy, and clone existing CICPI project?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-to-rename-copy.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848089/How+to+rename+copy+and+clone+existing+CICPI+project</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109848089</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-02T09:23:10.271Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-07T08:46:17.259Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>cicpi-faq, sos-faq, user, cicpi, engineering-infrastructure, how-to-article, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

The procedure described should be used when the users want to preserve the history of a project during the copy/clone/renaming process. If they are only using the original project as a starting point and have no need to bring along the older revisions there is a easier method to create the project.

# Prerequisites

1. Start by creating a new CICPI project
2. rsync the repository data from the original project to the repository of the new project
3. Start the SOS GUI as sosadmin in the sosadmin workarea of the new project and start an Update (This will build out the cache as well so it can take several hours)

# Procedure

To rename, copy, and clone existing CICPI project:

1. Create the new CICPI project. You can have the user put in the request or do it yourself if you have the necessary information. If this is a project rename then the list of members and other info you will need will be available in the existing projects CICPI database.
2. Immediately after the new project is setup by CICPI, run the sosadmin GUI (as sosadmin) and shut down the primary and cache server for the new project. This will prevent the users from starting to enter data or create their workareas prior to you copying over the repository data.
3. You will need to log into one of the admin boxes as **root** for the next steps:
   1. Go to the repository and cache locations and mv the existing directories aside. For example, if copying the **rev1** project to the new **rev2** project:
      - cd to /sos\_db/rev2/ and then *mv rev2\_sos.rep rev2\_sos.rep.tmp*
      - cd to /sos\_cache/rev2 and then *mv rev2\_sos\_cache to rev2\_sos\_cache.tmp* 1 Create new repository and cache directories:
      - cd to /sos\_db/rev2/ then \_mkdir rev2\_sos.rep
      - cd to /sos\_cache/rev2 then \_mkdir rev2\_sos\_cache
   2. Set proper ownership and permissions on the repository and cache directories:
      - For repository:
        - cd /sos\_db/rev2
        - chown sosadmin:rev2 rev2\_sos.rep
        - chmod 755 rev2\_sos.rep
        - chmod g-s rev2\_sos.rep (the repository does not need the setgid bit set)
      - For cache:
        - cd /sos\_cache/rev2
        - chown sosadmin:rev2 rev2\_sos\_cache
        - chmod 755 rev2\_sos\_cache
        - chmod g+s rev2\_sos\_cache (the cache does require the setgid bit set)
4. Now it is time to rsync the repository to the new location (do this as **root**):
   1. cd to the original location (/sos\_db/rev1/rev1\_sos.rep in my example).
   2. rsync from to Could one of you sysadmin types put in the correct rsync syntax example for syncing rev1 repository to rev2 repository.

(Should we rsync the cache as well? I usually just let a new one build when I update the sosadmin work area but this takes several hours)

For the next steps you should be sosadmin:

1. Restart the new project's SOS server.
2. Go the the new projects sosadmin area and start the SOS GUI.
3. Run the Update command to update the workArea. *Note: The cache will build during this operation so this stage can take several hours.*
4. Once the update has completed, notify the project members that they can now run the project -p command to build out their workarea.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216862"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
