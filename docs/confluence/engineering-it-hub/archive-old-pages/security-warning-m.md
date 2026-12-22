# Security Warning - Milan VDI

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840431/Security+Warning+-+Milan+VDI](security-warning-m.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840431 |
| Space | EEKMS |
| Created | 2023-09-26T09:37:55.640Z |
| Created by | Govardhan Mallangi |
| Last updated | 2024-11-21T06:06:43.978Z |
| Last updated by | Former user (Deleted) |
| Version | 14 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, etx, adflow, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

In a recent VDI migration from Valencia to Milan, users encountered a security warning when launching the Milan VDI, as follows:

*[attachment not copied: image-2023-9-26\_15-14-2.png]* [open the file](../../assets/109840431/image-2023-9-26_15-14-2.png)

# Solution

To resolve this issue, do the following:

**Note**: This resolution is from support team.

1. Kill the "otetxcn" process running on the VDI as shown below  
   # ps -ef | grep -i etx  
   # sudo kill -9 <pid>
2. Reinstall the "otetxcn" service on the machine using below commands  
   # sudo /cad/adi/admin/ETX/install\_etxcn.sh -u (to uninstall package)  
   # sudo /cad/adi/admin/ETX/install\_etxcn.sh -i (to install package)
3. Now ask user to give a try to launch the VDI.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1355440"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
