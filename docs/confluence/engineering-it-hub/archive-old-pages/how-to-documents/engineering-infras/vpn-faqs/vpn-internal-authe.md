# VPN Internal authentication error and DUO setup

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109838997/VPN+Internal+authentication+error+and+DUO+setup](vpn-internal-authe.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109838997 |
| Space | EEKMS |
| Created | 2021-01-07T11:03:02.762Z |
| Created by | Ali Mansoor |
| Last updated | 2025-02-27T07:23:34.770Z |
| Last updated by | Former user (Deleted) |
| Version | 8 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, duo, vpn, cadence, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

Getting  internal authentication error While connecting SDC VPN.

*[attachment not copied: internal authentication2 .png]* [open the file](../../../../../assets/109838997/internal%20authentication2%20.png)

# Solution

To resolve this issue, setup automatic DUO push.

To setup automatic DUO push, do the following:

1. Login to <https://duo2fa.eng.analog.com/>  

   *[attachment not copied: DUO login.png]* [open the file](../../../../../assets/109838997/DUO%20login.png)
2. Choose [2FA Device Management](https://duo2fa.eng.analog.com/duo_private).  

   *[attachment not copied: Choose 2fa device management.png]* [open the file](../../../../../assets/109838997/Choose%202fa%20device%20management.png)
3. Try one of the following options and authenticate.
   - Send me a push
   - Call me
4. You will get the My settings and devices.  

   *[attachment not copied: image2021-1-7\_17-2-59.png]* [open the file](../../../../../assets/109838997/image2021-1-7_17-2-59.png)
5. Change the option **When I log in:** **Automatically send this device a Duo Push**And save it.

This resolves the internal authentication error.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408165"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
