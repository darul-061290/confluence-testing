# Incompatible tool versions with IC20 Virtuoso version

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840449/Incompatible+tool+versions+with+IC20+Virtuoso+version](incompatible-tool.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840449 |
| Space | EEKMS |
| Created | 2021-02-26T17:52:01.414Z |
| Created by | Anonymous |
| Last updated | 2025-02-27T07:14:28.152Z |
| Last updated by | Former user (Deleted) |
| Version | 12 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, engineering-infrastructure, troubleshooting-article, virtuoso, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

cds20 does not open Virtuoso session.

# Cause

The possible cause of this issue is due to incompatibility with the older version of different tools loaded in the project.

Possible location: /proj/projectName/userName/config/adi\_modules/projectName/1.0

For example, `/proj/physdes05/eraines/config/adi_modules/physdes05/1.0`

# Solution

To resolve this issue, do the following:

1. Verify all modules loaded in 1.0 file. Identify old tool versions and replace them with new ones.
2. Re-run "pinit projectName"
3. Run "module list" command in the project directory and verify tool versions.
4. Re-run cds20

For known tool version compatibility list, see IC20 tool version compatibility list.

Users working on Dory projects ran cds20.No error or warning have been reported but Virtuoso didn't launch/started.

We found that older version of XCelium (`xlm/adi/18.03-s06`), not ADI default, was loaded in project config directory.

Loading new, ADI default module of xlm (module load xlm/adi/19.03-s13), solved the problem.

For real life example, see [Dory project](https://jira.analog.com/browse/EEHELP-71896).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044666"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
