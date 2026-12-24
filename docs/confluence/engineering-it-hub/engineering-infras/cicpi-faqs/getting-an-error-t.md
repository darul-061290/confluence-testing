# Getting an error to join a project using project -p

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849329/Getting+an+error+to+join+a+project+using+project+-p</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109849329</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-01T11:07:47.337Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-07T12:18:32.094Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

I have used project -p to join a project but I am getting the following error message:

Can not setup working directory. Please check group permissions for /proj/ad1234.

# Cause

This usually happens when the UNIX permissions are different between the originator of the project and a member, usually from another group, trying to join.

# Solution

To resolve this issue, contact your SysAdmin group.

They will ensure both people are in the same UNIX group. Once this is fixed, retry the `project -p`command.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1217065"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3><ul><li><a href="#issue">Issue</a></li><li><a href="#cause">Cause</a></li><li><a href="#solution">Solution</a></li></ul></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
