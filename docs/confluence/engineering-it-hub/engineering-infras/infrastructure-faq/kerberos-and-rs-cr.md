# Kerberos and RS Cron Failures

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="e6de713b7f1f"><strong>Original:</strong> <a href="kerberos-and-rs-cr.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840453/Kerberos+and+RS+Cron+Failures</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="9e39a99985f6" data-layout="align-start"><tbody><tr ac:local-id="5cdddd44ba97"><th ac:local-id="d227116b2844"><p local-id="19cfbf59be9e"><strong>Source system</strong></p></th><td ac:local-id="6ef599f1d30b"><p local-id="f6f5db8692ad">Confluence</p></td></tr><tr ac:local-id="b0b600069395"><th ac:local-id="f33463497479"><p local-id="05ce17fe8cb8"><strong>Source page ID</strong></p></th><td ac:local-id="356fb15513da"><p local-id="caf56f31f9db">109840453</p></td></tr><tr ac:local-id="e65d6bd585e1"><th ac:local-id="8641cf18e9e0"><p local-id="afeea27df735"><strong>Space</strong></p></th><td ac:local-id="ed33d7471ac7"><p local-id="8cf36edf7666">EEKMS</p></td></tr><tr ac:local-id="473e4a0780a6"><th ac:local-id="1f0806388236"><p local-id="2f426de676f4"><strong>Created</strong></p></th><td ac:local-id="f05d246b36c6"><p local-id="08d9e6a1a375">2019-06-27T13:31:12.203Z</p></td></tr><tr ac:local-id="8fa547245545"><th ac:local-id="21c0332b6336"><p local-id="1a7898f1313f"><strong>Created by</strong></p></th><td ac:local-id="e953fc4d0273"><p local-id="0ff76c2f0bc8">Anonymous</p></td></tr><tr ac:local-id="ac134eedc814"><th ac:local-id="af151effd9d6"><p local-id="1a6b9c7c671e"><strong>Last updated</strong></p></th><td ac:local-id="82b017efe906"><p local-id="0ec401e069a1">2024-10-21T09:00:42.281Z</p></td></tr><tr ac:local-id="7e74e53fee77"><th ac:local-id="8c559ef8b187"><p local-id="f31d59aa8bb1"><strong>Last updated by</strong></p></th><td ac:local-id="c07157e9a4ea"><p local-id="94e8c8f7f668">Former user (Deleted)</p></td></tr><tr ac:local-id="c29537f8a56b"><th ac:local-id="a07aaac748f1"><p local-id="dff21c13485e"><strong>Version</strong></p></th><td ac:local-id="4f67554c8935"><p local-id="4e14315f6f81">7</p></td></tr><tr ac:local-id="0ce8130b8799"><th ac:local-id="a4d3777bd908"><p local-id="e6f3069ecb30"><strong>Placed under</strong></p></th><td ac:local-id="e36a9756c798"><p local-id="64da57b5ef7c">Engineering</p></td></tr><tr ac:local-id="7380ca15071e"><th ac:local-id="a263f10cf4b8"><p local-id="e7249dfc703f"><strong>Copied at</strong></p></th><td ac:local-id="6865c4f19692"><p local-id="6fe1130f00bc">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="0d3284390706"><th ac:local-id="aec14ba582e0"><p local-id="857927080e61"><strong>Labels</strong></p></th><td ac:local-id="92081408e59a"><p local-id="cf89db3bbf73">user, infrastructure, engineering-infrastructure, troubleshooting-article, eekms-kb-article</p></td></tr></tbody></table><p local-id="154626245a2f"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

A regression runs successfully when executed manually from a Linux terminal but fails when executed through a scheduled cron job.

Example error:

```
ADSIM Fatal :: RS bsub command failed

ERROR, bsub: could not obtain the kerberos
cache file (get_fail:20, scp_fail:0)
```

### Possible Cause

The cron job may not have access to the same Kerberos credentials as the interactive terminal session.

