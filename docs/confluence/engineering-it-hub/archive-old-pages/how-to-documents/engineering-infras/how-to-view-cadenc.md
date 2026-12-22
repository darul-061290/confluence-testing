# How to view Cadence Schematics/Layouts in a locked SOS project?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-to-view-cadenc.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849820/How+to+view+Cadence+Schematics+Layouts+in+a+locked+SOS+project</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109849820</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-08T10:38:31.791Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:14:04.839Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, informational-article, sos, engineering-infrastructure, sos-faq, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr></tbody></table>
