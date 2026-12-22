# Percipient/ pi: 403 client error, no license

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840482/Percipient+pi+403+client+error+no+license](percipient-pi-403.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840482 |
| Space | EEKMS |
| Created | 2021-03-10T15:33:31.356Z |
| Created by | Former user (Deleted) |
| Last updated | 2024-05-27T10:48:04.756Z |
| Last updated by | Poornauday Gurijala |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, engineering-infrastructure, troubleshooting-article, virtuoso, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

None of the *pi* and *adv* commands work and VersIc seemed to be disabled in Virtuoso.

 It visible in the following command line:

`> pi up`

ERROR:Workspace Error.

Client error : 403 Client Error.

No available license.

# Cause

The possible cause of this issue is  that Methodics Percipient client specification got messed up.

# Solution

To resolve this issue, use the following command:

`pi ws refresh --reset`

Then test if this fixed thigns by running a pi command such as "`pi ws st -v`" or "`pi up`" ...

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047024"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
