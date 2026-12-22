# Setting Quota Limits

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848931/Setting+Quota+Limits](setting-quota-limi.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848931 |
| Space | EEKMS |
| Created | 2024-08-01T09:27:04.618Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T05:23:28.967Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, informational-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# ONTAP 7-Mode

Quota limits on a NetApp filer are defined in the /etc/quotas file located in the root volume and are controlled on a per-volume basis using the quota command in OnTap. When adding a new quota entry to the file, it is necessary to disable and then re-enable quotas on the affected volume, which initiates a re-scan of the entire volume.

However, if an existing quota entry needs to be modified (for example, to allocate more space to a project), the quota resize command can be used. This command updates the quota limit without requiring a full re-scan of the volume.

To view the enforced quota details, the quota report command can be used. A default quota limit can be set, which will apply when no specific limit is defined. This feature is particularly convenient for CICPI data, as it facilitates the automated setup of new projects and caches.

Alternatively, system administrators can manually add a new entry for each project. The downside of this approach is that it necessitates a re-scan of the volume(s) after each new setup.

The type of quota you set depends on how you are allocating disk space for CICPI projects.

- If you use regular directories and a unique Unix group per project then you would apply group quotas.
- If you create a new qtree directory for every project then you would specify qtree quotas.
- If you have used both styles of storage allocation then you may have to specify both types of quota, CICPI alerts support both quota types (but do not support limits on individual users).

A default entry that gives every qtree 30G by default looks like this -

`# Target         Type                            Disk    Files   Thold   Sdisk   Sfiles  
*                tree@/vol/projects1             30G     -        -      25G     -`

The equivalent group entry looks like this, but please note that if you also have qtrees on the volume then you must specify an entry for every qtree that the limit will apply to (qtrees do not inherit the quota entries you specify for the volume). if you are using the 'qtree\_regex' options in CICPI site config then you may need a separate entry for each matching qtree on the volume.

`# Target         Type                            Disk    Files   Thold   Sdisk   Sfiles  
*                group@/vol/projects1            30G     -        -      25G     -  
*                group@/vol/projects1/proj1      30G     -        -      25G     -`

Users will receive an alert at 25G (soft limit) but will continue to write data until they reach 30G (hard limit). Administrators can also set a 'threshold' level which will cause an email alert but is not reported to users in their terminals or applications. CICPI quota alerts do not currently support alerts for quotas based on the number of files.

To increase the amount of data allowed for a particular project (or to decrease it), add a named entry (with the group name or qtree name instead of the asterisk), with group quotas you must be careful to include the qtree the data is in. For example -

`# Target         Type                            Disk    Files   Thold   Sdisk   Sfiles  
*                group@/vol/projects1            30G     -        -      25G     -  
*                group@/vol/projects1/proj1      30G     -        -      25G     -  
ad1234           group@/vol/projects1/proj1      90G     -        -      85G     -`

After making this change the quota would be re-initialised like this:

`quota off projects1``quota on projects1`

The quotas will not actually be enforced until the volume has been scanned, progress can be monitored with `quota status projects1`

If the quota for ad1234 was increased further (say from 90G to 120G) then it would be sufficient to use the quota resize command `quota resize projects1`

View the NetApp documentation for more details on how to configure and monitor quotas on NetApp fillers.

# Clustered data ONTAP (CDOT)

Configuring quotas in CDOT requires issuing commands instead of editing the quotas file.

To check if there is a default quota set up for a particular volume, issue the following commands after logging into the CDOT filer as a user with permissions to issue quota commands:

`cdot_filer::> volume quota policy rule show -volume project1 -target ""`

If no default quota is set up, you will get the following output:

`There are no entries matching your query.`

To set up a default quota for qtrees in a volume, issue the following:

`cdot_filer::> volume quota policy rule create -volume projects1 -target "" -policy-name default -type tree -disk-limit 30g -soft-disk-limit 20g`

To confirm that a default quota was created for the volume's qtree, issue the earlier command again:

`cdot_filer::> volume quota policy rule show -volume project1 -target ""`

Vserver: vserver       Policy: default           Volume: project1

                                               Soft             Soft  
                         User         Disk     Disk   Files    Files  
Type   Target    Qtree   Mapping     Limit    Limit   Limit    Limit  Threshold  
-----  --------  ------- -------  --------  -------  ------  -------  ---------  
tree   ""        ""      -            30GB      20GB       -        -          -

If this is the first time a quota has been set up for the volume, issue the quota off and quota on commands to reinitialize the quotas and get the new default quota into effect:

`cdot_filer::> quota off -foreground true -volume projects1  
[Job 3183] Job is queued: "quota off" performed on volume "projects1" in Vserver "vserver".  
[Job 3183] Job succeeded: Successful     
cdot_filer::> quota on -foreground true -volume projects1  
[Job 3184] Job is queued: "quota on" performed for quota policy "default" on volume "project1" in Vserver "vserver".  
[Job 3184] Running: Setting quota status.  
[Job 3184] Running: Sending quota rules. 2 Quota rules sent.                       
[Job 3184] Job succeeded: Successful`

## Changing an existing qtree quota

To check an existing quota for a qtree, issue the following:

`cdot_filer::> volume quota policy rule show -volume project1 -target proj1`

Vserver: vserver       Policy: default           Volume: project1

                                               Soft             Soft  
                         User         Disk     Disk   Files    Files  
Type   Target    Qtree   Mapping     Limit    Limit   Limit    Limit  Threshold  
-----  --------  ------- -------  --------  -------  ------  -------  ---------  
tree   proj1      ""      -             30GB      20GB       -        -          -

To change the quota:

`cdot_filer::> volume quota policy rule modify -volume projects1 -target proj1 -policy-name default -type tree -disk-limit 80g -soft-disk-limit 60g`

The quota will need to be resized to get into effect.

`cdot_filer::> quota resize -foreground true -volume projects1  
[Job 3197] Job is queued: "quota resize" performed for quota policy "default" on volume "projects1" in Vserver "vserver".  
[Job 3197] Running: Setting quota status.  
[Job 3197] Running: Sending quota rules. 2 Quota rules sent.                       
[Job 3197] Job succeeded: Successful`

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216775"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
