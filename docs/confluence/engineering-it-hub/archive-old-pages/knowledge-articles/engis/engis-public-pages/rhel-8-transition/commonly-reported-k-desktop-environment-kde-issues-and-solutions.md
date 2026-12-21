# Commonly reported K Desktop Environment (KDE) issues and solutions

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337022805/Commonly+reported+K+Desktop+Environment+KDE+issues+and+solutions>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1350653294 |
| Space | ENGIS |
| Created | 2025-03-04T15:13:17.361-05:00 |
| Created by | James Brady |
| Last updated | 2025-03-06T16:53:58.994-05:00 |
| Last updated by | James Brady |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Since the rollout of RHEL8, there has been an increase in reported issues related to the K Desktop Environment (KDE). The issues are varied, and not all users experience them. This has hindered efforts to develop a systematic solution. Several root causes have been identified, and IT and EE are in the process of developing a flow to resolve the most common issues in one step.

These issues have the potential to affect anyone using the KDE desktop environment. While not exclusively related to EE tools, a high number of cases were reported by users of Cadence Virtuoso and ADE L/XL/Explore/Assembler. The most commonly reported issues are listed here.

IT is developing an automated solution for these issues. Details will be communicated once it is deployed. For now, if you are experiencing any of the issues listed on the webpage, please log an [IT Service ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket), and the frontline IT staff will manually apply the fix to your VDI. Please note, the fix will require a reboot of your VDI.

This page will be updated with the latest information relating to the issues and their solutions.

# Incorrect taskbar icons, or icons showing as exclamation marks.

For example:  
![](https://jira.analog.com/secure/attachment/1788861/image.png)

## Cause

This issue is caused by conflicts from cached CentOS7 data in `~/.cache`.

In Linux, the `~/.cache` directory is used to store cache files for various applications and processes. Applications create cache files in `~/.cache` to store data that can be quickly accessed later. Data cached from the CentOS7 KDE environment is causing compatibility issues with the RHEL8 KDE environment.

## Solution

Removing the `~/.cache` folder forces the applications to rebuild their cached files again, which removes any conflicts caused by CentOS7. This step has been included in the IT automated solution for these issues. Please log an [IT Service ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket), and the frontline IT staff will manually apply the fix to your VDI.

# Missing menu bar.

For example:

*[attachment not copied: CIW\_missing\_menu.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337022805/CIW_missing_menu.png)

  
  
In general, the menu bar options are controlled, and can be customized, through the Window Decorations settings page:  

*[attachment not copied: image-2025-3-5\_13-13-7.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337022805/image-2025-3-5_13-13-7.png)

## Cause

A change in the way KDE stores the Window Decorations settings between CentOS7 and RHEL8 means that Window Decoration settings do not reflect correctly. 

## Solution

The best way to consistently remove conflicts from CentOS7 is to remove the ~/.config directory. This step has been included in the IT automated solution for these issues. Please log an [IT Service ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket), and the frontline IT staff will manually apply the fix to your VDI.

# Sluggish GUI performance

Please note, that there are many causes of sluggish GUI performance. Each case should be logged with IT for investigation.

*[attachment not copied: image-2025-3-5\_16-40-25.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337022805/image-2025-3-5_16-40-25.png)

## Cause

In some recent cases, sluggish GUI performance was traced to cached data in `~/.cache` from CentOS7, causing issues on RHEL8. This particularly affects Cadence Virtuoso and ADE L/XL/Explore/Assembler.

Similar to the icon issue mentioned above, in Linux, the `~/.cache` directory is used to store cache files for various applications and processes. Applications create cache files in `~/.cache` to store data that can be quickly accessed later. Data cached from the CentOS7 KDE environment is causing compatibility issues with the RHEL8 KDE environment.

## Solution

Removing the `~/.cache` folder forces the applications to rebuild their cached files again, which removes any conflicts caused by CentOS7. This step has been included in the IT automated solution for these issues. Please log an [IT Service ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket), and the frontline IT staff will manually apply the fix to your VDI.

# Opening the Dolphin file browser locks up you system

Opening the Dolphin file browser locks up your system and floods your screen with endless "Filesystem is not responding" error messages. For example:

*[attachment not copied: image-2025-3-5\_16-43-45.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337022805/image-2025-3-5_16-43-45.png)

## Cause

The issue is caused by the Dolphin file browser attempting to mount all directories under /proj, /proj\_nobackup, /home.

## Solution

IT have updated the settings to prevent this from happen. The fix has been applied globally, but individual VDIs need to be rebooted for the change to come into effect. This step has been included in the IT automated solution for these issues. Please log an [IT Service ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket), and the frontline IT staff will manually apply the fix to your VDI.
