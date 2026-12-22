# Restore deleted files

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840488/Restore+deleted+files](restore-deleted-fi.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840488 |
| Space | EEKMS |
| Created | 2019-03-01T13:16:10.073Z |
| Created by | Anonymous |
| Last updated | 2025-02-27T07:18:52.791Z |
| Last updated by | Former user (Deleted) |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, how-to-article, infrastructure, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Overview

If you accidentally delete a file or folder, you may be able to recover it using a snapshot. If not found, raise a ticket to restore from Backup.

## Step 1: Go to your File Location

Open a Linux Terminal

Check your current directory.

Run:

```
pwd
```

![image-20261204-062401.png](../../../assets/337281860/image-20261204-062401.png)

Go to the folder where the deleted file was located:

Run:

!!! note
    Replace the example path with your actual folder path.

```
cd /path/to/your/folder
```

![image-20261204-062551.png](../../../assets/337281860/image-20261204-062551.png)

## Step 2: Check Available Snapshots

Run:

```
ls -la .snapshot
```

![image-20261204-063208.png](../../../assets/337281860/image-20261204-063208.png)

!!! info
    You may see hourly, daily, or weekly snapshots.

## Step 3: Find Your Deleted File

1. Open a snapshot directory

Run:

```
cd .snapshot
pwd
ls -lrt
```

![image-20261204-064049.png](../../../assets/337281860/image-20261204-064049.png)

2. Choose an available snapshot

```
cd <snapshot_name>
ls -lrt
```

![image-20261204-072019.png](../../../assets/337281860/image-20261204-072019.png)

!!! info
    Replace `<snapshot_name>` with the actual snapshot name.

!!! info
    Check whether your deleted file is present.

## Step 4: Restore the File

1. If you find the file, copy it to a safe location.

Example:

!!! note
    Replace `result.txt` with your actual file name.

!!! info
    **Important:** Copy the file rather than moving it. Do not modify the snapshot.

```
cp result.txt /home/caquino/Downloads/result_restored.txt
```

![image-20261204-072330.png](../../../assets/337281860/image-20261204-072330.png)

2. Verify the recovered file:

```
ls -l /home/caquino3/Downloads/
```

![image-20261204-072408.png](../../../assets/337281860/image-20261204-072408.png)

# Need help?

If the file is missing or you cannot access the snapshot, submit an IT support ticket.

Include:

- File or folder name
- Original file path
- Approximate deletion date and time
- Server hostname
- Error message, if any

Engineering IT will check whether recovery from backup is possible.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047043"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
