# VNC Screen Resolution

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842724/VNC+Screen+Resolution>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109842724 |
| Space | EEKMS |
| Created | 2018-10-23T08:21:08.062Z |
| Created by | Former user (Deleted) |
| Last updated | 2025-02-27T07:22:51.514Z |
| Last updated by | Former user (Deleted) |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, infrastructure, engineering-infrastructure, how-to-article, cadence, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Summary

This article provides information on VNC screen resolution.

The following topics are discussed in this article:

1. Request for Resolution change
2. There is only one screen resolution setting available in my Linux session
3. Linux screen Resolution
4. VNC Resolution

# Procedure

To check current resolution, do the following:

1. Type ***xrandr***  to get the available resolutions.

   *[attachment not copied: xrandr (1).jpg]* [open the file](https://confluence.analog.com/download/attachments/109842724/xrandr%20%281%29.jpg)

   **Note**: The "**\***" refer as denote current resolution.
2. Select the right resolution.  
   *Type  xrandr -s  n    Example:* ***xrandr -s 1***
3. If you don't find the list of resolution, create a file name as /home/userid/.vnc/.config add following resolutions:

   *[attachment not copied: image2018-10-26\_17-56-20.png]* [open the file](https://confluence.analog.com/download/attachments/109842724/image2018-10-26_17-56-20.png)

   *[attachment not copied: image2018-10-26\_17-55-12.png]* [open the file](https://confluence.analog.com/download/attachments/109842724/image2018-10-26_17-55-12.png)
4. Create new session for putty. 

   ***[attachment not copied: image2018-10-26\_16-57-37.png]***[**open the file**](https://confluence.analog.com/download/attachments/109842724/image2018-10-26_16-57-37.png)

   ***[attachment not copied: image2018-10-26\_17-0-12.png]***[**open the file**](https://confluence.analog.com/download/attachments/109842724/image2018-10-26_17-0-12.png)
5. After Creating the new session login to VNC server using new desktop.

   *[attachment not copied: image2018-10-26\_17-1-38.png]* [open the file](https://confluence.analog.com/download/attachments/109842724/image2018-10-26_17-1-38.png)

**Related issues**

[EEHELP-3041](https://jira.analog.com/browse/EEHELP-3041)

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
