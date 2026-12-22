# Launch Failure - The client launcher timed out or the server did not respond

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="launch-failure-the.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840463/Launch+Failure+-+The+client+launcher+timed+out+or+the+server+did+not+respond</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840463</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2021-01-31T09:57:41.638Z</td></tr><tr><th>Created by</th><td>Pragul Rajendran</td></tr><tr><th>Last updated</th><td>2025-02-27T07:16:20.501Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>10</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, engineering-infrastructure, troubleshooting-article, etx, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

When a user attempts to launch an ETX session, the launcher doesn't gets triggered instead user encounters a pop-up message saying, "Launch Failure - The client launcher timed out or the server did not respond".

![image2021-1-31_15-36-31.png](../../../assets/109840463/image2021-1-31_15-36-31.png)

# Cause

The possible causes for this issue are as follows:

**Cause 1**: User is launching the ETX for the first time and they are attempting to launch an ETX session without installing Launcher MSI.

**Cause 2**: Cache in the browser in some way interfering with the launcher from being triggered.

# Solution

To resolve this issue, see the following:

## Solution to Cause 1

To resolve the Cause 1, do the following: 

1. Login to ETX webpage (e.g  for Bangalore site) <https://etx.adbldesign.analog.com/>  
   Note: Ensure lowercase is being used for the username. For example, prajendr is the correct user not PRajendr
2. Click on **User setting** on top right corner of the page.  

   ![image2021-1-31_15-50-40.png](../../../assets/109840463/image2021-1-31_15-50-40.png)
3. Click on **Client settings** and download and install the MSI launcher after agreeing to EULA.  

   ![image2021-1-31_16-6-33.png](../../../assets/109840463/image2021-1-31_16-6-33.png)
4. Now, it all set to lunch the ETX profile now.

## Solution to Cause 2

1. Click on three dots on top right corner of the browser window and click on **Settings.**

   ![image2021-1-31_16-15-1.png](../../../assets/109840463/image2021-1-31_16-15-1.png)
2. On left panel, click on **"**Privacy and Security**".  

   ![image2021-1-31_16-19-8.png](../../../assets/109840463/image2021-1-31_16-19-8.png)**
3. **Click on "**Clear browsing data**".  

   ![image2021-1-31_16-21-53.png](../../../assets/109840463/image2021-1-31_16-21-53.png)**
4. **Click on "**Clear data", ensure** that "**All time**" is selected in the drop down.  

   ![image2021-1-31_16-24-1.png](../../../assets/109840463/image2021-1-31_16-24-1.png)**
5. **We have cleared all browser cache now. Please try to launch the ETX profile now, it should be just fine.**

**Note**: Earlier mentioned steps are for chrome as a browser, it may vary for Firefox, Edge or IE browsers

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1046950"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
