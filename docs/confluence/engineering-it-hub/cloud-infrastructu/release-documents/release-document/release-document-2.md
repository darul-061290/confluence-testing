# Release Document 2.0

**Original:** [https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163154570/Release+Document+2.0](release-document-2.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1692701504 |
| Space | CLOUDINFRA |
| Created | 2026-02-08T22:42:36.051-05:00 |
| Created by | Balasubramanyam Lakshman |
| Last updated | 2026-02-08T22:44:13.717-05:00 |
| Last updated by | Balasubramanyam Lakshman |
| Version | 2 |
| Placed under | Cloud |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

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

| S.N. | Feature Name | Description |
| --- | --- | --- |
| 1 | Request a VDI | User can raise a request to avail the VDI, also they can perform life cycle actions (Reboot, Shutdown, Terminate, Start, Stop) |
| 2 | Request a RAB | User can raise a request to avail the RAB which will goes through the approval flow, also they can perform life cycle actions (Reboot, Shutdown, Start, Stop), all actions will go through approval flow. |
| 3 | Reconfigure VDI config | This feature can enable user to update configuration of the VDI |
| 4 | Edit RAB Request | This feature enables user to edit requested RAB configuration |
| 5 | Approval Management | This feature enables Project Admins and Cloud Admin to Approve/Reject RAB requests. |

## 3. Bug Fixes

As this is the **first release**, there are no prior production bugs. The following issues identified during development and testing have been resolved.

<span id="s-n"></span><span id="issue-summary"></span><span id="impact"></span>

| S.N. | Issue Summary | Impact |
| --- | --- | --- |
| 1 | Multi-Subnet Deployment to tackle VM config Availability limitations | Low / Medium / High |

## 4. Enhancements & Improvements

General improvements made during development for better usability and stability.

<span id="s-n"></span><span id="improvement"></span><span id="area"></span>

| S.N. | Improvement | Area |
| --- | --- | --- |
| 1 | Enhanced integration with Azure Active Directory to help FastTrack VDI needs for new onboardings / contract workers |  |

## 5. Known Limitations

Known limitations or features planned for future releases.

<span id="item"></span><span id="description"></span>

| Item | Description |
| --- | --- |
|  |  |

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

| Role | Name | Date |
| --- | --- | --- |
| Product Owner | Cloud CCOE Team (Raghav Mohan & Balasubramanyam Lakshman) | 25th November '25 |
| QA / Business | Balasubramanyam Lakshman, Amogh Shanbhag, Anju KV, & Sulabh Jain | 21st November '25 |

## 9. Notes

This release marks the **official launch** of the application. Feedback and issues should be reported through the standard support process.
