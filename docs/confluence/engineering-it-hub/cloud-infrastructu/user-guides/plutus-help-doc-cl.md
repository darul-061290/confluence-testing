# Plutus Help Doc ( Cloud Admin)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="plutus-help-doc-cl.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152068/Plutus+Help+Doc+Cloud+Admin</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1836675457</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2026-06-07T12:18:22.058-04:00</td></tr><tr><th>Created by</th><td>Anju KV</td></tr><tr><th>Last updated</th><td>2026-06-08T03:30:26.395-04:00</td></tr><tr><th>Last updated by</th><td>Anju KV</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

### ![image-2026-5-13_19-31-8.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-5-13_19-31-8.png)

> **Figure 1: Landing Page – Account Ownership Overview**

---

## 2. Administration → Tenant Management

### Overview

The **Tenant Management** page enables cloud admins to manage and maintain tenant records across selected Cloud Service Providers (CSPs). It provides a centralized view of all tenants.

---

### Key Features

- CSP-based tenant filtering (e.g., AWS/Azure/GCP selection dropdown).
- Displays a list of all tenants associated with the selected CSP.
- Provides option to add new tenants.
- Enables modification of existing tenant details.
- Action column with edit controls for each tenant.

---

### Functionality

- **CSP Selection Dropdown**

  - Allows users to filter tenants based on the selected cloud provider (e.g., AWS).
  - Dynamically updates the tenant list based on selection.
- **Tenant List Table**

  - Displays tenant names in a structured table.
  - Includes the following columns:
    - **Tenant Name** – Name of the tenant (e.g., ACT, DigitalHealthCare, Garage, Gov, etc.).
    - **Action** – Provides controls to manage each tenant.
- **Edit Tenant (✏️ icon)**

  - Allows users to update tenant details.
  - Opens an editable form for modifying tenant information.
- **Add New Tenant Button**

  - Opens a tenant creation form.
  - Enables users to onboard new tenants into the system.
- **Suspend/Inactive Indicator (🚫 icon)**

  - Visible only for tenants that have no associated accounts, allowing the tenant to be suspended.

---

![image-2026-6-7_21-54-4.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-6-7_21-54-4.png)

**Figure 2: Administration – Tenant Management Page**

## 3. Administration → Organization Management

### Overview

The **Organization Management** page allows users to manage hierarchical structures by maintaining **L1 (Level 1)** and **L2 (Level 2)** organizations. It helps organize tenants and accounts under structured business units.

---

### Key Features

- Supports L1 and L2 organizational hierarchy.
- Displays list of L1 organizations.
- Provides option to add new L1 organizations.
- Enables adding L2 organizations under selected L1.
- Action menu (⚙️) for quick edit and configuration.

---

### Functionality

- **L1 Organizations List**  
  Displays all Level 1 organizations with scroll support and selection highlighting.
- **Add L1 Button**  
  Allows users to create new L1 organizations.
- **Settings (⚙️) Menu**  
  Provides options to:

  - Edit L1 organization
  - Add L2 organization
- **L2 Organizations Panel**  
  Shows L2 organizations mapped to the selected L1 or displays *“No L2 organizations”* when none exist.

---

**Figure 4: Administration – Organization Management Page**

Here is a **short and clear Confluence document** for the **Account Addition** screen:

---

## 4. Account Management → Account Addition

### Overview

The **Account Addition** page enables users to add new cloud accounts into the platform by capturing required account, organizational, and compliance details.

---

### Key Features

- Supports onboarding of new cloud accounts.
- Captures account, tenant, and organization details.
- Includes governance fields such as compliance, environment, and data category.
- Allows assignment of account owner and project admins.
- Built-in validation for mandatory fields.

---

### Functionality

- **Service Provider Selection**  
  Select the cloud provider (e.g., AWS, Azure, GCP) for the account.
- **Account Details Section**  
  Enter core details such as Account Number, Account Name, and Tenant Name.
- **Organization Mapping**  
  Assign the account to an L2 Organization and associated Team.
- **Project & Ownership Details**  
  Capture Project Name, Account Owner Email ID, and Project Admins.
- **Governance Fields**  
  Define Cost Center, Environment, Compliance Type, and Data Category.
- **Security & Compliance Options**  
  Indicate if Data Protection Strategy and Business Continuity Plan are in place (Yes/No).
- **Form Actions**

  - **Submit** → Saves and registers the account
  - **Cancel** → Discards the entered data

---

![image-2026-6-8_12-13-24.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-6-8_12-13-24.png)

**Figure 4: Account Management – Account Addition Page**

---

## 5. Account Management → Account Validation

### Overview

This page provides detailed account validation status across all CSPs, including validation progress, pending accounts, and anomaly detection.

---

### Key Features

- CSP-wise account validation summary.
- Displays validated and pending validation accounts.
- Highlights accounts with anomalies.
- Provides action option to resolve issues.

### Functionality

- Shows account validation status per CSP.
- Identifies accounts requiring validation.
- Displays accounts with anomalies for correction.
- **Fix Anomalies** button:

  - Opens a form to resolve data issues
  - Enables correction of incomplete or invalid account data

### ![image-2026-5-13_19-32-6.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-5-13_19-32-6.png)

> **Figure 5: Account Management – Account Validation Page**

---

## 6. Account Modification

### Overview

This page allows users to search, filter, and modify account details using advanced filtering capabilities.

### Key Features

- Advanced **Filter Builder** for account search.
- Ability to filter accounts using multiple conditions.
- Edit functionality for updating account details.

### Functionality

- Users can apply filters to refine account search results.
- Supports complex filtering criteria via filter builder.
- **Edit Button**:

  - Allows modification of selected account details
  - Updates are saved based on validation rules and permissions

![image-2026-5-13_19-32-41.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-5-13_19-32-41.png)

> **Figure 6: Account Modification Page – Filter & Edit View**

---

## 7. Account Anomalies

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

### ![image-2026-5-13_19-35-5.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-5-13_19-35-5.png)

> **Figure 7: Account Anomalies Overview Page**

---

## 7. Account Management → Account Status

### Overview

The **Account Status** page provides a consolidated view of all onboarded cloud accounts along with their ownership, project, and configuration details. It allows users to search, review, export, and view detailed account information.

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

![image-2026-6-8_12-59-57.png](https://analog.atlassian.net/wiki/download/attachments/163152068/image-2026-6-8_12-59-57.png)

**Figure 6: Account Management – Account Status Page**

---
