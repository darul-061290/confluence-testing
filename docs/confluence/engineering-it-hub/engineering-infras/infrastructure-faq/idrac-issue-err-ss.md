# iDrac issue ERR_SSL_PROTOCOL_ERROR

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839882/iDrac+issue+ERR_SSL_PROTOCOL_ERROR</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109839882</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-12-26T03:24:54.022Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2025-02-27T07:13:42.842Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>10</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>infrastructure, user, troubleshooting-article, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

In recent days we are seeing an error message " **ERR\_SSL\_PROTOCOL\_ERROR** " while login to the iDrac page.

![image-2023-12-26_8-59-57-1.png](../../../assets/109839882/image-2023-12-26_8-59-57-1.png)

# Cause

The possible cause of this issue is that Chrome and Edge do not support older idrac versions; only IE supports them, and we also need to use older Java in some cases in IE, so we see this error message on the browsers.

# Solution

To resolve this issue, do the following:

1. Create a ETX session or ssh to the below machine.  
   **ssh [despaill6-lx01.engus1.analog.com](http://despaill6-lx01.engus1.analog.com)**
2. Load the default the Firefox module and launch the Firefox.  
   **# module avail firefox  ( To check Firefox available****versions)****# module load firefox/adi/45.0****# firefox &**
3. We may see messages on the browser, please follow below setup.
   1. Click on **Advanced** Option **![image-2023-12-26_9-10-1-1.png](../../../assets/109839882/image-2023-12-26_9-10-1-1.png)**
   2. Select ****Add Exception****![image-2023-12-26_9-11-46-1.png](../../../assets/109839882/image-2023-12-26_9-11-46-1.png)
   3. Select **"Confirm Security Exception",** now the Firefox will be opened**.**![image-2023-12-26_9-12-7-1.png](../../../assets/109839882/image-2023-12-26_9-12-7-1.png)
4. Enter the Drac username and password manually on the page.

**Note**: Sometimes launching Firefox is slow on the VDI. Please wait until it opens.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044530"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
