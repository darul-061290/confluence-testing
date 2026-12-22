# Account Types

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847752/Account+Types](account-types.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847752 |
| Space | EEKMS |
| Created | 2024-05-03T07:00:06.497Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-05-30T13:10:44.722Z |
| Last updated by | Nivaldo Junior |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engis, user, informational-article, unix, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
