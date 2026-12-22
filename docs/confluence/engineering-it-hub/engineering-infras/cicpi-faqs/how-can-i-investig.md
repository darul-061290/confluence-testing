# How can I investigate Member Management issues?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848821/How+can+I+investigate+Member+Management+issues](how-can-i-investig.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848821 |
| Space | EEKMS |
| Created | 2024-08-01T10:15:53.982Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-07T06:19:11.487Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

When an admin adds or removes members from a CICPI project's Member Management page, it updates a file (sosd.cfg) located in the Primary SOS server's repository. If you experience issues using the Member Management page to update user changes, follow these troubleshooting steps:

# Troubleshooting steps for member management issues

**Issue: No email notification for added members**

If a user has been added to the Member Management list by a Project Admin, but neither the Admin nor the user receives an email notification, perform the following checks:

1. Check for custom sosd.cfg file:
   1. Ensure the project is not using a custom sosd.cfg file. If it is, the Use a Custom SOS Configuration option will be selected.  

      *[attachment not copied: acl-sosd.cfg\_.png]* [open the file](../../../assets/109848821/acl-sosd.cfg_.png)

        
      This option is located at the bottom of the Member Management List page.
   2. If a custom configuration is in use, manually edit the sosd.cfg file as needed.
2. Verify cicpid daemon status:
   1. Ensure the cicpid daemon is running at the site hosting the primary server:
      1. Go to Admin -> Edit CICPID from the CICPI web page.
      2. Ping the cicpid daemon to check its status.
      3. If the cicpid daemon is down, restart it from the same page. Sometimes it needs to be restarted on the SOS or Admin server as root by typing: service cicpid restart.
3. Update member management list:  
   After restarting the cicpid daemon, select the Update button for the project's member management list.
4. Check sosd.cfg File:
   1. If the cicpid daemon was down when the user was added and then restarted, but the project member list was not re-submitted, perform the following checks:
   2. Log in as sosadmin:
      1. Log in as sosadmin at the site hosting the primary SOS server.
      2. Navigate to the setup directory of the primary repository directory (e.g., /sos\_db/ad12345.rep/setup).
      3. Check the sosd.cfg file to see if the user is listed.
      4. If the user is not listed but appears on the CICPI project page's Member Management list, try selecting the Submit button again to update the sosd.cfg file.
   3. Use sosadmin Commands:
      1. Use the sosadmin getcfg command to check out the sosd.cfg file.
      2. Verify if the user is listed in the file.
      3. If the user is not listed, check the file back in using the sosadmin putcfg command.
      4. If the user shows up on the project Member Management list but is not in the sosd.cfg file, the project admin or a user with Super User permissions should try submitting the changes again.

By following these steps, you can troubleshoot issues related to user updates on the CICPI project's Member Management page and ensure that changes are properly reflected in the sosd.cfg file.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216332"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
