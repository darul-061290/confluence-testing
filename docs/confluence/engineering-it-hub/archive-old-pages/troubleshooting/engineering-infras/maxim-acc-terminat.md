# Maxim Acc Termination

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="maxim-acc-terminat.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109845981/Maxim+Acc+Termination</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109845981</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-10-14T05:42:46.991Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2025-08-18T04:36:28.670Z</td></tr><tr><th>Last updated by</th><td>Govardhan Mallangi</td></tr><tr><th>Version</th><td>4</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>cadence, user, troubleshooting-article, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

In recent Days we see multiple tickets logging in ENGIS Queue with short description as "Termination UNIX Acct Design Group Maxim". please follow below steps to work on it.

# Solution

To resolve this issue:

**Service Offering: Maxim Legacy Engineering Environment**

**Step-1:**

Login: <https://enigmapxy.maxim-ic.com:8123/cgi-bin/usercheck1.cgi>

Login with **Maxim credentials** on this page.

Below will be the interface

![image-2024-10-14_11-22-8.png](../../../../assets/109845981/image-2024-10-14_11-22-8.png)

**Step-2:**

Open the termination ticket and view the description for the issue. Example as below

![image-2024-10-14_11-24-18.png](../../../../assets/109845981/image-2024-10-14_11-24-18.png)

**Step-3:**

Use **Check Webpage** to Check Against Employee ID and Employee-Name **both**   
The reason is that some old employee does not match with their Unix account UID, we need also use **gecos** search. I see cases user show up on one of the searches only, either gecos or employee ID.

**Note:** **Don't add any extra spaces at the beginning or end of the Employee ID or Employee Username. To avoid misinformation.**e.g. search by employee ID (Employee ID in this case "136920")

![image-2024-10-14_11-28-50.png](../../../../assets/109845981/image-2024-10-14_11-28-50.png)

**Search by Results:**

![image-2024-10-14_11-29-52.png](../../../../assets/109845981/image-2024-10-14_11-29-52.png)

e.g. Search by Gecos: (Employee Name in this case "Ivy Joy Sinsin")

Note: Search under only 3rd field " ****Enter part of Gecos (or blank):"****

![image-2024-10-14_11-32-36.png](../../../../assets/109845981/image-2024-10-14_11-32-36.png)

**Search by Results:**

![image-2024-10-14_11-33-36.png](../../../../assets/109845981/image-2024-10-14_11-33-36.png)

In this case, as no user account information was found with both Employee ID and username, please add the **artifacts (screenshots)** to the ticket. Kindly close the termination ticket by adding the resolution note: " **Employee Unix account information is not available with both Employee ID and Employe Username, closing the request as completed.**'"

**Step-4:** If you find the user search results using Employee ID or Employee Name (as shown below), please re-assign the ticket to “**Engineering Design Infrastructure & HPC Support**” by adding the artifacts (screenshots) to the ticket.

e.g.: With Employee ID and Employee Username

![image-2024-10-14_11-47-34.png](../../../../assets/109845981/image-2024-10-14_11-47-34.png)

![image-2024-10-14_11-48-13.png](../../../../assets/109845981/image-2024-10-14_11-48-13.png)

This completes the Maxim Linux account termination process.

**FYI, Additional steps**

We must include two more steps related to the searching of the UNIX account for the employee against any Maxim UNIX termination task:

1. When you notice six-digit employee ID starting with digit 1, then please also perform additional search using last five digits by getting rid of first digit number 1 under **Enter UID (or blank) search box**. For example, if employee ID is 113295 then (get rid of first 1) and perform additional search with remaining five digits 13295 to see if we find any UNIX account related to the employee.
2. If employee has long name (more than three entries) then please try to perform additional search using employee first name entry (first name) and last name entry (last name) under **Enter part of Gecos (or blank): search box** to see if we find any UNIX account details for the employee.

The other steps of Maxim UNIX account termination process remain the same and the above two steps are additional search to see if we can get any UNIX account details for the employee to take the next course of action.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1356682"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
