# How to setup automated quota management?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847933/How+to+setup+automated+quota+management](how-to-setup-autom.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847933 |
| Space | EEKMS |
| Created | 2024-08-01T09:30:40.015Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T08:46:58.339Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | how-to-article, user, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

*[attachment not copied: Flowchart\_of\_Quota\_Increase\_Automation.gif]* [open the file](../../../assets/109847933/Flowchart_of_Quota_Increase_Automation.gif)

## Increase quota request form

*[attachment not copied: increase\_quota\_request\_form.gif]* [open the file](../../../assets/109847933/increase_quota_request_form.gif)

## Example of chargeback email to finance person at quota\_email

`-----Original Message-----  
From: cicpi_no_reply@analog.com [mailto:cicpi_no_reply@analog.com]  
Sent: Wednesday, April 02, 2014 3:15 PM  
To: Michienzi, Karen  
Subject: Charge for NetApp disk space`

Pat.Sheppard authorizes the Wilmington CAD Group to charge cost center 4309 $ 112.5 for 50 GB of NetApp disk space for project cicpi\_devel at San Jose.

This is an automated email generated from CICPI.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216891"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
