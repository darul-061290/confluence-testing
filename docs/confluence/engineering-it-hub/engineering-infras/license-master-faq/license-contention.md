# License Contention

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="license-contention.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842721/License+Contention</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109842721</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-08-15T16:05:55.136Z</td></tr><tr><th>Created by</th><td>Colm Odoherty</td></tr><tr><th>Last updated</th><td>2025-11-19T06:22:52.804Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>13</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>informational-article, engineering-infrastructure, license, user, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

This article provides information on using licenses efficiently.

# EDA Licenses Usage

EDA licenses are limited. During times of heavy demand, we see congestion, so we should make the best use of them.

- Make sure you are running on suitable hardware:
  - Be aware of how many cores are available on your machine, each thread consumes a core.
  - When you SSH onto a machine, you see a message, for example, 2 (64 bit) cpus (6 core 12 ht) using **Intel Xeon E5-2643 v4 @ 3.40GHz** 3.39 GHz.
  - Aim for a faster CPU frequency, for example, **>3.3GHz**.
  - Monitor CPU and memory utilization using htop.
    - If memory is used up, swap space will be used. This significantly increases your runtime. Avoid this at all costs.
    - If all cores are in use, your machine may be overutilized. Concurrent jobs on the same machine may impact each other.
  - If you need a higher spec machine than your dedicated machine, use [RS](https://cad.analog.com/tools/rs) or [RAB](https://rab.eng.analog.com/login?referrer=https://rab.eng.analog.com/).
- Be aware of your license usage (for example, check for orphaned jobs).
  - Use adiLicense on Linux or <https://eesw.web.analog.com/licdb/>.

# Tool Specifics

## Innovus

- Threads
  - A base license (license feature Innovus\_Impl\_System\_Basic) provides 4 threads (set ADI\_NUM\_CPUS = auto, this is default operation).
  - A CPU accelerator (license feature Innovus\_CPU\_Opt) provides an additional 8 threads (set ADI\_NUM\_CPUS = 12).
    - We have fewer CPU accelerator licenses than base licenses because most jobs not to need one.
    - If you request 12 CPUs and no accelerator licenses are available, you can pull 3 base licenses to get to 12 CPUs.
    - This can cause license contention and delays in starting the job. Monitor your license usage.
  - Only use additional threads if you get a significant runtime improvement and this improvement is valuable. For example, reducing an overnight run from 10 hours to 6 hours is not valuable.
  - We have seen poor runtime scaling above 12 CPUs and do not advise it.
  - We have implemented a rule to limit users to a single Innovus\_CPU\_Opt per PID (process).
- Views
  - Adding additional views to PnR increases runtime significantly.
  - Use a very limited set of dominant views for PnR and then use the timing ECO flow to fix any remaining violations.
- Timing constraints
  - Over-constrained timing increases runtime significantly.
  - Review timing violations at synthesis stage and clean them up as early as possible.
- Rule of thumb
  - FRS on 28nm (X instances) takes Y hours for PnR.
  - Cadence expects Innovus to handle X instances in 24 hours.

For more information, see <https://support.cadence.com/apex/ArticleAttachmentPortal?id=a1Od0000000nWFhEAM&pageName=ArticleContent>.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1575672"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><br/><h3>On this page</h3><h3></h3><br/><h3>Related articles</h3><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
