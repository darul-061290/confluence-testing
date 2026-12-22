# 4 Help and Troubleshooting

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="4-help-and-trouble.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021392/4+Help+and+Troubleshooting</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1249559255</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2024-11-05T19:03:25.305-05:00</td></tr><tr><th>Created by</th><td>Jeff Putsch</td></tr><tr><th>Last updated</th><td>2024-11-06T12:47:55.010-05:00</td></tr><tr><th>Last updated by</th><td>Jeff Putsch</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Issues the pre-dated the update

### "Client 'XXXX' is restricted to use on server 'commit.adi', not on server 'p4d\_edge\_wilm'.

The client "XXXX" was created by directly access the old Wilmington commit server. This client needs to be moved to the Wilmington edge server. Please file an EEHELP ticket to get the client moved.

## Global label behavior

Global labels can now be created immediately using the the "p4 label -g LABEL\_NAME" command. Be sure to use "p4 labelsync -g ..." with global labels.  
More details about creating and migrating labels can be found on the following page Perforce: How to share labels (tags) at different sites? *(source page: Perforce: How to share labels (tags) at different sites?)*
