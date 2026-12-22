# VPN Internal authentication error and DUO setup

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="vpn-internal-authe.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109838997/VPN+Internal+authentication+error+and+DUO+setup</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109838997</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2021-01-07T11:03:02.762Z</td></tr><tr><th>Created by</th><td>Ali Mansoor</td></tr><tr><th>Last updated</th><td>2025-02-27T07:23:34.770Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, duo, vpn, cadence, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Getting  internal authentication error While connecting SDC VPN.

![internal authentication2 .png](../../../../../assets/109838997/internal%20authentication2%20.png)

# Solution

To resolve this issue, setup automatic DUO push.

To setup automatic DUO push, do the following:

1. Login to <https://duo2fa.eng.analog.com/>  

   ![DUO login.png](../../../../../assets/109838997/DUO%20login.png)
2. Choose [2FA Device Management](https://duo2fa.eng.analog.com/duo_private).  

   ![Choose 2fa device management.png](../../../../../assets/109838997/Choose%202fa%20device%20management.png)
3. Try one of the following options and authenticate.
   - Send me a push
   - Call me
4. You will get the My settings and devices.  

   ![image2021-1-7_17-2-59.png](../../../../../assets/109838997/image2021-1-7_17-2-59.png)
5. Change the option **When I log in:** **Automatically send this device a Duo Push**And save it.

This resolves the internal authentication error.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408165"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
