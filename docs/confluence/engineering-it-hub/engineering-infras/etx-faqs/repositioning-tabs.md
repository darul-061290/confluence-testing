# Repositioning Tabs from Bottom to Top in a Terminal Window

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="repositioning-tabs.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860533/Repositioning+Tabs+from+Bottom+to+Top+in+a+Terminal+Window</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109860533</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-05-25T03:31:50.091Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2026-05-25T04:07:29.983Z</td></tr><tr><th>Last updated by</th><td>Govardhan Mallangi</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>support-agent, troubleshooting-article, none, vdi</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

In RHEL 8 KDE (Konsole), the tab bar may appear at the bottom of the terminal window by default or due to configuration changes. This article explains how to reposition the tab bar to the top of the window for better usability.

# Issue

In RHEL 8 KDE, Konsole tabs are displayed at the bottom of the window by default. While this is normal behavior, some users may prefer the tabs to appear at the top.

# Cause

The possible cause for this issue is the default tab positioning setting in Konsole, which is configurable per user.

# Solution

To resolve this issue:

1.Open the Konsole window and click on **Settings** from the top menu, then select **Manage Profiles**.  
→ The profile management window will open.

![image-2026-5-25_9-12-35.png](../../../assets/109860533/image-2026-5-25_9-12-35.png)

2. In the configuration window, navigate to **Tab Bar / Splitters** from the left panel. Under the **Appearance** section, set the **Position** option to **Above terminal area**.  
→ The tab bar position will be updated to the top.

![image-2026-5-25_9-14-4.png](../../../assets/109860533/image-2026-5-25_9-14-4.png)

3. Click **Apply**, then click **OK** to save the changes.  
→ The tab bar will now be displayed at the top of the terminal window.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1042042"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1"><br/></th><td colspan="1"><br/></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr></tbody></table>
