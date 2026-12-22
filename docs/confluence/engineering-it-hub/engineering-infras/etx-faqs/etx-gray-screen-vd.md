# ETX - Gray screen (VDI) while launching ETX

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="etx-gray-screen-vd.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839917/ETX+-+Gray+screen+VDI+while+launching+ETX</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109839917</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-08-17T06:41:21.446Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2025-10-13T17:13:24.688Z</td></tr><tr><th>Last updated by</th><td>Nithin S</td></tr><tr><th>Version</th><td>19</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, eekms-kb-article, etx</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

When a user launches the ETX profile, the caller sees a blank, greyed screen.

# Cause

The possible causes for this issues are as follows:

1. Corrupt ".KDE" directory in the user's home directory.
2. Kerberos issue on the machine.

# Solution

To resolve this issue, see the following:

## Solution for corrupt .KDE directory

To resolve corrupt .KDE directory, do the following:

1. Close all your active & suspended ETX sessions.
2. Open File Explorer on laptop and enter " \\[cifs.adbldesign.analog.com](http://cifs.adbldesign.analog.com)\<Username> " in the Quick Access window. (For the complete "CIFS Server list," other than Bangalore scroll to the bottom of the page.)
3. Rename .kde folder to .kde\_old
4. Start a new ETX session

**Note**: These steps help resolve the issue caused by a corrupt .KDE directory in your home directory.

## Solution for Kerberos issue

To resolve Kerberos issue, do the following:

1. Go to user's machine via SSH and check if we encounter any 'Permission denied' errors.  
   # ssh [username-lx01.adbldesign.analog.com](http://username-lx01.adbldesign.analog.com)  

   ![Screenshot 2023-07-24 090248.png](../../../assets/109839917/Screenshot%202023-07-24%20090248.png)
2. Try with 'kdestroy; kinit'. If the issue still persists, reach out to senior support to reinstall 'Kerberos' on the machine.

**Note**: Due to a Kerberos issue on the machine, the home directory cannot be mounted, resulting in a grey screen error. Deleting/renaming . KDE via CIFS will not resolve the issue in this case. To fix this, reach out to senior support.

## Other cases for Gray screen issue

Following are a few more possible actions to avoid grey screens:

1. Check root volume full or not.
2. Check /tmp full or not
3. Check permissions of .kde directory on user's home directory, the default permissions were 700.  
   `ls -ld /home/username/.kde`

## CIFS servers list

<span id="site"></span><span id="cifs-hostname"></span>

<table class="wrapped"><colgroup><col/><col/></colgroup><tbody><tr><th><p>Site</p></th><th><p>CIFS hostname</p></th></tr><tr><td><p>Ashburn</p></td><td><p>\\<a href="http://cifs.engus1.analog.com">cifs.engus1.analog.com</a>\</p></td></tr><tr><td><p>Bangalore</p></td><td><p>\\<a href="http://cifs.adbldesign.analog.com">cifs.adbldesign.analog.com</a>\</p></td></tr><tr><td><p>Beijing</p></td><td><p>\\<a href="http://cifs.bdcdesign.analog.com">cifs.bdcdesign.analog.com</a>\</p></td></tr><tr><td><p>Cairo</p></td><td><p>\\<a href="http://cifs.caidesign.analog.com">cifs.caidesign.analog.com</a>\</p></td></tr><tr><td><p>Cavite</p></td><td><p>\\<a href="http://cifs.adgtdesign.analog.com">cifs.adgtdesign.analog.com</a>\</p></td></tr><tr><td><p>Colorado</p></td><td><p>\\<a href="http://cifs.csdesign.analog.com">cifs.csdesign.analog.com</a>\</p></td></tr><tr><td><p>Limerick</p></td><td><p>\\<a href="http://cifs.adbvdesign.analog.com">cifs.adbvdesign.analog.com</a>\</p></td></tr><tr><td><p>Munich</p></td><td><p>\\<a href="http://cifs.mundesign.analog.com">cifs.mundesign.analog.com</a>\</p></td></tr><tr><td><p>Milan</p></td><td><p>\\<a href="http://mlnntap-cifs.engeu1.analog.com">cifs.engeu1.analog.com</a>\</p></td></tr><tr><td><p>Santa Clara</p></td><td><p>\\<a href="http://cifs.adsiv.analog.com">cifs.adsiv.analog.com</a>\</p></td></tr><tr><td><p>Valencia</p></td><td><p>\\<a href="http://cifs.valdesign.analog.com">cifs.valdesign.analog.com</a>\</p></td></tr><tr><td><p>Wilmington</p></td><td><p>\\<a href="http://cifs.adsdesign.analog.com">cifs.adsdesign.analog.com</a>\</p></td></tr></tbody></table>

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043901"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
