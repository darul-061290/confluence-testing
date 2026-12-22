# Spyglass waivers not working correctly

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840498/Spyglass+waivers+not+working+correctly](spyglass-waivers-n.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840498 |
| Space | EEKMS |
| Created | 2021-06-24T10:26:20.052Z |
| Created by | Former user (Deleted) |
| Last updated | 2024-05-27T10:48:28.679Z |
| Last updated by | Poornauday Gurijala |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, spyglass, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When running Spyglass lint, some messages remain even after specifying a waiver, while some messages are incorrectly waived off.

Many reports have this disclaimer at the top of the file.

**Note**: This report has been generated from an incomplete violation database,  
#    which can have been caused by an abnormal termination.  
#    Information contained in this report may be incorrect, and is useful only  
#    For investigating potential causes of the premature termination.

# Cause

The possible cause of this issue is due to the way the violation database is internally handled by SpyGlass.

# Solution

To issue is fixed in 2019.06-SP2-14 version of SpyGlass.

[EEHELP-74894](https://jira.analog.com/browse/EEHELP-74894)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047091"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
