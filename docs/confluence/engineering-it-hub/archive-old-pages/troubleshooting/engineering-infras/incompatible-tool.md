# Incompatible tool versions with IC20 Virtuoso version

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="incompatible-tool.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840449/Incompatible+tool+versions+with+IC20+Virtuoso+version</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840449</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2021-02-26T17:52:01.414Z</td></tr><tr><th>Created by</th><td>Anonymous</td></tr><tr><th>Last updated</th><td>2025-02-27T07:14:28.152Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>12</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, engineering-infrastructure, troubleshooting-article, virtuoso, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
