# RS jobs pending with reason "k"

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="f41c1c1edb6e"><strong>Original:</strong> <a href="rs-jobs-pending-wi.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840492/RS+jobs+pending+with+reason+k</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="f4fb61e2bed3" data-layout="default"><tbody><tr ac:local-id="ebcedc19ce95"><th ac:local-id="8fd37d1d1f10"><p local-id="a9c329b78eb0">Source system</p></th><td ac:local-id="d1368f4ed57b"><p local-id="92d3d2b16d78">Confluence</p></td></tr><tr ac:local-id="37c9499bc198"><th ac:local-id="d1f9507ec35c"><p local-id="6e3016cfe119">Source page ID</p></th><td ac:local-id="c466bf63f5f9"><p local-id="e141e7701eef">109840492</p></td></tr><tr ac:local-id="bd9698fa67f6"><th ac:local-id="dc14a6768134"><p local-id="defbef5b4abb">Space</p></th><td ac:local-id="1a2e3a333f56"><p local-id="94c2db4820d6">EEKMS</p></td></tr><tr ac:local-id="66aa8844cb1f"><th ac:local-id="266b618bd207"><p local-id="0959a8711dfc">Created</p></th><td ac:local-id="2f1c0dbd47d7"><p local-id="ac607ca9ebfa">2018-07-26T13:36:06.843Z</p></td></tr><tr ac:local-id="644ad7109f6e"><th ac:local-id="82d7e9582905"><p local-id="b43dde601a41">Created by</p></th><td ac:local-id="714529fd0029"><p local-id="53fc261d5ed6">Former user (Deleted)</p></td></tr><tr ac:local-id="236aa52c0218"><th ac:local-id="4ee84c8d3edf"><p local-id="45aa32baab63">Last updated</p></th><td ac:local-id="12c01febb60e"><p local-id="0167f64aa1f3">2025-02-04T09:42:14.128Z</p></td></tr><tr ac:local-id="1c072e204ac0"><th ac:local-id="abe05fa94f6e"><p local-id="dc4089047648">Last updated by</p></th><td ac:local-id="56e122bf6646"><p local-id="cb09f0b033e6">Former user (Deleted)</p></td></tr><tr ac:local-id="da8f07b87262"><th ac:local-id="2acc256c7df6"><p local-id="62dd00e28dcf">Version</p></th><td ac:local-id="38e0e7b5d6a4"><p local-id="585d57c47bd9">12</p></td></tr><tr ac:local-id="278a3febc9b7"><th ac:local-id="0ce46d292c02"><p local-id="ff9bd3afde3e">Placed under</p></th><td ac:local-id="23165ed3a0d7"><p local-id="17a1d57eb530">Engineering</p></td></tr><tr ac:local-id="139e1a8dbd41"><th ac:local-id="04f6ac498811"><p local-id="722872a551d4">Copied at</p></th><td ac:local-id="f870abc738ff"><p local-id="93a753c160d8">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="d47bf8ed2fc8"><th ac:local-id="cbd41d17ea8d"><p local-id="9439aec844b5">Labels</p></th><td ac:local-id="4e9f164996fd"><p local-id="5b3b29b4e1d6">user, troubleshooting-article, engineering-infrastructure, infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="ebf4269dc782"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

RS jobs remain in a pending state even when execution slots and licenses are available.

Running `bjobs -l` shows pending reason `k`.

This may be associated with Kerberos authentication or access to the user's home directory.

## Resolution

**Step 1. Check the pending job**

Open a terminal on your RS submission host.

Run:

```
bjobs -l <job_id>
```

!!! info
    Replace `<job_id>` with your pending job ID.

    Check whether the job reports pending reason `k`.

**Step 2. Check your Kerberos credentials**

Run:

```
klist
```

!!! info
    If your Kerberos ticket is missing or expired, run:

```
kinit
```

!!! info
    Enter your password when prompted.

    Verify the ticket, run:

```
klist
```

!!! info
    **Expected result:** A valid Kerberos ticket is displayed.

