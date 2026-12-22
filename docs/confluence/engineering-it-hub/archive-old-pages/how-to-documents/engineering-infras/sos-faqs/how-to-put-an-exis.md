# How to put an existing library under SOS control?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848078/How+to+put+an+existing+library+under+SOS+control](how-to-put-an-exis.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848078 |
| Space | EEKMS |
| Created | 2024-08-02T08:55:29.400Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-06T05:53:19.996Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | how-to-article, sos-faq, user, sos, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Summary

This article provides information on how to put an existing library under SOS control.

# Procedure

**Note**: It is recommended that this is done by the Project Admin.

There are two methods of doing this:

## Method 1

If the library was previously managed by VersionSync? or not under any Design Manager, you can put it under SOS Control.

**Note:** If you were using VersionSync? only the latest revision of your cellviews will be available when you move to SOS. It is recommended you keep a backup of the VersionSync? library if you anticipate needing to refer to previous versions of the cellviews.

- Copy the library to the *cadenceLibs* directory of your SOS workarea.
- If the library was previously under VersionSync? control you will need to remove the .VSVAULT directory  
  `cd <lib_dir>; /bin/rm -rf .VSVAULT`
- While you are in <lib\_dir> make the cdsinfo.tag file writable:  
  `chmod +w cdsinfo.tag`

Open the cdsinfo.tag file using a text editor and change the line starting with DMTYPE so that it reads DMTYPE sos

- To refresh the library manager, in the CIW type `ddUpdateLibList`

On the library RMB (right mouse button) click, the SOS command *Check In/Out Update* should now be active. If it is not, restart Cadence and repeat.

- To make an initial check in of all the cells in the library, right click and select *Check-In*. After a time the entire library contents should be presented in a list.
- Click on *OK* to begin checking in.
- Verify they have been checked into SOS by looking in the SOS GUI.
- Before using the newly checked in library, follow the instructions on Using the SOS library.

## Method 2

- Copy the library into your SOS Workarea.
- In the *Library Manager*, right click on the library name and select *ADI Put under SOS Design Management*.
- Click on *OK.*
- Verify they have been checked into SOS by looking in the SOS GUI.
- Before using the newly checked in library, follow the instructions on Using the SOS library.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216092"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
