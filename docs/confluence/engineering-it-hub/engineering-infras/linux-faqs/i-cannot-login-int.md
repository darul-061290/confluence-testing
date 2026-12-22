# I cannot login into my Linux VDI.

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840444/I+cannot+login+into+my+Linux+VDI.](i-cannot-login-int.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840444 |
| Space | EEKMS |
| Created | 2019-05-01T12:35:44.972Z |
| Created by | Anonymous |
| Last updated | 2026-05-30T13:00:14.249Z |
| Last updated by | Nivaldo Junior |
| Version | 14 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, linux, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

I cannot login to my Linux VDI via VNC or ETX.

# Solution

To resolve this issue, do the following:

First try logging into [AutoVM](https://getcad.eng.analog.com/index) with you Linux credentials.

1. If you can't log into AutoVM your account may be locked or you may have the wrong password.
   1. Be sure you are using your *Linux*password.
   2. Reset your password via the [Self Service](https://getcad.eng.analog.com/index) page.
2. If you can log into AutoVM, go to the Health Check Tab and run a health check on your system.
   1. If this comes back with good results, you may be connecting to an incorrect port.
      1. You can use PuTTY to log into your system without a desktop emulator like VNC or ETX and look for the process associated with your session. for example, do a *ps -ef | grep VNC.*
      2. You can always reboot your system.
   2. If it does not come back clean, you can reboot your VDI.
      1. If the reboot fails open a ticket with ENG IS/Linux Support from [GET-IT portal](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=IT_Support_Ticket).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216744"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
