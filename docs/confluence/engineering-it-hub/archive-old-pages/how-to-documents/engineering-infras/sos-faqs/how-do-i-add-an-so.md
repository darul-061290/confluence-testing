# How do I add an SOS library to my Cadence project?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848096/How+do+I+add+an+SOS+library+to+my+Cadence+project](how-do-i-add-an-so.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848096 |
| Space | EEKMS |
| Created | 2024-08-02T09:20:28.817Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-06T05:09:12.764Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | sos-faq, user, faq-article, sos, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

**Note**: An SOS library cannot be added to the library list using the Library Manager path editor. You must use pman.

To add a library to an already-existing Cadence project, use the SOS GUI to view the cad.paths file and use pman to make changes to it.

Once you have made your changes, remember to check your cad.paths file.

To do the changes:

1. Open the SOS GUI from the Library Manager->Design -> Open SOS
2. The SOS GUI will appear. In SOS GUI:
   1. Select the cad.paths file in the tree, and click the button on the right: Check Out
3. Back within Cadence:
   1. Open cad.paths file, using the Library Manager->Edit -> Library Path (PMAN...)
4. The pman GUI will now appear. In the pman GUI:
   1. Add a line similar to: `/proj/xl345/sos_wrk/cadenceLibs`
   2. Save the cad.paths file

Your library manager should now reflect the changes you've made.

In the SOS GUI, Click the Check In button on the right of the SOS GUI window to check in the cad.paths file.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1215986"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
