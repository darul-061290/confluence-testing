# How can I use cron to auto-update my work area?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-can-i-use-cron.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848092/How+can+I+use+cron+to+auto-update+my+work+area</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109848092</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-02T09:11:42.369Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-12-11T10:32:31.662Z</td></tr><tr><th>Last updated by</th><td>Prarthana Ajith</td></tr><tr><th>Version</th><td>4</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>sos-faq, user, faq-article, sos, design-data-management, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

Workarea updates take a long time. So, many SOS users find it convenient to have their workarea automatically updated once a day.

For example, you could have your workarea updated during the night so that it is up-to-date when you arrive at work.

You will need to pick an update time that suits the remote site(s) you are working with, as you will want to capture their latest check-ins before you update.

To use cron to perform the update:

1. In a unix terminal, type `crontab -e`
2. This takes you into an editor. The editor is vi by default - to change this  
   `setenv EDITOR <your favourite text editor>`For example, `setenv EDITOR emacs`
3. Add the line, see the example below:  
   `00 7 * * * cd <path to your sos workarea>;/cad/adi/bin/xsoscmd update`
4. Quit the editor and you are done. Verify by typing `crontab -l`

The above example will cause the sos workarea given by path <path to my workarea> to update at 7am each morning. You will need to change to suit your time and your workarea path. Make sure you put in the root workarea path i.e. the directory containing the folder .SOS.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1215938"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
