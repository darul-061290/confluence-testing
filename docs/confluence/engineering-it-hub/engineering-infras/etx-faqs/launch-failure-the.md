# Launch Failure - The client launcher timed out or the server did not respond

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840463/Launch+Failure+-+The+client+launcher+timed+out+or+the+server+did+not+respond>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840463 |
| Space | EEKMS |
| Created | 2021-01-31T09:57:41.638Z |
| Created by | Pragul Rajendran |
| Last updated | 2025-02-27T07:16:20.501Z |
| Last updated by | Former user (Deleted) |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, engineering-infrastructure, troubleshooting-article, etx, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When a user attempts to launch an ETX session, the launcher doesn't gets triggered instead user encounters a pop-up message saying, "Launch Failure - The client launcher timed out or the server did not respond".

*[attachment not copied: image2021-1-31\_15-36-31.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_15-36-31.png)

# Cause

The possible causes for this issue are as follows:

**Cause 1**: User is launching the ETX for the first time and they are attempting to launch an ETX session without installing Launcher MSI.

**Cause 2**: Cache in the browser in some way interfering with the launcher from being triggered.

# Solution

To resolve this issue, see the following:

## Solution to Cause 1

To resolve the Cause 1, do the following: 

1. Login to ETX webpage (e.g  for Bangalore site) <https://etx.adbldesign.analog.com/>  
   Note: Ensure lowercase is being used for the username. For example, prajendr is the correct user not PRajendr
2. Click on **User setting** on top right corner of the page.  

   *[attachment not copied: image2021-1-31\_15-50-40.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_15-50-40.png)
3. Click on **Client settings** and download and install the MSI launcher after agreeing to EULA.  

   *[attachment not copied: image2021-1-31\_16-6-33.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_16-6-33.png)
4. Now, it all set to lunch the ETX profile now.

## Solution to Cause 2

1. Click on three dots on top right corner of the browser window and click on **Settings.**

   *[attachment not copied: image2021-1-31\_16-15-1.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_16-15-1.png)
2. On left panel, click on **"**Privacy and Security**".  

   *[attachment not copied: image2021-1-31\_16-19-8.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_16-19-8.png)**
3. **Click on "**Clear browsing data**".  

   *[attachment not copied: image2021-1-31\_16-21-53.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_16-21-53.png)**
4. **Click on "**Clear data", ensure** that "**All time**" is selected in the drop down.  

   *[attachment not copied: image2021-1-31\_16-24-1.png]* [open the file](https://confluence.analog.com/download/attachments/109840463/image2021-1-31_16-24-1.png)**
5. **We have cleared all browser cache now. Please try to launch the ETX profile now, it should be just fine.**

**Note**: Earlier mentioned steps are for chrome as a browser, it may vary for Firefox, Edge or IE browsers

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
