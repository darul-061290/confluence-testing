# ETX - Gray screen (VDI) while launching ETX

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839917/ETX+-+Gray+screen+VDI+while+launching+ETX](etx-gray-screen-vd.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109839917 |
| Space | EEKMS |
| Created | 2023-08-17T06:41:21.446Z |
| Created by | Govardhan Mallangi |
| Last updated | 2025-10-13T17:13:24.688Z |
| Last updated by | Nithin S |
| Version | 19 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, eekms-kb-article, etx |

*This page is a read-only copy. Edits belong on the original.*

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

   *[attachment not copied: Screenshot 2023-07-24 090248.png]* [open the file](../../../assets/109839917/Screenshot%202023-07-24%20090248.png)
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

| Site | CIFS hostname |
| --- | --- |
| Ashburn | \\[cifs.engus1.analog.com](http://cifs.engus1.analog.com)\ |
| Bangalore | \\[cifs.adbldesign.analog.com](http://cifs.adbldesign.analog.com)\ |
| Beijing | \\[cifs.bdcdesign.analog.com](http://cifs.bdcdesign.analog.com)\ |
| Cairo | \\[cifs.caidesign.analog.com](http://cifs.caidesign.analog.com)\ |
| Cavite | \\[cifs.adgtdesign.analog.com](http://cifs.adgtdesign.analog.com)\ |
| Colorado | \\[cifs.csdesign.analog.com](http://cifs.csdesign.analog.com)\ |
| Limerick | \\[cifs.adbvdesign.analog.com](http://cifs.adbvdesign.analog.com)\ |
| Munich | \\[cifs.mundesign.analog.com](http://cifs.mundesign.analog.com)\ |
| Milan | \\[cifs.engeu1.analog.com](http://mlnntap-cifs.engeu1.analog.com)\ |
| Santa Clara | \\[cifs.adsiv.analog.com](http://cifs.adsiv.analog.com)\ |
| Valencia | \\[cifs.valdesign.analog.com](http://cifs.valdesign.analog.com)\ |
| Wilmington | \\[cifs.adsdesign.analog.com](http://cifs.adsdesign.analog.com)\ |

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043901"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
