# Engineering Data Lifecycle Management

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019653/Engineering+Data+Lifecycle+Management](engineering-data-l.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1223049287 |
| Space | ENGIS |
| Created | 2024-10-10T12:35:29.342-04:00 |
| Created by | Richard Adams |
| Last updated | 2024-11-14T15:30:47.652-05:00 |
| Last updated by | Richard Adams |
| Version | 4 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

#### Summary and Drivers:

- Cost/space optimization: utilizing modern technologies for on disk optimization and data archiving/cleanup to ensure cost effectiveness and space optimization
- Scalability and performance: avoid data bloat to ensure long term scalability, sustainability, and performance
- Security and compliance: minimizing data IP exposure surface within the regional Secure Development Centers/Clouds (SDC's)

#### User Departure Policy

When an Engineering user leaves ADI all user home directory will be archived for all SDC locations and the users nobackup area(s) will be removed. *This will occur 6 months after the users last day.* The users manager will be notified via email when the Enginerring Linux account is disabled, this notification will include a notification of the nobackup clenaup target date. A second and final notification we bee sent two weeks prior to the 6 month deletion date. At 6 months the archived/compressed home directory will be moved to read only storage and the user nobackup will be deleted. Note: nobaclup data is not revocerable once deleted.

- User home directories and nobackup removal/archive policy, 6 months with Manager notification
- Disk location pointers and account/profile will be retained indefinately for reference

#### Active/Development Project Data Residency

Inactive workspaces will be archived after 2 years of inactivity. The managed data in the workspace will be  removed and

- Location and Member audit
- Closing a Project at a site
- Project based nobackup for site close

#### Project Done/Closure

- ADDM/Perforce, defining done
- Legacy Design Management. defining done
- Cloud project complete definition and data policy
- Location/footprint scale back
- Project based nobackup
- Project Archiving
