# IMPLIC-90 in write_db when using hierarchical def files

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840447/IMPLIC-90+in+write\_db+when+using+hierarchical+def+files](implic-90-in-write.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840447 |
| Space | EEKMS |
| Created | 2020-10-27T21:35:32.297Z |
| Created by | Former user (Deleted) |
| Last updated | 2024-05-27T10:47:02.268Z |
| Last updated by | Poornauday Gurijala |
| Version | 6 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, engineering-infrastructure, troubleshooting-article, cadence, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

Voltus is reporting the following errors when it tries to write\_db:

- ADI Info: Finished SDC\_static Power & Rail Analysis for func\_ffg\_bcv\_125\_cbest - 0 - 0  
  \*\*ERROR: (IMPLIC-90): This command does not have the necessary license to run with the current base license 'vtsl' and there are no optional licenses installed that can enable this command using the current base-license of 'vtsl'.
- Use 'set\_license\_check -status' to see the current licenses in use and for more information.  
  \*\*ERROR: (UI-650): write\_db command is not supported with read\_hierarchical\_def flow as it does not have the necessary license to run.

When reading multiple def files in read\_def command.

# Solution

To resolve this issue, an additional licence is required when starting PWR/rail analysis.

Add the following option in PWR\_CMD or RAIL\_CMD in PROJECT\_VARS

`voltus -lic_startup_extra invsb`

[EEHELP-62548](https://jira.analog.com/browse/EEHELP-62548)

[EEHELP-61456](https://jira.analog.com/browse/EEHELP-61456)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044565"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
