# RS jobs pending with reason "k"

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840492/RS+jobs+pending+with+reason+k](rs-jobs-pending-wi.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840492 |
| Space | EEKMS |
| Created | 2018-07-26T13:36:06.843Z |
| Created by | Former user (Deleted) |
| Last updated | 2025-02-04T09:42:14.128Z |
| Last updated by | Former user (Deleted) |
| Version | 12 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |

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
