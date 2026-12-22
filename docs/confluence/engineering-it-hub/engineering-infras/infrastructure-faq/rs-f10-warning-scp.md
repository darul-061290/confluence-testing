# RS/F10 WARNING, SCP Fails, Account setup prevents Kerberos Credential Forwarding

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840490/RS+F10+WARNING+SCP+Fails+Account+setup+prevents+Kerberos+Credential+Forwarding](rs-f10-warning-scp.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840490 |
| Space | EEKMS |
| Created | 2019-02-22T15:54:30.969Z |
| Created by | Richard Adams |
| Last updated | 2024-05-27T10:45:08.880Z |
| Last updated by | Poornauday Gurijala |
| Version | 8 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, infrastructure, troubleshooting-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

Error running RS/F10: WARNING, SCP Fails, Account setup prevents Kerberos Credential Forwarding

# Solution

To resolve this issue, see the following:

Your environment setup echo's back to standard out when you open a new terminal; this breaks Kerberos Ticket Forwarding.

Clean up your.alias,.cshrc.user,.cshrc.sup, or any other custom login files and/or anything you might have setup such that there is nothing echoed back to the terminal when opening a new window.

Any output from opening a new terminal can interfere with SCP.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047059"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
