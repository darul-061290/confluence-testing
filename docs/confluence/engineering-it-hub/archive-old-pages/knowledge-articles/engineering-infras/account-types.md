# Account Types

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="account-types.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847752/Account+Types</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109847752</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-03T07:00:06.497Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:10:44.722Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>9</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>engis, user, informational-article, unix, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

At ADI there are several different types of UNIX (Linux/Solaris) accounts at the different R&D sites, as well as different types of access and disk space policies. The information provided here is a high-level view of the different account types and information regarding disk space management.

# Account Types

- **A Standard Network Based Account**  is an account created on a network disk location and is created for a user at their home site or where they will work extensively. In the case of a Network account, overall space usage is monitored. The space available for this type of account is typically comparable to a  Workstation Based Account, but account access is not workstation dependent, and space is more easily manipulated. Many smaller sites may have all of the local users on a network disk location.

- **A Guest Account**  is an account created with limited space on a network disk location. This account is for users who are visiting a site or need to log into a site to collaborate with other users at that site but will not be using the account as their primary login. The space allocated for this type of account is fairly small. Should more space be required by the account owner, the account would be relocated and converted into a Standard Network Based Account. This type of account is also not workstation dependent, however different sites may have different implementations of the guest account. Different sites may have different backup and cleanup policies for this type of account or restrict access to certain machines. For a list of R&D Sites with guest machines and their naming, click here.
- **A Restricted Access Account**  is an account that has been flagged by ADI Corporate as a restricted access or export restricted account, typically a Vendor, Contractor or Chinese National and will be treated as a Standard Network Based Account. This type of account will have access limited to a smaller subset of machines, data and resources, and will never be treated as a Guest Account.

# Space Usage Guidelines and Helpful Commands

Space usage is not typically policed by your Systems Administrators; it falls to the end user to manage the space they have available. However, at most sites, support teams do utilize disk space quotes and logical volumes. Logical Volumes are used to dynamically increase and decrease disk size and quotas are a way to limit the growth of specific disk locations. Quotas are in place on user account areas for several reasons, including but not limited to data backup resources, network resource management, and performance. That being said, you may find yourself in a situation where you need to assess you disk usage and create space by moving or removing data. The information provided here is intended to give you a good starting place to do that assessment.

All users will have different space and data retention needs depending on their roll at ADI, what they are working on, and what product line they are working for. However, before requesting additional space, or removing data, regardless of your roll, project or account type, consider the following:

- Proj Areas: Are you working out of a project area or out of your home directory?
- Simulation Output Data: Where are you writing your simulation data output?
- No Backup Area: Does your division have a no backup area available, and could you utilize this location?
- Archive: Does your division have a data archiving system available, and can you archive off your key data before cleaning up?
- Backup Policy: What is my site's policy regarding user and/or project data backups in case you need to restore something?

# Commands

When using the ls command pass the -lart flags to the command. This will show you the time stamps of the files and directories in your current working directory and sort them in reverse allowing you to see what has been accessed most recently at the bottom to the least recently at the top. Command example: ls -lart

Use the du command to determine the size of a particular file, directory or a directories content. Pass this command with the -sk (kilobytes) -h (human readable) flags and specify a file or directory name or use wild cards. For example:

- du -sk \*
- du -h cadence
- du -sk out\*

The df command can tell you where your current working directory is physically located and what sort of space is available. Use df -k to show you all the mounts, mount details, and space usage for these mounts. A df -k . will show you mount details and usage only in the current working directory.

If you have additional questions regarding any of the information on this page, please contact your local support group for further information.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1421131"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options. </ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/><br/></p><p></p></div></td></tr></tbody></table>
