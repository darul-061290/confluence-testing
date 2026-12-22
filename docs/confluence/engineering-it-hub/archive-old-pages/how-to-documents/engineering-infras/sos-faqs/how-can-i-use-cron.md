# How can I use cron to auto-update my work area?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848092/How+can+I+use+cron+to+auto-update+my+work+area](how-can-i-use-cron.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848092 |
| Space | EEKMS |
| Created | 2024-08-02T09:11:42.369Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-12-11T10:32:31.662Z |
| Last updated by | Prarthana Ajith |
| Version | 4 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | sos-faq, user, faq-article, sos, design-data-management, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Workarea updates take a long time. So, many SOS users find it convenient to have their workarea automatically updated once a day.

For example, you could have your workarea updated during the night so that it is up-to-date when you arrive at work.

You will need to pick an update time that suits the remote site(s) you are working with, as you will want to capture their latest check-ins before you update.

To use cron to perform the update:

1. In a unix terminal, type `crontab -e`
2. This takes you into an editor. The editor is vi by default - to change this  
   `setenv EDITOR <your favourite text editor>`For example, `setenv EDITOR emacs`
3. Add the line, see the example below:  
   `00 7 * * * cd <path to your sos workarea>;/cad/adi/bin/xsoscmd update`
4. Quit the editor and you are done. Verify by typing `crontab -l`

The above example will cause the sos workarea given by path <path to my workarea> to update at 7am each morning. You will need to change to suit your time and your workarea path. Make sure you put in the root workarea path i.e. the directory containing the folder .SOS.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1215938"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
