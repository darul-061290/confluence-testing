# How to view Cadence Schematics/Layouts in a locked SOS project?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849820/How+to+view+Cadence+Schematics+Layouts+in+a+locked+SOS+project](how-to-view-cadenc.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849820 |
| Space | EEKMS |
| Created | 2024-05-08T10:38:31.791Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-05-30T13:14:04.839Z |
| Last updated by | Nivaldo Junior |
| Version | 5 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, informational-article, sos, engineering-infrastructure, sos-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Introduction

# The following information describes the steps that users can take, if they need to view Cadence schematics/layouts in a SOS project that has been locked and shut down.

# Caveats

The following steps will not work if:

- The project does not exist at the particular site.
- If possible, the user could try logging in to a site that has the project.
- A "sosadmin" workarea does not exist.

# Viewing read-only data

If one doesn't already exist, create an directory called "view\_projects" in your home directory to start Cadence in:

- Type "  *mkdir ~/view\_projects*  "
- In that "view\_projects" directory, create a sub-directory with the project name

- Using "adum3223ic\_r3" as an example in the following steps:
- *mkdir ~/view\_projects/adum3223ic\_r3*

- If the project was marked "sensitive", make sure the user is in the correct Unix group, in order to access the project directory.
- Copy /proj/adum3223ic\_r3/sosadmin/cad.paths to it

- *cp /proj/adum3223ic\_r3/sosadmin/cad.paths .*

Edit that cad.paths file and after the first "CADPATH" line, add another CADPATH line, like so:

**CADPATH /proj/adum3223ic\_r3/sosadmin/cadenceLibs**

Save and close the cad.paths file. Now try starting cadence.

It will work on old RHEL5 or 6 boxes. If you are using older Cadence databases, you may need RHEL5.<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1351455"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