**Step 3. Check home-directory access**

Run:

```
ls -ld "$HOME"
```

!!! info
    If you know the execution host and have permission to connect, run:

```
ssh <execution_host> 'ls -ld "$HOME"'
```

!!! info
    Replace `<execution_host>` with the actual execution host.

    **Expected result:** Your home-directory information is displayed without an access error.

    If access fails, contact Engineering IT Support.

**Step 4. Retry the job**

After obtaining a valid Kerberos ticket, retry your original job.

Check its status:

```
bjobs -l <job_id>
```

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047063"></span>

<table ac:local-id="429ab822a4ff" data-layout="full-width"><colgroup><col style="width: 148.0px;"/><col style="width: 411.0px;"/></colgroup><tbody><tr ac:local-id="b3ad840da6bd"><th ac:local-id="27f0f871e53f"><p local-id="4f825bf27676"></p><p local-id="b5824b2b26d3">Audience</p></th><td ac:local-id="4bd8a7b0e5ae"><p local-id="0c9f4aee5a88"><ac:placeholder ac:local-id="4182dc736755">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="8819f4116bcc"></p></td></tr><tr ac:local-id="3c2f3cb63c5e"><th ac:local-id="dfab67412d16"><p local-id="ebfbf4c9e52c">Document Type</p></th><td ac:local-id="014df19e1adb"><p local-id="ba65d51a8ed3"><ac:placeholder ac:local-id="d8e4998e5eee">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="46689976b049"></p></td></tr><tr ac:local-id="9d015dd7bd59"><th ac:local-id="91e7865d743f"><p local-id="fdb867890e0f">Related tool or process</p></th><td ac:local-id="7ba020ae828f"><p local-id="c552d99aacbd"><ac:placeholder ac:local-id="fc45297d4283">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="6a353b8a687f"></p></td></tr><tr ac:local-id="23dd6dcd855d"><th ac:local-id="8d9b427260dc"><p local-id="11a6ef7ab871">UDE Function</p></th><td ac:local-id="73a17626a15b"><p local-id="7db9c098afe7"><ac:placeholder ac:local-id="56b0f7d78fcc">Which UDE Functional area does this relate to? </ac:placeholder></p><p local-id="cc4d31ad7d63"></p></td></tr><tr ac:local-id="179f1df47a33"><th ac:local-id="b2371387b740"><p local-id="fad4101febd4">Author</p></th><td ac:local-id="bffea017e063"><p local-id="c36333fa46d0"></p></td></tr><tr ac:local-id="d15cf4b36331"><th ac:local-id="c91595a8ded4"><p local-id="e133f046bb55">Contributors</p></th><td ac:local-id="0ca3be8ccf14"><p local-id="6f2b620ccb8b"></p><p local-id="27895d64dd28"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="ab6126c6b322"></p></td></tr><tr ac:local-id="52df3d2230c8"><th ac:local-id="e7eeb27864cd"><p local-id="632c3e11a27c">Date updated</p></th><td ac:local-id="2ba282497b02"><p local-id="2f8ec75431e2"></p><p local-id="0f88339242d6"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="c0874886cdd7"></p></td></tr></tbody></table>

**Expected result:** The job no longer remains pending because of the authentication issue.

#### Jobs Submitted Through Cron

If the problem occurs only with cron-submitted jobs:

1. Confirm that an equivalent job works when submitted interactively.
2. Check your Kerberos credentials using `klist`.
3. Contact Engineering IT Support if the job works interactively but fails through cron.

The original KB recommends configuring `KRB5CCNAME` using `/cad/adi/bin/krb5ccname`. This should not be presented as a universal end-user fix until the command and required shell syntax are verified in the current environment.

!!! info
    #### If the Issue Persists

    Contact Engineering IT Support and provide:

    - Job ID
    - Pending reason displayed by `bjobs -l`
    - Submission host
    - Execution host, if known
    - Whether the job was submitted interactively or through cron
    - Relevant error messages

    Do not share your password or Kerberos ticket files.
