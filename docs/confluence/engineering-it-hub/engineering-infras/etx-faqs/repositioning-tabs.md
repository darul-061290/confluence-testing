# Repositioning Tabs from Bottom to Top in a Terminal Window

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860533/Repositioning+Tabs+from+Bottom+to+Top+in+a+Terminal+Window](repositioning-tabs.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109860533 |
| Space | EEKMS |
| Created | 2026-05-25T03:31:50.091Z |
| Created by | Govardhan Mallangi |
| Last updated | 2026-05-25T04:07:29.983Z |
| Last updated by | Govardhan Mallangi |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | support-agent, troubleshooting-article, none, vdi |

*This page is a read-only copy. Edits belong on the original.*

In RHEL 8 KDE (Konsole), the tab bar may appear at the bottom of the terminal window by default or due to configuration changes. This article explains how to reposition the tab bar to the top of the window for better usability.

# Issue

In RHEL 8 KDE, Konsole tabs are displayed at the bottom of the window by default. While this is normal behavior, some users may prefer the tabs to appear at the top.

# Cause

The possible cause for this issue is the default tab positioning setting in Konsole, which is configurable per user.

# Solution

To resolve this issue:

1.Open the Konsole window and click on **Settings** from the top menu, then select **Manage Profiles**.  
→ The profile management window will open.

*[attachment not copied: image-2026-5-25\_9-12-35.png]* [open the file](../../../assets/109860533/image-2026-5-25_9-12-35.png)

2. In the configuration window, navigate to **Tab Bar / Splitters** from the left panel. Under the **Appearance** section, set the **Position** option to **Above terminal area**.  
→ The tab bar position will be updated to the top.

*[attachment not copied: image-2026-5-25\_9-14-4.png]* [open the file](../../../assets/109860533/image-2026-5-25_9-14-4.png)

3. Click **Apply**, then click **OK** to save the changes.  
→ The tab bar will now be displayed at the top of the terminal window.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1042042"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
|  |  |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
