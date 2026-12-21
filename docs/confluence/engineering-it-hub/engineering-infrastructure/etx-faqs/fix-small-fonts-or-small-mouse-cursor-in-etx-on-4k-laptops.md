# Fix Small Fonts or Small Mouse Cursor in ETX on 4K Laptops

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109838705/Fix+Small+Fonts+or+Small+Mouse+Cursor+in+ETX+on+4K+Laptops>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109838705 |
| Space | EEKMS |
| Created | 2019-05-21T12:39:07.110Z |
| Created by | Former user (Deleted) |
| Last updated | 2026-01-21T14:28:29.769Z |
| Last updated by | Sidhartha Mohanty |
| Version | 16 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, etx, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

   *[attachment not copied: image2019-5-21\_18-18-20.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/image2019-5-21_18-18-20.png)
2. Right-click on ETX again.  

   *[attachment not copied: image2019-5-21\_18-19-17.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/image2019-5-21_18-19-17.png)
3. Select **Properties**.  

   *[attachment not copied: image2019-5-21\_18-20-2.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/image2019-5-21_18-20-2.png)
4. In the **Properties** window, click **Compatibility**tab.  

   *[attachment not copied: s2-etx font issue.jpg]* [open the file](https://confluence.analog.com/download/attachments/109838705/s2-etx%20font%20issue.jpg)
5. Click on **Change high DPI settings**.  

   *[attachment not copied: s1-etx font issue.jpg]* [open the file](https://confluence.analog.com/download/attachments/109838705/s1-etx%20font%20issue.jpg)
6. Tick **Override high DPI scaling** **behavior** check box.
7. Select **System** from the dropdown list and click **OK**.  

   *[attachment not copied: s3-etx issue.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/s3-etx%20issue.png)
8. In the Properties window, click **Apply**, and then click **OK**. ***[attachment not copied: s4-etx issue.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/s4-etx%20issue.png)**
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

   *[attachment not copied: image2021-12-6\_16-5-25.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/image2021-12-6_16-5-25.png)
2. Open the Cursor Theme settings window.
3. You will see available cursor themes and size options.
4. The cursor size is shown as **resolution dependent**.  

   *[attachment not copied: image2021-12-6\_16-9-5.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/image2021-12-6_16-9-5.png)
5. Increase the cursor size to a larger, comfortable value.  

   *[attachment not copied: image2021-12-6\_16-10-34.png]* [open the file](https://confluence.analog.com/download/attachments/109838705/image2021-12-6_16-10-34.png)

The mouse cursor should now appear at a usable size.

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
