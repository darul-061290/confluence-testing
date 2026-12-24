# Scope For Personas Views

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152008/Scope+For+Personas+Views</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1586089182</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-11-10T01:28:21.644-05:00</td></tr><tr><th>Created by</th><td>Anju KV</td></tr><tr><th>Last updated</th><td>2025-11-21T07:23:49.868-05:00</td></tr><tr><th>Last updated by</th><td>Anju KV</td></tr><tr><th>Version</th><td>24</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## - [1.Cloud Admin:](#1cloud-admin) - [2. Account Owner](#2-account-owner) - [3. Project Admin ( Technical Owner)](#3-project-admin-technical-owner) - [4. Executive Leader](#4-executive-leader) - [5. Finance Team](#5-finance-team) - [6. Account Reader](#6-account-reader)

## 1.Cloud Admin:

- Target group :CCOE-Admin (Full access to the tool)
- AD group name : plutus\_admin
- Scope :
  - High-level total cost spending by platform.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account, Project, BU and Tenant
  - Actual v/s budget - Planned
  - Spend v/s commitment - Planned
  - Last 3 months invoice v/s payment - Planned
  - Daily cost trend across cloud provider - Planned
  - Accruals for the current month - Planned
- [Personas View - Cloud Admin](personas-view-clou.md)

## 2. Account Owner

- Target group : The designated individuals owning and managing the cloud accounts.
- AD group name : plutus\_owner
- Scope :
  - High-level cloud cost spend overview limited to the accounts owned by the respective owner.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account and  Project
  - Actual v/s budget - Planned
- [Personas view - Account Owner](personas-view-acco.md)

## 3. Project Admin ( Technical Owner)

- Target group : The designated individuals responsible for the infrastructure of the cloud accounts.
- AD group name : plutus\_project\_admin
- Scope :  
  - High-level cloud cost spend overview limited to the accounts managed by the respective Project admin.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account and  Project
- [Personas view - Project Admin](personas-view-proj.md)

## 4. Executive Leader

- Target group : Executive leadership team, provides strategic oversight on the cloud spend and trends.
- AD group name : plutus\_executive\_leaders
- Scope :
  - High-level total cost spending by platform.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account, Project, BU and Tenant
  - Actual v/s budget - Planned
- [Personas View - Executive Leader](personas-view-exec.md)

## 5. Finance Team

- Target group : The designated individual or group that requires insight in to cloud cost spend, trends and actual v/s budget.
- AD group name : plutus\_finance
- Scope :
  - High-level total cost spending by platform.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account, Project, BU and Tenant
  - Actual v/s budget - Planned
  - Last 3 months invoice v/s payment - Planned
  - Accruals for the current month - Planned
- [Personas view - Finance Team](personas-view-fina.md)

## 6. Account Reader

- Target group : The designated individual or group with read-only access to account details across cloud platform. Example: Cyber Security Team.
- AD group name : plutus-account-reader
- Scope :
  - Search functionality to retrieve detailed account information such as account ownership, project associations, and project administrators.
- [Personas view - Account Reader](personas-337281434.md)

**Comparison**

<span id="cloud-admin"></span><span id="executive-leader"></span><span id="finance-team"></span><span id="account-owner"></span><span id="project-admin"></span><span id="account-reader"></span>

<table class="relative-table wrapped" style="width: 104.409%;"><colgroup><col style="width: 6.8321%;"/><col style="width: 13.1534%;"/><col style="width: 14.7481%;"/><col style="width: 20.8794%;"/><col style="width: 22.9226%;"/><col style="width: 21.3902%;"/></colgroup><tbody><tr><th>Cloud Admin</th><th>Executive leader</th><th>Finance Team</th><th>Account Owner</th><th>Project Admin</th><th>Account Reader</th></tr><tr><td>Full access to the tool</td><td><p>Full access to Cost and Account data, except for administrative operation (Org/Tenant/Account management- Add, Update.)</p> </td><td><p>Full access to Cost and Account data, except for administrative operation (Org/Tenant/Account management- Add, Update.)</p></td><td><p>Restricted access to Cost and Account data, limited to the accounts where the user serves as the account owner.</p><p>This includes account management for those accounts, but excludes administrative operations such as organization/tenant management (Add, Update)</p></td><td><p>Restricted access to Cost and Account data, limited to the accounts where the user serves as the project Admin.</p><p>This includes account management for those accounts, but excludes administrative operations such as organization/tenant management (Add, Update)</p></td><td>Read-Only access to the account details.</td></tr><tr><td>Target group : CCOE-Admin </td><td>Target group : Executive leadership team, provides strategic oversight on the cloud spend and trends.</td><td><p>Target group : The designated individual or group that requires insight in to cloud cost spend, trends and actual v/s budget.</p></td><td><p>Target group : The designated individuals owning and managing the cloud accounts.</p></td><td><p>Target group : The designated individuals responsible for the infrastructure of the cloud accounts.</p></td><td>Target group : The designated individual or group with read-only access to account details across cloud platform. Example: Cyber Security Team.</td></tr><tr><td><p>AD group name : plutus_admin </p></td><td><p>AD group name : <span>plutus_executive_leaders</span></p></td><td><p>AD group name : <span>plutus_finance </span></p></td><td><p>AD group name : plutus_owner</p></td><td><p>AD group name : plutus_project_admin</p></td><td><p>AD group name : <span>plutus-account-reader</span></p></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr><tr><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td><td><br/></td></tr></tbody></table>
