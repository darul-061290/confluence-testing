# P4 - How to Change Editor?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="p4-how-to-change-e.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840480/P4+-+How+to+Change+Editor</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840480</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-05-23T08:38:23.465Z</td></tr><tr><th>Created by</th><td>Former user (Deleted)</td></tr><tr><th>Last updated</th><td>2024-05-27T10:45:35.064Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>6</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, how-to-article, engineering-infrastructure, perforce, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

This article provides information on how to avoid creating a zombie process when changing the editor in p4v and how to change the default editor (gedit) to other editors (like gvim, etc.).

# Procedure

To change the default editor (gedit) to other editors (like gvim, etc.), do the following:

1. Go to Edit ->Preferences ->File editors →add
2. Select extension as . , application as /cad/adi/apps/gnu/linux/x86\_64/6/bin/gvim
3. Check the box “always use selected application”
4. Add any other extension that you normally use.
5. Restart p4v  

   ![p4-change editor.jpg](../../../../assets/109840480/p4-change%20editor.jpg)
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047004"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
