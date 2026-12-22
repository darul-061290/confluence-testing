# ENGIS Role and Scope in License Ticket Handling

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="engis-role-and-sco.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109856776/ENGIS+Role+and+Scope+in+License+Ticket+Handling</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109856776</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2025-06-25T07:03:33.919Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2025-11-10T10:03:55.968Z</td></tr><tr><th>Last updated by</th><td>Deeksha Durgad</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>system-administrator, license, none, informational-article, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

This article outlines the roles and responsibilities of the ENGIS team in managing license-related support tickets. It aims to set clear expectations regarding license tickets, particularly during the transition of licensing responsibilities to the EEHELP team.

# Actions

As ENG Infra, our scope is limited to installing, renewing, and deleting licenses, and rebooting the license server when it goes down. We perform only basic troubleshooting when a user reports they can’t obtain a license.

- If a license request is denied by policy (handled by the EEHELP team) or all licenses are in use (advise the user to wait until one becomes available, we can collect data with **lmstat** command), we need to gather the relevant logs and artifacts and log a Jira ticket for further investigation.

To check license usage with "**lmstat**" command:

```
1. Overall server health & usage: Shows whether the server is up/down and lists usage for every feature on that host.       # lmstat -c <port@license server>2. Feature-specific usage: Shows current usage for just that feature.       # lmstat -c <port@license server> -f <feature>3. License Expiry dates: Lists expiration dates for all licensed features on that server.       # lmstat -c <port@license server> -i
```

Tools to check License usage:

License Monitoring " [[License Monitor] Summary - Grafana](https://grafana.adbldesign.analog.com/d/jmLn9tKZx/license-monitor-summary?orgId=1) "

EDA License Dashboard "[eesw.web.analog.com/licdb/](https://eesw.web.analog.com/licdb/)"

Check license usage on "[License Master Deck](https://license-master-wilm.adsdesign.analog.com/masterdeck/bin/ml.master.cgi?license=VC-LINT-BASE&user=ANY&site=&project=&USER_NAME=gmallang&view=debug_license)"

!!! info
    All licensing activities will soon be handled by EEHELP. However, while we’re still in transition, please direct any install or update requests for the following servers to EE support.

- ashsvcrh7licsrv2.engsvc
- ashsvcrh7licsrv5.engsvc
- ashsvcrh7licsrv6.engsvc
- ashsvcrh7licsrv7.engsvc
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-system-administrator-1477689"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options. </ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><p></p></div></td></tr></tbody></table>
