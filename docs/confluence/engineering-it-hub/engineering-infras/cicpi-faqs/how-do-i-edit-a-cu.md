# How do I edit a customised ACL sosd.cfg if required?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848895/How+do+I+edit+a+customised+ACL+sosd.cfg+if+required</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109848895</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-01T10:06:06.557Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-07T04:55:41.496Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

To edit the content of the sosd.cfg file, make a copy of the file located on the SOS server using the sosadmin command [getcfg](http://www.adbvdesign.analog.com/cad/sosDocumentation)

`sosadmin getcfg server-name proj_name unix server destination file`

Update the temporary file with required changes (i.e. /tmp/ad1234.log) and then update the modified sosd.cfg file on the SOS server using the command putcfg.

`sosadmin putcfg server_name proj unix server destination file`

For more information on sosadmin commands, see ClioSoft documentation.

`sosadmin help`

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216745"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
