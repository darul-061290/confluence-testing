# How do I run cicpid in debug mode to diagnose recent failures?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-do-i-run-cicpi.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849007/How+do+I+run+cicpid+in+debug+mode+to+diagnose+recent+failures</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109849007</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-01T10:13:17.582Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-07T06:57:50.176Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Note**: Continuously running cicpid in debug mode will significantly increase the size of the cicpid.log file.

To diagnose recent failures:

1. Ensure that there are no jobs running on the server. You can do this via the following:
   1. Click on the *Admin*button on the upper right hand corner of the page.
   2. Click on the *Edit CICPID*button.
   3. Scroll down to the server whose daemon you need to upgrade.
   4. Click the *jobs*link on the right to see if there are any jobs currently running.
   5. If it says *Running: 0*, you can continue. If there are jobs running, wait until there are no jobs running to continue.
2. From a terminal, login to the server *as root*. Stop the cicpid process if you haven't already done so.
3. Run the command `source /cad/adi/etc/cad.bashrc`
4. Run `module load perl`
5. To turn on extra debug logging, run

   ```
   /cad/adi/apps/adi/cicpi/bin/cicpid -level=3
   ```
6. Use the *-fg*option if you want to keep the process in the foreground  
   `/cad/adi/apps/adi/cicpi/bin/cicpid -level=3 -fg`
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216840"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
