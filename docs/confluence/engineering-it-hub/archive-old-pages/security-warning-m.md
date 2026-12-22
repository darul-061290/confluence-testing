# Security Warning - Milan VDI

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="security-warning-m.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840431/Security+Warning+-+Milan+VDI</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840431</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-09-26T09:37:55.640Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2024-11-21T06:06:43.978Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>14</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, etx, adflow, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

In a recent VDI migration from Valencia to Milan, users encountered a security warning when launching the Milan VDI, as follows:

![image-2023-9-26_15-14-2.png](../../assets/109840431/image-2023-9-26_15-14-2.png)

# Solution

To resolve this issue, do the following:

**Note**: This resolution is from support team.

1. Kill the "otetxcn" process running on the VDI as shown below  
   # ps -ef | grep -i etx  
   # sudo kill -9 <pid>
2. Reinstall the "otetxcn" service on the machine using below commands  
   # sudo /cad/adi/admin/ETX/install\_etxcn.sh -u (to uninstall package)  
   # sudo /cad/adi/admin/ETX/install\_etxcn.sh -i (to install package)
3. Now ask user to give a try to launch the VDI.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1355440"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
