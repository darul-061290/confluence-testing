# Restore deleted files

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="ddc474642f99"><strong>Original:</strong> <a href="restore-deleted-fi.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840488/Restore+deleted+files</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="d755a7008163" data-layout="default"><tbody><tr ac:local-id="5219d8ff0308"><th ac:local-id="84ec584ed2a3"><p local-id="464841975621">Source system</p></th><td ac:local-id="0118a8dfdcfd"><p local-id="1a5b3eab8998">Confluence</p></td></tr><tr ac:local-id="3f42e8c6628f"><th ac:local-id="ac5fab5798d5"><p local-id="afb2b0dc4b0b">Source page ID</p></th><td ac:local-id="dc32274d46cb"><p local-id="25a3b32590e1">109840488</p></td></tr><tr ac:local-id="8e93f3ce90d4"><th ac:local-id="f54bc2a2233b"><p local-id="c7b5491013ba">Space</p></th><td ac:local-id="30be70c051af"><p local-id="c08b42626780">EEKMS</p></td></tr><tr ac:local-id="bae91a7c6f49"><th ac:local-id="c471be6ed0d7"><p local-id="f592113cf7a7">Created</p></th><td ac:local-id="1882f0e343d2"><p local-id="56c63ff5fb5e">2019-03-01T13:16:10.073Z</p></td></tr><tr ac:local-id="f8f4689a1016"><th ac:local-id="c44ffcc51210"><p local-id="77d9b3b5e94f">Created by</p></th><td ac:local-id="bbace4879d95"><p local-id="cf324070bc8b">Anonymous</p></td></tr><tr ac:local-id="2e35602f6b19"><th ac:local-id="c6f5f1188ccf"><p local-id="dc37008bc402">Last updated</p></th><td ac:local-id="a7e3f35c436e"><p local-id="ebb21a7624b8">2025-02-27T07:18:52.791Z</p></td></tr><tr ac:local-id="502080fc0888"><th ac:local-id="edf2a4ced441"><p local-id="631b22cafca9">Last updated by</p></th><td ac:local-id="4b1a0db859c6"><p local-id="5945bb094c9f">Former user (Deleted)</p></td></tr><tr ac:local-id="d2e4abfa96b2"><th ac:local-id="e35b364a53e1"><p local-id="0be0100b04b6">Version</p></th><td ac:local-id="c631a9ad0293"><p local-id="a6a3986bb887">9</p></td></tr><tr ac:local-id="01fc2c1e7a97"><th ac:local-id="e3f75ce01720"><p local-id="2a0a6508a591">Placed under</p></th><td ac:local-id="f1990a1541bf"><p local-id="41a22cf674bb">Engineering</p></td></tr><tr ac:local-id="95d02c5c16ba"><th ac:local-id="5293381bf941"><p local-id="d63f6abdb023">Copied at</p></th><td ac:local-id="2686c12bb274"><p local-id="e064b561a8ef">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="002259896f4c"><th ac:local-id="86831882ec83"><p local-id="6e2fc198c712">Labels</p></th><td ac:local-id="ac970797c183"><p local-id="37b5170db310">user, how-to-article, infrastructure, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="0da8366aaedf"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table ac:local-id="f7901ca5605a" data-layout="full-width"><colgroup><col style="width: 165.0px;"/><col style="width: 453.0px;"/></colgroup><tbody><tr ac:local-id="3766f885c434"><th ac:local-id="301b8f9064f0"><p local-id="7efdd3be34ee">Audience</p></th><td ac:local-id="bf2b08d78606"><p local-id="69e3c941906f"><ac:placeholder ac:local-id="32c0256cd024">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="aca74b019dc4"></p></td></tr><tr ac:local-id="786740d77648"><th ac:local-id="75b1dab94fe5"><p local-id="7c17cf351f26">Document Type</p></th><td ac:local-id="08cfcd14635d"><p local-id="29e69716539b"><ac:placeholder ac:local-id="9fe388ba88a2">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="dbe076a12591"></p></td></tr><tr ac:local-id="98d9c37a0311"><th ac:local-id="d4c1f7da3733"><p local-id="a601a895a95e">Related tool or process</p></th><td ac:local-id="c0191b87b3b3"><p local-id="8bfb37d570ef"><ac:placeholder ac:local-id="2225130106bd">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="486e8da9e5a3"></p></td></tr><tr ac:local-id="51529cf0fd83"><th ac:local-id="f6dfd57ca5fe"><p local-id="c0f17235f443">UDE Function</p></th><td ac:local-id="f8cf71df8254"><p local-id="80b9be5e3b27"><ac:placeholder ac:local-id="37ffd979355f">Which UDE functional area does this relate to? </ac:placeholder></p><p local-id="cba7b34221e2"></p></td></tr><tr ac:local-id="db703924f155"><th ac:local-id="e6d18a254501"><p local-id="1ff27b9cba06">Author</p></th><td ac:local-id="8769b28ca030"><p local-id="c7b1a2542b54"></p></td></tr><tr ac:local-id="4d539bb65fcb"><th ac:local-id="573b29fb9336"><p local-id="64caab281789">Contributors</p></th><td ac:local-id="2cc5e4ab0490"><p local-id="53849616ea7b"></p><p local-id="8bdff0e8844c"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="f7a59dfb2f6b"></p></td></tr><tr ac:local-id="7ed8a253d8bb"><th ac:local-id="3575def4aab4"><p local-id="1cdca0a96d9d">Date updated</p></th><td ac:local-id="f712222a29d0"><p local-id="0f406c45d804"></p><p local-id="4d2f39a6eea0"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="054dc6028db6"></p></td></tr></tbody></table>
