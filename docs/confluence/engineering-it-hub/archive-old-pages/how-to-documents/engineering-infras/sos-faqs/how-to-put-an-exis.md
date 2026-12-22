# How to put an existing library under SOS control?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-to-put-an-exis.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848078/How+to+put+an+existing+library+under+SOS+control</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109848078</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-02T08:55:29.400Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-06T05:53:19.996Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>how-to-article, sos-faq, user, sos, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

This article provides information on how to put an existing library under SOS control.

# Procedure

**Note**: It is recommended that this is done by the Project Admin.

There are two methods of doing this:

## Method 1

If the library was previously managed by VersionSync? or not under any Design Manager, you can put it under SOS Control.

**Note:** If you were using VersionSync? only the latest revision of your cellviews will be available when you move to SOS. It is recommended you keep a backup of the VersionSync? library if you anticipate needing to refer to previous versions of the cellviews.

- Copy the library to the *cadenceLibs* directory of your SOS workarea.
- If the library was previously under VersionSync? control you will need to remove the .VSVAULT directory  
  `cd <lib_dir>; /bin/rm -rf .VSVAULT`
- While you are in <lib\_dir> make the cdsinfo.tag file writable:  
  `chmod +w cdsinfo.tag`

Open the cdsinfo.tag file using a text editor and change the line starting with DMTYPE so that it reads DMTYPE sos

- To refresh the library manager, in the CIW type `ddUpdateLibList`

On the library RMB (right mouse button) click, the SOS command *Check In/Out Update* should now be active. If it is not, restart Cadence and repeat.

- To make an initial check in of all the cells in the library, right click and select *Check-In*. After a time the entire library contents should be presented in a list.
- Click on *OK* to begin checking in.
- Verify they have been checked into SOS by looking in the SOS GUI.
- Before using the newly checked in library, follow the instructions on Using the SOS library.

## Method 2

- Copy the library into your SOS Workarea.
- In the *Library Manager*, right click on the library name and select *ADI Put under SOS Design Management*.
- Click on *OK.*
- Verify they have been checked into SOS by looking in the SOS GUI.
- Before using the newly checked in library, follow the instructions on Using the SOS library.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216092"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
