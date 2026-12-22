# Sudo

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109845481/Sudo](sudo.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109845481 |
| Space | EEKMS |
| Created | 2024-05-08T12:25:51.197Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-05-30T13:07:24.932Z |
| Last updated by | Nivaldo Junior |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, engineering-infrastructure, vendor-tools, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

What is Sudo?

Sudo (pronounced soodoo) stands for "superuser do". Sudo is a free software utility that allows system administrators to give limited root access to users without having to give them the root password to a system. It also provides a logging service for all Sudo activities so that every command executed through Sudo can be tracked.

# How do I use Sudo?

In order to use the Sudo command you simply pre-pend the command to the front of any UNIX command that normally requires root privileges to execute and for which you have the Sudo privilege to execute. For example, if you do the following command:

cat /etc/shadow

you will get an error similar to the following:

cat: cannot open /etc/shadow

This is because the protections on the file /etc/shadow are set to root read only. However, if you have the sudo privilege to execute the cat command you can simply do:

sudo cat /etc/shadow

and you will see the contents of the file on your screen.

# How do I request sudo privileges?

If you need Sudo privileges on a particular workstation to perform your job, submit an EEHELP request at <http://eehelp.web.analog.com> . The EEHELP request will be reviewed by the manager of CAD System Administration and if sufficient need exists you will be given Sudo privileges.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1178293"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
