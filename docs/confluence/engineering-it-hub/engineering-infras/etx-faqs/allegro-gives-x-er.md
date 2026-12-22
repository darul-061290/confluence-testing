# Allegro gives "X Error: BadAccess" at startup

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="allegro-gives-x-er.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840380/Allegro+gives+X+Error+BadAccess+at+startup</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840380</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-09-04T15:34:25.170Z</td></tr><tr><th>Created by</th><td>Fernando Sanchez</td></tr><tr><th>Last updated</th><td>2024-05-27T10:46:03.077Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, engineering-infrastructure, troubleshooting-article, etx, allegro, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

      ![image2019-9-4_17-42-11.png](../../../assets/109840380/image2019-9-4_17-42-11.png)
3. Click on Input > Switch to Alternate Keyboard
4. Start Allegro, T2B or whichever tool you want
5. Click on Input > Switch to Primary Keyboard whenever you want to use the original layout

# References

Cadence Support article:  
Article (20489296) Title: "X Error: BadAccess" when executing Sigrity tools on an Exceed (EOD) terminal  
URL: <https://support.cadence.com/apex/ArticleAttachmentPortal?id=a1O3w000009bewYEAQ>

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043273"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
