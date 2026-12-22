# 3 Linux Users

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="3-linux-users.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337024721/3+Linux+Users</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1249559253</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2024-11-05T19:03:05.226-05:00</td></tr><tr><th>Created by</th><td>Jeff Putsch</td></tr><tr><th>Last updated</th><td>2024-11-05T21:46:46.583-05:00</td></tr><tr><th>Last updated by</th><td>Jeff Putsch</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

As noted in the What Changed *(source page: 1 What Changed)* tab, CNAMEs (aliases) were put in place mapping the old edge servers to the new edge servers. Your current setups should just work.

Going forward, please update scripts and any setups you make to use the new perforce edge servers based on the SDC you are working at:

If you need to know the value of P4PORT to put in a .p4config file, you can use the "p4 set P4PORT" command and check the output as follows:

```
% p4 set P4PORT
P4PORT=p4e.adsiv.analog.com:1666
```

If the output looks like the above, (i.e. no "config ..." in the output), then the value of P4PORT can be put in a .p4config file, or used in scripts. If the output looks like the following:

```
% p4 set P4PORT                 
P4PORT=sjp4edge1.adsiv:1666 (config '/proj/jdp_sandbox/load_ws_1/.p4config')
```

i.e. there is a "config" in the output, then do not use the value of P4PORT in a .p4config file or scripts, instead use new value according to the table above.
