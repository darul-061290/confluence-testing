# The value isn’t changing, and jobs in LM queues are PEND, Is LALLOT stuck?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847188/The+value+isn+t+changing+and+jobs+in+LM+queues+are+PEND+Is+LALLOT+stuck</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109847188</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-10-03T12:02:36.938Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-11-25T06:29:06.109Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>4</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, faq-article, engineering-infrastructure, infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

To know more, see:

1. Check the LALLOT couple of times to see if it's stuck.  
   > bqueues (run multiple times with few seconds gap).
2. Check to see if LALLOT is stuck because RS cannot make use of available licenses.  
   > badmin licenses  
   If allotment > in-use then LALLOT being stuck doesn't matter.  
   Your jobs are in PEND due to other reasons.  
   Debug using: bjobs -l and RP codes.  
   There is no issue with LM or LALLOT for that matter.
3. If you see allotment < in-use as reported by "badmin licenses" and you also see the jobs are in PEND with RP "l" (license not available) then check to see if licenses are available using: <http://license-master.spd.analog.com/lm/bin/lm.cgi?view=2>OR Your traditional way of finding out if licenses are available.
4. If lot of licenses are available as reported by above page and yet you see "badmin licenses" reporting allotments < in-use then there could be network issue.  
   This issue can be resolved by admin running "badmin reconfig".
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333995"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
