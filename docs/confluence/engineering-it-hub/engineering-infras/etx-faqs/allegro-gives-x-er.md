# Allegro gives "X Error: BadAccess" at startup

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840380/Allegro+gives+X+Error+BadAccess+at+startup](allegro-gives-x-er.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840380 |
| Space | EEKMS |
| Created | 2019-09-04T15:34:25.170Z |
| Created by | Fernando Sanchez |
| Last updated | 2024-05-27T10:46:03.077Z |
| Last updated by | Poornauday Gurijala |
| Version | 8 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, engineering-infrastructure, troubleshooting-article, etx, allegro, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When starting Allegro, or any of the Sigrity Tools (T2B, etc), from an ETX session you get the following error:

X Error:  BadAccess  
  Request Major code 100 ()  
  Error Serial #11  
  Current Serial #12

# Solution

To resolve this issue, use a 101 Keyboard layout when starting the application. Having a 105 key layout is common in non US countries like the ones in the EMEA region. The recommended way is to use the alternate keyboard layout while starting the application:

1. Ensure that ETX is configured with a 101 keyboard layout in the alternate keyboard configuration.  
   For example, UK101.
2. Open ETX menu
   1. Full screen: scroll to the top of the screen, click on the hamburger/menu icon
   2. Window: Right click on the title bar of the window  

      *[attachment not copied: image2019-9-4\_17-42-11.png]* [open the file](../../../assets/109840380/image2019-9-4_17-42-11.png)
3. Click on Input > Switch to Alternate Keyboard
4. Start Allegro, T2B or whichever tool you want
5. Click on Input > Switch to Primary Keyboard whenever you want to use the original layout

# References

Cadence Support article:  
Article (20489296) Title: "X Error: BadAccess" when executing Sigrity tools on an Exceed (EOD) terminal  
URL: <https://support.cadence.com/apex/ArticleAttachmentPortal?id=a1O3w000009bewYEAQ>

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043273"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
