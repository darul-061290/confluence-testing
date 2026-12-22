# 4 Help and Troubleshooting

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021392/4+Help+and+Troubleshooting](4-help-and-trouble.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1249559255 |
| Space | ENGIS |
| Created | 2024-11-05T19:03:25.305-05:00 |
| Created by | Jeff Putsch |
| Last updated | 2024-11-06T12:47:55.010-05:00 |
| Last updated by | Jeff Putsch |
| Version | 5 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

## Issues the pre-dated the update

### "Client 'XXXX' is restricted to use on server 'commit.adi', not on server 'p4d\_edge\_wilm'.

The client "XXXX" was created by directly access the old Wilmington commit server. This client needs to be moved to the Wilmington edge server. Please file an EEHELP ticket to get the client moved.

## Global label behavior

Global labels can now be created immediately using the the "p4 label -g LABEL\_NAME" command. Be sure to use "p4 labelsync -g ..." with global labels.  
More details about creating and migrating labels can be found on the following page Perforce: How to share labels (tags) at different sites? *(source page: Perforce: How to share labels (tags) at different sites?)*
