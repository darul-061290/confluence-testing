# I cannot login into my Linux VDI.

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="i-cannot-login-int.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840444/I+cannot+login+into+my+Linux+VDI.</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840444</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-05-01T12:35:44.972Z</td></tr><tr><th>Created by</th><td>Anonymous</td></tr><tr><th>Last updated</th><td>2026-05-30T13:00:14.249Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>14</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, linux, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

I cannot login to my Linux VDI via VNC or ETX.

# Solution

To resolve this issue, do the following:

First try logging into [AutoVM](https://getcad.eng.analog.com/index) with you Linux credentials.

1. If you can't log into AutoVM your account may be locked or you may have the wrong password.
   1. Be sure you are using your *Linux*password.
   2. Reset your password via the [Self Service](https://getcad.eng.analog.com/index) page.
2. If you can log into AutoVM, go to the Health Check Tab and run a health check on your system.
   1. If this comes back with good results, you may be connecting to an incorrect port.
      1. You can use PuTTY to log into your system without a desktop emulator like VNC or ETX and look for the process associated with your session. for example, do a *ps -ef | grep VNC.*
      2. You can always reboot your system.
   2. If it does not come back clean, you can reboot your VDI.
      1. If the reboot fails open a ticket with ENG IS/Linux Support from [GET-IT portal](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216744"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
