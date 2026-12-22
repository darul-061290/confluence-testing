# How does RS know about IES and MMSIM, code words?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843946/How+does+RS+know+about+IES+and+MMSIM+code+words](how-does-rs-know-a.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843946 |
| Space | EEKMS |
| Created | 2024-10-03T12:19:38.566Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:53:22.046Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engineering-infrastructure, lm-faq, support-agent, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

IES is just a short name used within the system and can be configured as below.

See: rs\_admin(1) for more details.

//Declare a license (keep the name short).  
LICENSE IES {  
// Provide the name of the license by which it is known  
// to the global ADI license manager.  
FEATURE = "Incisive\_Enterprise\_Simulator";  
}

All licenses which are supported part of RS-LM has to be defined in RS configuration file with LICENSE statement.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1108695"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
