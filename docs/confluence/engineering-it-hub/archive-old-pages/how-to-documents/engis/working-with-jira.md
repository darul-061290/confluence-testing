# Working with Jira Guide

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019336/Working+with+Jira+Guide</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1871017539</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2026-07-07T14:21:13.326-04:00</td></tr><tr><th>Created by</th><td>Jared Rathbun</td></tr><tr><th>Last updated</th><td>2026-07-07T14:54:17.751-04:00</td></tr><tr><th>Last updated by</th><td>Jared Rathbun</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

This guide defines the standards and conventions for creating and managing issues in the **ENGIS** Jira project. All team members should follow these guidelines to ensure consistency across the board.

- [Breakdown of Issue Types](#breakdown-of-issue-types)
- [Creating the Title and Description](#creating-the-title-and-description)
- [Title (Summary)](#title-summary)
- [Description — Definition of Done (DoD)](#description-definition-of-done-dod)
- [Labeling Schema](#labeling-schema)
- [Available Labels](#available-labels)
- [Choosing the Correct Label](#choosing-the-correct-label)
- [Labeling Rules](#labeling-rules)
- [Start and End Dates](#start-and-end-dates)
- [Epics and Bugs — Big Picture Tab](#epics-and-bugs-big-picture-tab)
- [Stories, Tasks, and Subtasks — Time and Effort Tab](#stories-tasks-and-subtasks-time-and-effort-tab)
- [Date Guidelines](#date-guidelines)
- [Comments](#comments)
- [General Usage](#general-usage)
- [Required Comment on Date Changes](#required-comment-on-date-changes)
- [Import/Export Assist Tool](#importexport-assist-tool)

## Breakdown of Issue Types

Jira supports several issue types, each serving a distinct purpose. Using the correct type ensures proper hierarchy, reporting, and planning within the ENGIS project.

Issue Type Hierarchy

**Epic** → **Story / Task / Bug** → **Subtask**

<span id="issue-type"></span><span id="purpose"></span><span id="when-to-use"></span><span id="can-have-children"></span>

<table class="wrapped"><tbody><tr><th><strong>Issue Type</strong></th><th><strong>Purpose</strong></th><th><strong>When to Use</strong></th><th><strong>Can Have Children?</strong></th></tr><tr><td><strong>Epic</strong></td><td>A large body of work that groups related Stories, Tasks, and Bugs under a single strategic initiative.</td><td>Use when work spans multiple sprints or represents a major capability or initiative (e.g., "Migrate Storage Infrastructure to Cloud").</td><td>Yes — Stories, Tasks, Bugs</td></tr><tr><td><strong>Story</strong></td><td>A user-facing feature or capability described from the perspective of the end user or stakeholder.</td><td>Use when delivering a discrete, user-observable capability. The scope of stories is at your discretion, but they must have an achievable definition of done.</td><td>Yes — Subtasks</td></tr><tr><td><strong>Task</strong></td><td>A unit of technical or operational work that does not directly map to a user-facing feature.</td><td>Use for infrastructure work, configuration changes, documentation, or any work that is necessary but not a user story (e.g., "Upgrade Kubernetes nodes to v1.29").</td><td>Yes — Subtasks</td></tr><tr><td><strong>Subtask</strong></td><td>A smaller, granular piece of work that is a component of a parent Story or Task.</td><td>Use to break down a Story or Task into distinct actionable steps that can be individually assigned and tracked. Subtasks must always have a parent.</td><td>No</td></tr><tr><td><strong>Bug</strong></td><td>A defect, failure, or unintended behavior in an existing system or service.</td><td>Use when documenting a problem that needs to be diagnosed and fixed. Include reproduction steps, observed vs. expected behavior, and environment details in the description.</td><td>Yes — Subtasks</td></tr></tbody></table>

## Creating the Title and Description

### Title (Summary)

Titles should be concise, action-oriented, and descriptive enough to understand the issue without opening it. Follow these conventions:

- Use the format: `[Verb] [Object/System] — [Context]` where helpful (e.g., *"Configure NFS Mount Points for HPC Cluster Nodes"*).
- Avoid vague titles like *"Fix issue"* or *"Update config"*.
- For Bugs, prefix with a brief symptom: e.g., *"Login fails for LDAP users after IAM policy update"*.
- Keep titles under 80 characters when possible.

### Description — Definition of Done (DoD)

The description for every issue must include a **Definition of Done (DoD)** — a clear, verifiable goal that defines when the issue can be considered complete. This removes ambiguity and ensures consistent quality.

**DoD Best Practices**

- DoD criteria should be written so that *anyone on the team* can verify them independently.
- Avoid subjective criteria like "code looks good" — prefer "code reviewed and approved by at least one peer".
- For infrastructure changes, always include a verification step (e.g., smoke test, monitoring alert confirmation, or stakeholder sign-off).

## Labeling Schema

Labels categorize issues by the functional domain or capability area they belong to. **Every issue must have at least one label applied.** Labels enable cross-project filtering, portfolio-level reporting, and capacity planning by domain.

### Available Labels

<span id="label"></span><span id="domain"></span><span id="use-when"></span>

<table class="wrapped"><tbody><tr><th><strong>Label</strong></th><th><strong>Domain</strong></th><th><strong>Use When</strong></th></tr><tr><td><code>ICEngGovtEnclave</code></td><td>Government Enclave</td><td>Work related to government-classified or enclave environments, compliance with government security requirements, or isolated government tenant infrastructure.</td></tr><tr><td><code>ICEngBusinessContinuity</code></td><td>Business Continuity</td><td>DR planning, backup and recovery, failover testing, RTO/RPO-related work, or any effort to ensure operational resilience.</td></tr><tr><td><code>ICEngCoreOperations</code></td><td>Core Operations</td><td>Day-to-day operational tasks, runbook updates, incident response, maintenance windows, or process improvements to operations workflows.</td></tr><tr><td><code>ICEngCustomerEngagement</code></td><td>Customer Engagement</td><td>Work directly tied to customer-facing services, onboarding, customer requests, or improving customer experience and SLA adherence.</td></tr><tr><td><code>ICEngLinux/UnixPlatforms</code></td><td>Linux / Unix Platforms</td><td>OS-level work on Linux or Unix systems, including patching, kernel tuning, package management, and platform hardening.</td></tr><tr><td><code>ICEngStorage</code></td><td>Storage</td><td>SAN, NAS, NFS, object storage, storage provisioning, capacity expansion, or storage performance issues.</td></tr><tr><td><code>ICEngCloud</code></td><td>Cloud</td><td>Public, private, or hybrid cloud infrastructure work including provisioning, cloud migrations, cloud-native service configuration, and cost optimization.</td></tr><tr><td><code>ICEngSW/Containerization</code></td><td>Software / Containerization</td><td>Container platform work (Docker, Podman, Kubernetes, OpenShift), image management, Helm charts, or software deployment pipelines.</td></tr><tr><td><code>ICEngCoreInfra/Sys-Mgt</code></td><td>Core Infrastructure / Systems Management</td><td>Physical and virtual infrastructure management, server lifecycle, network configuration, DNS, DHCP, monitoring, and systems management tooling.</td></tr><tr><td><code>ICEngEnvCodeBase</code></td><td>Environment Code Base</td><td>Infrastructure-as-code, automation scripts, configuration management (Ansible, Terraform, etc.), or any work on the environment's code repositories.</td></tr><tr><td><code>ICEngIAM</code></td><td>Identity &amp; Access Management</td><td>User provisioning, LDAP/AD integration, role-based access control, secrets management, certificate management, or authentication and authorization changes.</td></tr><tr><td><code>ICEngHPC</code></td><td>High-Performance Computing</td><td>HPC cluster management, job scheduling (Slurm, PBS), interconnects, parallel file systems, or compute-intensive workload support.</td></tr></tbody></table>

### Choosing the Correct Label

Due to Jira's ability to easily create new labels, it is recommended to search "ICEng" in the Labels field. This will show a list of all labels the team uses.

![image-2026-7-7_14-42-28.png](https://analog.atlassian.net/wiki/download/attachments/337019336/image-2026-7-7_14-42-28.png)

### Labeling Rules

- **Minimum one label per issue.** Do not leave issues unlabeled.
- **Multiple labels are permitted** when work genuinely spans domains (e.g., a cloud storage migration may carry both `ICEngCloud` and `ICEngStorage`).
- **Epics should have labels** that reflect the primary domain(s) of the initiative; child issues should inherit and refine labels as appropriate.
- Do not create custom or ad-hoc labels outside the approved list above without team consensus.

## Start and End Dates

All issues must have a **Start Date** and **End Date** (due date) set. These fields drive capacity planning, roadmap views, and Big Picture reporting. The location of these fields differs by issue type.

### Epics and Bugs — Big Picture Tab

For **Epics** and **Bugs**, the Start Date and End Date fields are located in the **Big Picture** tab of the issue detail view.

Screenshot: Big Picture Tab — Start and End Date Fields (Epic / Bug)

![image-2026-7-7_14-44-19.png](https://analog.atlassian.net/wiki/download/attachments/337019336/image-2026-7-7_14-44-19.png)

### Stories, Tasks, and Subtasks — Time and Effort Tab

For **Stories**, **Tasks**, and **Subtasks**, the Start Date and End Date fields are located in the **Time and Effort** tab of the issue detail view.

Screenshot: Time and Effort Tab — Start and End Date Fields (Story / Task / Subtask)

![image-2026-7-7_14-43-38.png](https://analog.atlassian.net/wiki/download/attachments/337019336/image-2026-7-7_14-43-38.png)

### Date Guidelines

- **Start Date** should reflect when active work is expected to begin, not when the issue was created.
- **End Date** should reflect the target completion date, aligned with sprint boundaries or milestone dates where applicable.
- Dates must be set at the time the issue is groomed and accepted into a sprint or planning cycle.
- If dates shift, see **Section 5** for comment requirements.

Date Changes Require a Comment

Any change to a Start or End Date **must** be accompanied by a comment on the issue. See Section 1.5 for details.

!!! warning
    It is important that you only use the "*Start Date*" and "*End Date*" fields. **Do not use the "Target Start" and "Target End" date fields.**

## Comments

The Comments field is the primary communication channel for an issue's activity log. It should be used to document decisions, blockers, progress updates, and any changes to the issue's scope or timeline.

### General Usage

- Use comments to provide status updates during active work (e.g., "Completed storage node configuration on nodes 1–4. Nodes 5–6 in progress.").
- Use comments to document blockers and their resolution.
- Tag relevant team members using **@mention** when their input or awareness is needed.
- Do not use comments to restate the description — comments should add new information.

### Required Comment on Date Changes

**Any time the Start Date or End Date of an issue is changed, a comment must be added to the issue explaining the change.** This creates an auditable record of timeline shifts and provides context for stakeholders reviewing the issue.

Keep Comments Factual and Concise

## Import/Export Assist Tool

A tool has been created to assist in exporting all Jira tasks as an excel sheet. It also allows for reimporting. This allows for quickly viewing issues, making bulk updates, or creating new issues.

The tool is located at [https://jira-tools.apps.us1wilmopdev.openshift.analog.com/](https://ira-tools.apps.us1wilmopdev.openshift.analog.com/)