### Troubleshooting Steps

#### Step 1: Open a Linux terminal

Log in to the Linux environment where the cron job runs.

#### Step 2: Check Kerberos credentials

```
klist
```

![image-20261210-054314.png](../../../assets/337281518/image-20261210-054314.png)

!!! info
    **Expected result:** Valid Kerberos ticket information is displayed.

    If no valid ticket is available, continue to Step 3.

#### Step 3: Obtain a Kerberos ticket

Run:

```
kinit
```

![image-20261210-054500.png](../../../assets/337281518/image-20261210-054500.png)

!!! info
    Enter your password when prompted.

Verify the ticket:

```
klist
```

#### Step 4: Check the scheduled job

!!! info
    If the Kerberos ticket is valid but the cron job still fails, contact Engineering IT.

    A valid ticket in your terminal does not guarantee that the scheduled cron process can access it.

### Escalation

!!! info
    Provide Engineering IT with:

    1. Linux username.
    2. Hostname where the cron job runs.
    3. Exact error message.
    4. Output of `klist` (excluding sensitive credential information).
    5. Time of the failed cron execution.

    Engineering IT will investigate the Kerberos credential access associated with the scheduled job.

### Reference

!!! info
    Kerberos User Guide

    **Related issue:** EEHELP-23550

# 

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044722"></span>

<table ac:local-id="45cdf4201d43" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 108.0px;"/><col style="width: 297.0px;"/></colgroup><tbody><tr ac:local-id="06c720ce7694"><th ac:local-id="77092dbf4f80"><p local-id="408a97f7023f"><strong>Audience</strong></p></th><td ac:local-id="6f9d042480fb"><p local-id="b504897f2927"><ac:placeholder ac:local-id="b0a9fbfc5014">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="08e732be26ce"></p></td></tr><tr ac:local-id="a960e34d7bf5"><th ac:local-id="646ea8574615"><p local-id="a1dbf6f4a4db"><strong>Document Type</strong></p></th><td ac:local-id="56d2889db254"><p local-id="d8ab6d5559fd"><ac:placeholder ac:local-id="96e8103190a1">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="49f76ecd9383"></p></td></tr><tr ac:local-id="dff559523e9a"><th ac:local-id="bafe892158fd"><p local-id="fd9f4f685f5e"><strong>Related tool or process</strong></p></th><td ac:local-id="71df0b57be12"><p local-id="91ec9a8f1fbb"><ac:placeholder ac:local-id="160b20dbb880">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="a43231de7406"></p></td></tr><tr ac:local-id="811af3abf99d"><th ac:local-id="6ec74ec5c2af"><p local-id="036c74e73bc8"><strong>UDE Function</strong></p></th><td ac:local-id="ebe382df1505"><p local-id="2881709be326"><ac:placeholder ac:local-id="e1a5f527d4ab">Which UDE Functional area does this relate to? </ac:placeholder></p><p local-id="35183b9afc82"></p></td></tr><tr ac:local-id="594b3375b0e8"><th ac:local-id="6d10b56f59f8"><p local-id="0c50b6a81c30"><strong>Author</strong></p></th><td ac:local-id="dd0ade808d38"><p local-id="d4d3a19222be"></p></td></tr><tr ac:local-id="4a6a0eb79ccf"><th ac:local-id="31029194030d"><p local-id="50657f7877b9"><strong>Contributors</strong></p></th><td ac:local-id="6bcfeb176b85"><p local-id="dec955bcfd2a"></p><p local-id="e27cda9e4d2e"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="5eebe59abd73"></p></td></tr><tr ac:local-id="48cbedc8c9f9"><th ac:local-id="ff21e165b172"><p local-id="ddb9735a263c"><strong>Date updated</strong></p></th><td ac:local-id="75e202ecd453"><p local-id="5b3f96686bc5"></p><p local-id="e9946f032b1e"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="f7cbab12a2e0"></p></td></tr></tbody></table>
