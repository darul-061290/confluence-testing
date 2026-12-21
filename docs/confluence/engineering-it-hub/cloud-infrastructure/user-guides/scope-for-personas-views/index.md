# Scope For Personas Views

**Original:** <https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152008/Scope+For+Personas+Views>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1586089182 |
| Space | CLOUDINFRA |
| Created | 2025-11-10T01:28:21.644-05:00 |
| Created by | Anju KV |
| Last updated | 2025-11-21T07:23:49.868-05:00 |
| Last updated by | Anju KV |
| Version | 24 |
| Placed under | Cloud |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

## 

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
- [Personas View - Cloud Admin](https://analog.atlassian.net/wiki/display/CLOUDINFRA/Personas+View+-+Cloud+Admin)

## 2. Account Owner

- Target group : The designated individuals owning and managing the cloud accounts.
- AD group name : plutus\_owner
- Scope :
  - High-level cloud cost spend overview limited to the accounts owned by the respective owner.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account and  Project
  - Actual v/s budget - Planned
- [Personas view - Account Owner](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281282)

## 3. Project Admin ( Technical Owner)

- Target group : The designated individuals responsible for the infrastructure of the cloud accounts.
- AD group name : plutus\_project\_admin
- Scope :  
  - High-level cloud cost spend overview limited to the accounts managed by the respective Project admin.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account and  Project
- [Personas view - Project Admin](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281726)

## 4. Executive Leader

- Target group : Executive leadership team, provides strategic oversight on the cloud spend and trends.
- AD group name : plutus\_executive\_leaders
- Scope :
  - High-level total cost spending by platform.
  - Cost Trends by week, month, quarter, and year.
  - Top 5 accounts, project consuming the highest cost.
  - Spend across Account, Project, BU and Tenant
  - Actual v/s budget - Planned
- [Personas View - Executive Leader](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281061)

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
- [Personas view - Finance Team](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281583)

## 6. Account Reader

- Target group : The designated individual or group with read-only access to account details across cloud platform. Example: Cyber Security Team.
- AD group name : plutus-account-reader
- Scope :
  - Search functionality to retrieve detailed account information such as account ownership, project associations, and project administrators.
- [Personas view - Account Reader](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281434)

**Comparison**

| Cloud Admin | Executive leader | Finance Team | Account Owner | Project Admin | Account Reader |
| --- | --- | --- | --- | --- | --- |
| Full access to the tool | Full access to Cost and Account data, except for administrative operation (Org/Tenant/Account management- Add, Update.) | Full access to Cost and Account data, except for administrative operation (Org/Tenant/Account management- Add, Update.) | Restricted access to Cost and Account data, limited to the accounts where the user serves as the account owner.  This includes account management for those accounts, but excludes administrative operations such as organization/tenant management (Add, Update) | Restricted access to Cost and Account data, limited to the accounts where the user serves as the project Admin.  This includes account management for those accounts, but excludes administrative operations such as organization/tenant management (Add, Update) | Read-Only access to the account details. |
| Target group : CCOE-Admin | Target group : Executive leadership team, provides strategic oversight on the cloud spend and trends. | Target group : The designated individual or group that requires insight in to cloud cost spend, trends and actual v/s budget. | Target group : The designated individuals owning and managing the cloud accounts. | Target group : The designated individuals responsible for the infrastructure of the cloud accounts. | Target group : The designated individual or group with read-only access to account details across cloud platform. Example: Cyber Security Team. |
| AD group name : plutus\_admin | AD group name : plutus\_executive\_leaders | AD group name : plutus\_finance | AD group name : plutus\_owner | AD group name : plutus\_project\_admin | AD group name : plutus-account-reader |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
