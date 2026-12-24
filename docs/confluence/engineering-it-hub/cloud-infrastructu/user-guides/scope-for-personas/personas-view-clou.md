# Personas View - Cloud Admin

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163151896/Personas+View+-+Cloud+Admin</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1551310540</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-10-08T02:40:40.421-04:00</td></tr><tr><th>Created by</th><td>Anju KV</td></tr><tr><th>Last updated</th><td>2025-11-21T00:46:03.505-05:00</td></tr><tr><th>Last updated by</th><td>Anju KV</td></tr><tr><th>Version</th><td>51</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

UI/UX View

- [1.Landing page view:](#1landing-page-view)
- [2. Cost Usage by Cloud provider](#2-cost-usage-by-cloud-provider)
- [3. Administration](#3-administration)
- [4.Report](#4report)

### 1.Landing page view:

- - The landing page includes the following sections:

    - **Spend for the Current Month (Approx)**
    - **Cloud Cost Distribution for last 6 Months** across all cloud providers
    - **Account Ownership validation Summary** across all cloud providers

![image-2025-11-19_14-50-43.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_14-50-43.png)

- - - Select the graphs to explore granular spend or validation summary by account/ cloud providers.

### 2. Cost Usage by Cloud provider

- - The below view displays **AWS Cost Spend.**

![image-2025-11-19_14-53-13.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_14-53-13.png)

- - The top section of the screen provides options to choose a **time period**— 7 days, 1 month (last month), 3 months, 6 months, or 1 year.
  - The **top section** of the screen shows the **total AWS cost** for the selected time period.
  - The page Includes a****Holistic View of Cost Spend**,**represented through an interactive graph that visualizes cost spend across the hierarchy:"Service Provider → Tenant → L1 → L2 → Project"
  - Holistic view-
    - Color code represents specific section of the hierarchy.
    - The hierarchy begins at the center of the graph, drill down to explore more.

![image-2025-11-19_14-56-53.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_14-56-53.png)

- - - Select any tenant, for ex:  "**ACT"**, Visualizes the next two levels — **L1 Organization** and **L2 Organization**.

![image-2025-11-19_14-57-48.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_14-57-48.png)

- - - Select any **L1 org**for ex. : "Software and Digital Platforms Group (Rob Oshana)(L1org)", Visualizes the next two levels —  **L2 Organization and Project**.
    - ![image-2025-11-19_14-58-46.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_14-58-46.png)
    - Select any **L2 org**for ex. : "Digital (Matt Watson)(L2org)", Visualizes the next one levels — **Project**.
    - ![image-2025-11-19_15-2-42.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-2-42.png)

- - Filter Tenant/ Org/ Project/ Account/ Region
    - Filter options to analyze spend distribution in detail.
      - At the top of the screen, the following filter options are available: "Tenant", "L1", "L2", "Project", and "Account."
      - ![image-2025-11-19_15-12-58.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-12-58.png)
    - For example, selecting 'ACT' from the Tenant drop-down list.
    - ![image-2025-11-21_11-5-35.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-21_11-5-35.png)
    - This displays the spend distribution at the L1 level.
    - Below view display L2-level spend distribution and trends.
    - ![image-2025-11-21_11-6-39.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-21_11-6-39.png)
    - Below view display project spend distribution and trends.
    - ![image-2025-11-21_11-7-26.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-21_11-7-26.png)
    - Below view display account spend distribution and trends.
    - ![image-2025-11-21_11-9-32.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-21_11-9-32.png)

- - Search for a project/account/org
    - "Search" is available to explore specific organization, account, or project
    - For example, if you want to view the cost distribution for the Mead project, search for the keyword 'Mead' and it will list the matching entities
    - ![image-2025-11-21_11-11-10.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-21_11-11-10.png)
    - ![image-2025-11-21_11-15-46.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-21_11-15-46.png)

- - Cost Usage - Azure Cost Spend View  
    - - Azure Cost Utilization also provides similar features as mentioned above for AWS.

![image-2025-11-19_15-6-38.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-6-38.png)

### 3. Administration

1. 1. **Account Management**
      - Account Validation

- - - - The Account validation Summary is available under Administration → Account Management → Account Validation, or it can be directly opened by selecting on 'Account Ownership Validation' on the landing page.

![image-2025-11-19_15-24-25.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-24-25.png)

- - - - Selecting a cloud service provider displays the Account Validation summary for accounts under that provider.
      - The account validation status is displayed as a percentage, with validated accounts shown in green and non-validated accounts in red. Additionally, the section shows the last five account validation activities.
      - Below, a table displays the list of non-validated accounts.

1. 1. - Account Addition

- - - - This feature provides account addition functionality. To add an account:

![image-2025-11-19_15-25-30.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-25-30.png)

1. 1. - 1. 1. Select the cloud provider (AWS, Azure, or GCP).
           2. Enter the account identifier:  
              - For AWS: Account number
              - For Azure: Resource group ID
              - For GCP: Project ID
           3. Enter the account name
              - For AWS: Account name
              - For Azure: Resource group name
              - For GCP: Project Name
           4. Select the tenant name from the drop-down.
           5. Select the L2 org from the drop-down.
           6. Enter the project name as free text. The system displays matching project names in the drop-down; an existing project can be selected or a new one can be created by typing a new name.
           7. Provide account owner details by resolving the name and selecting the corresponding email ID from the drop-down.
           8. Add project admin email IDs.
           9. Enter the cost center value and click Submit.
      - Account Modification
        - The Account Modification feature enables updating account information, including changing details or deactivating accounts.
        - The Edit icon allows modification of the account name, L2 org, tenant, project, account owner, project admins, and cost center, while keeping the account ID unchanged.

![image-2025-11-19_15-26-50.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-26-50.png)

### 4.Report

- Account Search/Report generation
  - The Search Account option enables retrieval of account information. Any account (AWS account, Azure resource group, or GCP project) can be searched by entering a keyword.
  - The search box displays a list of matching account names, allowing selection from the dropdown to view complete account details.

![image-2025-11-19_15-27-53.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-27-53.png)

![image-2025-11-19_15-28-43.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-28-43.png)

![image-2025-11-19_15-29-26.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-29-26.png)

![image-2025-11-19_15-29-57.png](https://analog.atlassian.net/wiki/download/attachments/163151896/image-2025-11-19_15-29-57.png)

- - The info (i) icon displays complete account information.
  - The report can be downloaded using the export option located at the top-right above the table.
