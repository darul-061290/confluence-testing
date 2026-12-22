# Fix Small Fonts or Small Mouse Cursor in ETX on 4K Laptops

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="fix-small-fonts-or.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109838705/Fix+Small+Fonts+or+Small+Mouse+Cursor+in+ETX+on+4K+Laptops</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109838705</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-05-21T12:39:07.110Z</td></tr><tr><th>Created by</th><td>Former user (Deleted)</td></tr><tr><th>Last updated</th><td>2026-01-21T14:28:29.769Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>16</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, etx, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Users may encounter the following issues when using a high‑resolution (4K) Windows or macOS laptop with Exceed TurboX (ETX):

1. Small font size  
   **Error**: When the laptop is configured for a high resolution (mostly on 4K displays), ETX displays small fonts.
2. Small mouse cursor  
   **Error**: On 4K laptops, the mouse cursor appear smaller than expected.

# Solution

To resolve these issues:

## Solution for small fonts on high-resolution windows laptop

To correct the font scaling, change the High DPI scaling behavior from **Application** to **System**.

**Note**: This solution also applies to issues where a shared session appears oversized for the recipient. In some cases, shared‑session viewers can see only one‑quarter of the shared screen and must scroll to view the rest. Apply the following steps on both the user sharing the session and the user receiving the session.

1. Right-click the active ETX on the Windows taskbar.   

   ![image2019-5-21_18-18-20.png](../../../assets/109838705/image2019-5-21_18-18-20.png)
2. Right-click on ETX again.  

   ![image2019-5-21_18-19-17.png](../../../assets/109838705/image2019-5-21_18-19-17.png)
3. Select **Properties**.  

   ![image2019-5-21_18-20-2.png](../../../assets/109838705/image2019-5-21_18-20-2.png)
4. In the **Properties** window, click **Compatibility**tab.  

   ![s2-etx font issue.jpg](../../../assets/109838705/s2-etx%20font%20issue.jpg)
5. Click on **Change high DPI settings**.  

   ![s1-etx font issue.jpg](../../../assets/109838705/s1-etx%20font%20issue.jpg)
6. Tick **Override high DPI scaling** **behavior** check box.
7. Select **System** from the dropdown list and click **OK**.  

   ![s3-etx issue.png](../../../assets/109838705/s3-etx%20issue.png)
8. In the Properties window, click **Apply**, and then click **OK**. **![s4-etx issue.png](../../../assets/109838705/s4-etx%20issue.png)**
9. Suspend the active session and relaunch it.

## Solution for small fonts on high-resolution Mac laptop

**(From Opentext KB0785334)**

In Exceed TurboX, when resuming a session on a MacBook Pro display, the screen may not resize correctly. To resolve this issue:

Disable the DPI Awareness feature in the ETX Mac client. DPI Awareness allows remote applications to use full display resolution; disabling it forces macOS to scale the display for easier readability.

1. Go to Profile Settings.
2. Select Advanced Mode.
3. Navigate to Screen > Screen Size.
4. Disable **Use DPI-aware resolution for remote applications**.

## Solution for small mouse cursor on high‑resolution laptops

To increase the cursor size, adjust the cursor theme settings.

1. Open the Application Launcher and search for **Cursor Theme**.  

   ![image2021-12-6_16-5-25.png](../../../assets/109838705/image2021-12-6_16-5-25.png)
2. Open the Cursor Theme settings window.
3. You will see available cursor themes and size options.
4. The cursor size is shown as **resolution dependent**.  

   ![image2021-12-6_16-9-5.png](../../../assets/109838705/image2021-12-6_16-9-5.png)
5. Increase the cursor size to a larger, comfortable value.  

   ![image2021-12-6_16-10-34.png](../../../assets/109838705/image2021-12-6_16-10-34.png)

The mouse cursor should now appear at a usable size.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043905"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
