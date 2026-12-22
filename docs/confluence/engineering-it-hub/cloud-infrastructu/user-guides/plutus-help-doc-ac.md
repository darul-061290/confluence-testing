# Plutus Help Doc ( Account Owner & Project Admins)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="plutus-help-doc-ac.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152177/Plutus+Help+Doc+Account+Owner+Project+Admins</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1804623424</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2026-05-13T09:59:02.700-04:00</td></tr><tr><th>Created by</th><td>Anju KV</td></tr><tr><th>Last updated</th><td>2026-07-29T06:06:52.280-04:00</td></tr><tr><th>Last updated by</th><td>Anju KV</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## 1. Landing Page – Account Ownership Overview

### Overview

The Landing Page provides a consolidated dashboard view of account ownership validation across all Cloud Service Providers (CSPs). It gives a quick overview of overall validation health across the cloud server providers.

### Key Features

- Aggregated view of account validation across all CSPs.
- Percentage-based bar visualization for each validation state.
- Quick overview of validated vs non-validated accounts.

### Status Indicators

- 🟢 Green → Validated accounts
- 🔴 Red → Non-validated / pending validation accounts

### Functionality

- Each bar represents percentage distribution of account validation status.
- Helps identify validation gaps across CSPs instantly.
- Provides visibility into account health across the cloud service provider.

### ![image-2026-5-13_19-31-8.png](https://analog.atlassian.net/wiki/download/attachments/163152177/image-2026-5-13_19-31-8.png)

> **Figure 1: Landing Page – Account Ownership Overview**

---

## 2. Account Management → Account Validation

### Overview

This page provides detailed account validation status across all CSPs, including validation progress and Account validation pending accounts.

---

### Key Features

- CSP-wise account validation summary.
- Displays validated and pending validation accounts.
- Provides an action to submit the account for validation.

### ![image-2026-7-29_13-11-49.png](https://analog.atlassian.net/wiki/download/attachments/163152177/image-2026-7-29_13-11-49.png)

> **Figure 2: Account Management – Account Validation Page**

### Functionality

- Displays the account validation status for accounts across Cloud Service Providers (CSPs).
- Identifies accounts requiring validation.
- Enables users to initiate and perform account validation

  ### How to Perform Account Validation:

  1. Navigate to Account Management → Account Validation and goes to the Accounts Pending Validation section.
  2. Click Validate Account to open the validation request form
  3. Select the required Cloud Service Provider (CSP) and Tenant
  4. Review the account details displayed in the account listing table. If any information requires correction, update it using the Bulk Account Edit option before proceeding.
  5. Select one or more accounts that you want to validate and click Validate Account.
  6. Review the account validation policy, accept the terms and conditions, and submit.

**Figure 3: Account Management – Account Validation**

![image-2026-7-29_13-23-22.png](https://analog.atlassian.net/wiki/download/attachments/163152177/image-2026-7-29_13-23-22.png)

---

## 3. Account Modification

### Overview

This page allows users to search, filter, and modify account details using advanced filtering capabilities.

### Key Features

- Advanced **Filter Builder** for account search.
- Ability to filter accounts using multiple conditions.
- Edit functionality for updating account details.

### Functionality

- Users can apply filters to refine account search results.
- Supports complex filtering criteria via filter builder.
- **Edit Button**:

  - Allows modification of selected account details
  - Updates are saved based on validation rules and permissions

![image-2026-5-13_19-32-41.png](https://analog.atlassian.net/wiki/download/attachments/163152177/image-2026-5-13_19-32-41.png)

> **Figure 3: Account Modification Page – Filter & Edit View**

---

## 4. Account Anomalies

### Overview

This page provides a consolidated view of accounts that have data issues or inconsistencies requiring correction.

---

### Key Features

- Displays accounts with incomplete or invalid data.
- Highlights formatting issues and missing fields.
- Helps improve data quality across the system.

---

### Functionality

- Identifies and lists all accounts with anomalies.
- Categorizes issues such as:

  - Missing data
  - Invalid format
  - Incomplete records
- Supports prioritization for data correction activities.

---

### ![image-2026-5-13_19-35-5.png](https://analog.atlassian.net/wiki/download/attachments/163152177/image-2026-5-13_19-35-5.png)

> **Figure 4: Account Anomalies Overview Page**

## 5.Account Management → Account Status

### Overview

The **Account Status** page provides a consolidated view of all onboarded cloud accounts along with their ownership, project, and configuration details. It allows users to search, review, export, and view detailed account information.

---

### Key Features

- Search and filter accounts by keyword.
- Tabular view of account details across multiple fields.
- Export option to download account data.
- “More Details” view for complete account information.
- Displays ownership, project, and admin mapping.

---

### Functionality

- **Search Accounts**  
  Enables users to filter accounts using keywords (e.g., account name or project).
- **Account List Table**  
  Displays key details such as Account Name, Account Number, Account Owner, Project Admins, and Project Name.
- **Export Button**  
  Allows downloading the displayed account data for reporting or analysis.
- **More Details (ℹ️ icon)**  
  Opens a detailed view popup with complete account information including:

  - Service Provider and Tenant
  - L1 and L2 Organization mapping
  - Cost Center and Environment
  - Compliance and Data Category
  - Account Owner and Project Admins
  - Data Protection and Business Continuity status
  - Account Status and Last Validation Date
- **Detail View Popup**  
  Provides a structured, read-only summary of all account attributes for validation and auditing.

---

![image-2026-6-8_12-59-57.png](https://analog.atlassian.net/wiki/download/attachments/163152177/image-2026-6-8_12-59-57.png)

**Figure 6: Account Management – Account Status Page**
