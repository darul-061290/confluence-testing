# IMPLIC-90 in write_db when using hierarchical def files

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="implic-90-in-write.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840447/IMPLIC-90+in+write_db+when+using+hierarchical+def+files</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840447</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2020-10-27T21:35:32.297Z</td></tr><tr><th>Created by</th><td>Former user (Deleted)</td></tr><tr><th>Last updated</th><td>2024-05-27T10:47:02.268Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>6</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, engineering-infrastructure, troubleshooting-article, cadence, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
