# Release Document 2.0

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="release-document-2.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163154570/Release+Document+2.0</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1692701504</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2026-02-08T22:42:36.051-05:00</td></tr><tr><th>Created by</th><td>Balasubramanyam Lakshman</td></tr><tr><th>Last updated</th><td>2026-02-08T22:44:13.717-05:00</td></tr><tr><th>Last updated by</th><td>Balasubramanyam Lakshman</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Sprint Release Document (Version 2.0)

## 1. Release Overview

- **Product / Project:** Cloud Self Service Portal
- **Release Name:** Initial Release (Go‑Live)
- **Sprint Number:** 13, 14, 15
- **Version:**2.0
- **Release Date: 26th November '25**
- **Release Owner: Balasubramanyam Lakshman**

## 2. What’s Included in This Release

This is the **first production release** of the application. It includes the core features required for initial usage.

### Key Features

<span id="s-n"></span><span id="feature-name"></span><span id="description"></span>

<table class="wrapped"><thead><tr><td style="text-align: left;vertical-align: top;"><p>S.N.</p></td><td style="text-align: left;vertical-align: top;"><p>Feature Name</p></td><td style="text-align: left;vertical-align: top;"><p>Description</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>1</p></td><td style="text-align: left;vertical-align: top;"><p>Request a VDI</p></td><td style="text-align: left;vertical-align: top;"><p>User can raise a request to avail the VDI, also they can perform life cycle actions (Reboot, Shutdown, Terminate, Start, Stop)</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>2</p></td><td style="text-align: left;vertical-align: top;"><p>Request a RAB</p></td><td style="text-align: left;vertical-align: top;"><p>User can raise a request to avail the RAB which will goes through the approval flow, also they can perform life cycle actions (Reboot, Shutdown, Start, Stop), all actions will go through approval flow.</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>3</p></td><td style="text-align: left;vertical-align: top;"><p>Reconfigure VDI config</p></td><td style="text-align: left;vertical-align: top;"><p>This feature can enable user to update configuration of the VDI </p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>4</p></td><td style="text-align: left;vertical-align: top;"><p>Edit RAB Request</p></td><td style="text-align: left;vertical-align: top;">This feature enables user to edit requested RAB configuration</td></tr><tr><td style="text-align: left;vertical-align: top;"><p>5</p></td><td style="text-align: left;vertical-align: top;"><p>Approval Management</p></td><td style="text-align: left;vertical-align: top;"><p>This feature enables Project Admins and Cloud Admin to Approve/Reject RAB requests.</p></td></tr></tbody></table>

## 3. Bug Fixes

As this is the **first release**, there are no prior production bugs. The following issues identified during development and testing have been resolved.

<span id="s-n"></span><span id="issue-summary"></span><span id="impact"></span>

<table class="wrapped"><thead><tr><td style="text-align: left;vertical-align: top;"><p>S.N.</p></td><td style="text-align: left;vertical-align: top;"><p>Issue Summary</p></td><td style="text-align: left;vertical-align: top;"><p>Impact</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>1</p></td><td style="text-align: left;vertical-align: top;"><p>Multi-Subnet Deployment to tackle VM config Availability limitations</p></td><td style="text-align: left;vertical-align: top;"><p>Low / Medium / High</p></td></tr></tbody></table>

## 4. Enhancements & Improvements

General improvements made during development for better usability and stability.

<span id="s-n"></span><span id="improvement"></span><span id="area"></span>

<table class="wrapped"><thead><tr><td style="text-align: left;vertical-align: top;"><p>S.N.</p></td><td style="text-align: left;vertical-align: top;"><p>Improvement</p></td><td style="text-align: left;vertical-align: top;"><p>Area</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>1</p></td><td style="text-align: left;vertical-align: top;"><p>Enhanced integration with Azure Active Directory to help FastTrack VDI needs for new onboardings / contract workers</p></td><td style="text-align: left;vertical-align: top;"><p><br/></p></td></tr></tbody></table>

## 5. Known Limitations

Known limitations or features planned for future releases.

<span id="item"></span><span id="description"></span>

<table class="wrapped"><thead><tr><td style="text-align: left;vertical-align: top;"><p>Item</p></td><td style="text-align: left;vertical-align: top;"><p>Description</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p><br/></p></td><td style="text-align: left;vertical-align: top;"><p><br/></p></td></tr></tbody></table>

## 6. User Impact & Actions

- **Who can use the system:** (End Users / Admins / Internal Team)
- **User Action Required:** No (First-time access only)

## 7. Future Roadmap (High Level)

Planned focus areas for upcoming releases.

- RAB Termination
- Support Persona
- Reports for Cloud Admin

## 8. Sign-off

<span id="role"></span><span id="name"></span><span id="date"></span>

<table class="wrapped"><thead><tr><td style="text-align: left;vertical-align: top;"><p>Role</p></td><td style="text-align: left;vertical-align: top;"><p>Name</p></td><td style="text-align: left;vertical-align: top;"><p>Date</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>Product Owner</p></td><td style="text-align: left;vertical-align: top;"><p><span>Cloud CCOE Team (Raghav Mohan &amp; Balasubramanyam Lakshman)</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>25th November '25</span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>QA / Business</p></td><td style="text-align: left;vertical-align: top;"><p><span>Balasubramanyam Lakshman, Amogh Shanbhag, Anju KV, &amp; Sulabh Jain</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>21st November '25</span></p></td></tr></tbody></table>

## 9. Notes

This release marks the **official launch** of the application. Feedback and issues should be reported through the standard support process.
