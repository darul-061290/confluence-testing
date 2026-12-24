# Personas view - Project Admin

<span id="landing-page-view"></span>
<span id="cost-usage-by-cloud-provider"></span>
<span id="administration"></span>
<span id="report"></span>

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163151982/Personas+view+-+Project+Admin%C2%A0</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1586089289</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-11-10T01:40:51.162-05:00</td></tr><tr><th>Created by</th><td>Anju KV</td></tr><tr><th>Last updated</th><td>2025-11-14T05:25:41.601-05:00</td></tr><tr><th>Last updated by</th><td>Anju KV</td></tr><tr><th>Version</th><td>6</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**UI/UX View**

**- [Landing page view:](#landing-page-view)
- [Cost Usage by Cloud provider](#cost-usage-by-cloud-provider)
- [Administration](#administration)
- [Report](#report)**

1. ### Landing page view:

   1. Note - The person serve as the Project Admin for multiple Azure resource groups and AWS accounts.
   2. Landing page view:
      - **Cost Spend (Current Month Approx.)**: For accounts where the user is a Project Admin
      - **Cloud Cost Distribution (6 Months):** Across all cloud providers for accounts where the user is a Project Admin.
      - **Account Ownership validation Summary**: Provides account ownership validation overview for all cloud providers where the user is a Project Admin.
      - ![image-2025-11-14_15-36-0.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-36-0.png)
2. ### Cost Usage by Cloud provider

   1. Cost Usage - AWS Cost Utilization view  
      - The **top section** of the screen provides options to choose a **time period**— **7 days, 1 month (last month), 3 months, 6 months, or 1 year.**
      - ![image-2025-11-14_15-37-2.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-37-2.png)
      - The top section of the screen highlights the project and account that incurred the highest cost during the selected time period
      - The page displays the top 5 projects and accounts with the highest cost utilization.
      - **Filters and Analysis:** Based on the selected time frame, the page provides filter options to analyze cost distribution in detail.
      - The available filters at the top of the screen include: **Project**, **Account**, and **Region**.
      - ![image-2025-11-14_15-37-52.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-37-52.png)
      - ![image-2025-11-14_15-38-58.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-38-58.png)
      - Search for a project/account
        - A "Search" is available to explore specific account, or project
        - For example, if you want to view the cost distribution for the basil project, search for the keyword 'basil' and it will list the matching entities
        - ![image-2025-11-14_15-47-27.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-47-27.png)
        - After selecting a project (for example, Basil), the page displays the cost distribution across its associated accounts.
        - ![image-2025-11-14_15-47-53.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-47-53.png)
   2. Cost Usage - Azure Cost Utilization View
      - Azure Cost Utilization also provides similar features as mentioned above for AWS.
      - Note: Users can access the Azure Cost Utilization graph only if they are Project Admins for at least one Azure resource group.
3. ### Administration

   1. Account Management
      1. Account Validation
         - The Account validation Summary is available under Administration → Account Management → Account Validation, or it can be directly opened by selecting on 'Account Ownership Validation' on the landing page.
         - ![image-2025-11-14_15-48-42.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-48-42.png)
         - Selecting a cloud service provider displays the account validation summary for accounts under that provider where the user is a Project Admin.
         - The account validation status is displayed as a percentage, with validated accounts shown in green and non-validated accounts in red. Additionally, the section shows the last five account validation activities.
         - Below, a table lists the accounts that are not validated and where the user is a Project Admin.
         - Account Validation Submission
           - Steps for Submitting Account Validation:
             1. Validate the account details designated for the user.
             2. Select the account from the Non-Validated Accounts list that has been validated.
             3. Read the ADI-shared cloud responsibility document and acknowledge the policy and statement.
             4. Optionally, add a comment and submit.
             5. After submission, the **Account Validation Summary** is automatically updated with the latest data.
      2. Account Modification
         - This feature allows updating account information. Fields such as project name, project admins, and cost center can be modified.
         - Note: Project admins do not have access to change the account owner.
         - ![image-2025-10-24_15-40-14.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-10-24_15-40-14.png)
         - ![image-2025-11-14_15-50-43.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-50-43.png)
         - ![image-2025-10-24_15-48-52.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-10-24_15-48-52.png)
         - To deactivate an account, use the highlighted icon below
         - ![image-2025-10-24_15-50-23.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-10-24_15-50-23.png)
         - ![image-2025-10-24_15-50-56.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-10-24_15-50-56.png)
         - ![image-2025-10-24_15-51-42.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-10-24_15-51-42.png)
4. ### Report

   1. Account Search/Report generation
      - **Purpose:** Allows users to retrieve information for accounts where they are designated as Project Admins.
      - **Functionality:** Users can search for any account (AWS account, Azure resource group, or GCP project) by entering a keyword.

![image-2025-11-14_15-53-52.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-53-52.png)

![image-2025-11-14_15-55-26.png](https://analog.atlassian.net/wiki/download/attachments/163151982/image-2025-11-14_15-55-26.png)

- - - - The info (i) icon displays complete account information.
      - The report can be downloaded using the export option located at the top-right above the table.
