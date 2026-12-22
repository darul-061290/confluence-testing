# How to rename, copy, and clone existing CICPI project?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848089/How+to+rename+copy+and+clone+existing+CICPI+project](how-to-rename-copy.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848089 |
| Space | EEKMS |
| Created | 2024-08-02T09:23:10.271Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T08:46:17.259Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | cicpi-faq, sos-faq, user, cicpi, engineering-infrastructure, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
