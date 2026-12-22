# How to setup automated quota management?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-to-setup-autom.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847933/How+to+setup+automated+quota+management</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109847933</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-01T09:30:40.015Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-07T08:46:58.339Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>how-to-article, user, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

This article provides information on how to set up automated quota management.

# Prerequisite

The following are prerequisites to configure a site to completely automate disk increases:

- Quota to be updated is for a qtree project.
- Default quotas are set up for site's proj volumes.
- For data hosted on a filer with Clustered Data OnTap (CDOT), the volume name in which the project qtree is located is the same as the junction name.
- Permissions for a CDOT filer need to allow for the security login role cicpi to be allowed to run volume quota resize and volume quota policy. This can be checked by running the command security login role show -role cicpi and seeing if both volume quota resize and volume quota policy are listed, or volume quota itself is listed. To add the needed roles, you can run the command security login role create -role cicpi -cmddirname "volume quota policy" -access all and security login role create -role cicpi -cmddirname "volume quota resize" -access all, or just security login role create -role cicpi -cmddirname "volume quota" -access all.

Other notes:

- Prior to each automated quota increase, the quotas file is backed up in case it needs to be restored. This only applies to non-CDOT filers, as in CDOT quota information is stored in an RDB instead of a file.

# Procedure

Project managers can request more disk space from the Disk Space Usage or the Disk Quota Alerts page page. To enable this for a site, the domain configuration needs to be updated with the following site variables in CICPI under Admin->Edit Domain:

- quota\_auto\_increase
  - To enable complete automation of quota management, value can be set to 1.
- quota\_max\_increase
  - Maximum amount of disk space in GBs that a project admin can request without sysadmin intervention. If a number bigger than this is requested, it will default to the quota\_max\_increase amount.
- quota\_cost
  - Cost of each 100GB of additional disk space in dollar amount.
- quota\_email
  - Finance person's email address to which a charge back email will be sent when quota increase is implemented.

## Example of site variables set up for domain configuration

`quota_auto_increase = 1  
quota_max_increase = 250  
quota_cost = 225  
quota_email = Karen.Michienzi@analog.com`

Sites that have automatic quota management enabled (quota\_auto\_increase=1) but don't do charge back can exclude the quota\_cost and quota\_email variables.

## Flowchart of quota increase automation

![Flowchart_of_Quota_Increase_Automation.gif](../../../assets/109847933/Flowchart_of_Quota_Increase_Automation.gif)

## Increase quota request form

![increase_quota_request_form.gif](../../../assets/109847933/increase_quota_request_form.gif)

## Example of chargeback email to finance person at quota\_email

`-----Original Message-----  
From: cicpi_no_reply@analog.com [mailto:cicpi_no_reply@analog.com]  
Sent: Wednesday, April 02, 2014 3:15 PM  
To: Michienzi, Karen  
Subject: Charge for NetApp disk space`

Pat.Sheppard authorizes the Wilmington CAD Group to charge cost center 4309 $ 112.5 for 50 GB of NetApp disk space for project cicpi\_devel at San Jose.

This is an automated email generated from CICPI.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216891"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
