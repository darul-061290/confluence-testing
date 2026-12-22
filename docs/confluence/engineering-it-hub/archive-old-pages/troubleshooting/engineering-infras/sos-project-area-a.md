# SOS Project Area Access Issues

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840494/SOS+Project+Area+Access+Issues](sos-project-area-a.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840494 |
| Space | EEKMS |
| Created | 2019-03-19T13:29:02.509Z |
| Created by | Anonymous |
| Last updated | 2024-05-27T10:45:16.597Z |
| Last updated by | Poornauday Gurijala |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, engineering-infrastructure, troubleshooting-article, unix, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

I was added to a project in SOS but I can not populate the database. I'm seeing errors when running the *project*command about permissions and/or that cad.paths cannot be found.

# Solution

To resolve this issue, do the following:

1. Ensure you are a member of the UNIX group associated with the project: Open a new terminal and run the *groups*command
   1. If you are not a member of the UNIX group (note in come case for SOS projects the group will be *cicpi)*try:

      1. Logging out and back in
      2. Doing an *su - <your\_unix\_UID>*in a new terminal
      3. Do an *ssh localhost*in a new terminal
   2. Rerun the *groups*Command
   3. Change directories into the project area and do a list command
2. Ensure that you have a */nobackup*area by simply CD-ing into */nobackup/<your\_unix\_UID>*
3. Ensure that you have been added with the permissions you expect on the CICPI member managemnt page for the project

If you need a /nobackup or addition to a group, do the following:

1. For a /nobackup area please request this via an EE Help Ticket, be sure to specify the site location where you need the /nobackup area, for example: San Jose
2. If you are not in the necessary UNIX group for access to the project area:  
   1. Being added to a project by a project Admin should fix this
   2. If you are still having trouble open an EE Help ticket, please be sure to provide the project name and the group you believe is granting access to that project.

[EEHELP-16105](https://jira.analog.com/browse/EEHELP-16105)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047083"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
