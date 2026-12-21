# iDrac issue ERR_SSL_PROTOCOL_ERROR

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839882/iDrac+issue+ERR_SSL_PROTOCOL_ERROR>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109839882 |
| Space | EEKMS |
| Created | 2023-12-26T03:24:54.022Z |
| Created by | Govardhan Mallangi |
| Last updated | 2025-02-27T07:13:42.842Z |
| Last updated by | Former user (Deleted) |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | infrastructure, user, troubleshooting-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

In recent days we are seeing an error message " **ERR\_SSL\_PROTOCOL\_ERROR** " while login to the iDrac page.

![](https://analog-ee.atlassian.net/wiki/download/attachments/109839882/image-2023-12-26_8-59-57-1.png?version=1&modificationDate=1703561397682&api=v2&effects=border-simple,shadow-kn)

# Cause

The possible cause of this issue is that Chrome and Edge do not support older idrac versions; only IE supports them, and we also need to use older Java in some cases in IE, so we see this error message on the browsers.

# Solution

To resolve this issue, do the following:

1. Create a ETX session or ssh to the below machine.  
   **ssh [despaill6-lx01.engus1.analog.com](http://despaill6-lx01.engus1.analog.com)**
2. Load the default the Firefox module and launch the Firefox.  
   **# module avail firefox  ( To check Firefox available****versions)****# module load firefox/adi/45.0****# firefox &**
3. We may see messages on the browser, please follow below setup.
   1. Click on **Advanced** Option **![](https://analog-ee.atlassian.net/wiki/download/attachments/109839882/image-2023-12-26_9-10-1-1.png?version=1&modificationDate=1703562001928&api=v2&effects=border-simple,shadow-kn)**
   2. Select ****Add Exception****![](https://analog-ee.atlassian.net/wiki/download/attachments/109839882/image-2023-12-26_9-11-46-1.png?version=1&modificationDate=1703562107251&api=v2&effects=border-simple,shadow-kn)
   3. Select **"Confirm Security Exception",** now the Firefox will be opened**.**![](https://analog-ee.atlassian.net/wiki/download/attachments/109839882/image-2023-12-26_9-12-7-1.png?version=1&modificationDate=1703562128282&api=v2&effects=border-simple,shadow-kn)
4. Enter the Drac username and password manually on the page.

**Note**: Sometimes launching Firefox is slow on the VDI. Please wait until it opens.

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
