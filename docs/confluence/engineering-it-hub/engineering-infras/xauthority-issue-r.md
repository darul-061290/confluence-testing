# Xauthority Issue Resolution – GUI Application Access (X11 / Allegro) – Updated

## Overview

GUI applications such as Allegro fail to start with the following error:

```
BadAccess (attempt to access private resource denied)
```

The issue affects both local and remote sessions (VDI or X11 forwarding). The user can log in and use the shell, but no graphical application opens.

## Symptoms

- GUI applications fail to launch.
- X11-related errors are displayed.
- The user can log in, but GUI applications do not open.
- The issue may appear after a system reboot, a session disconnect or reconnect, or a permission change.

## Root Cause

X11 uses a cookie stored in `~/.Xauthority` to authorize connections to the X server. GUI applications fail when:

- the `.Xauthority` file is missing or corrupted,
- the file has incorrect ownership or permissions, or
- the `XAUTHORITY` environment variable is unset or points to the wrong file.

## Prerequisites

<span id="check"></span><span id="command"></span><span id="expected-result"></span>

<table ac:local-id="9bd12e27d366" data-layout="default"><tbody><tr ac:local-id="07060476e075"><th ac:local-id="2c2aed1165a2"><p local-id="52d4d95a3b63">Check</p></th><th ac:local-id="87919ab18fec"><p local-id="47f2bc3daf66">Command</p></th><th ac:local-id="c663e2e5727d"><p local-id="01ea259ab8c9">Expected result</p></th></tr><tr ac:local-id="7482de1f7259"><td ac:local-id="98816c734137"><p local-id="2fd54a183490">Display is set</p></td><td ac:local-id="6eba843b3bea"><p local-id="6934f312f9a2"><code>echo $DISPLAY</code></p></td><td ac:local-id="f443e3ec8770"><p local-id="d70f513e2330">A value such as <code>:10.0</code> or <code>localhost:10.0</code></p></td></tr><tr ac:local-id="898cd035cef2"><td ac:local-id="c3866109b046"><p local-id="a3a048c04530">Home directory is writable</p></td><td ac:local-id="d832cb48b224"><p local-id="74d776daef9f"><code>ls -ld ~</code></p></td><td ac:local-id="cc1b8c8e031d"><p local-id="f93564cde05c">Owned by you, with write permission</p></td></tr><tr ac:local-id="134356f2fa64"><td ac:local-id="1d50b01847ec"><p local-id="5c8e31974e55">Correct user</p></td><td ac:local-id="19325b0f1f24"><p local-id="1d85e0980535"><code>whoami</code></p></td><td ac:local-id="dda29610e4d0"><p local-id="f65e97d7cf46">Your own user ID</p></td></tr></tbody></table>

!!! info
    If `$DISPLAY` is empty, stop here and reconnect your session before continuing.

## Resolution

### Step 1: Verify the XAUTHORITY variable

```
echo $XAUTHORITY
```

Expected: `/home/<username>/.Xauthority` (equivalent to `~/.Xauthority`). An empty value is acceptable, because applications default to `~/.Xauthority`. If it points anywhere else, reset it:

```
setenv XAUTHORITY ~/.Xauthority      # tcsh
export XAUTHORITY=~/.Xauthority      # bash
```

### Step 2: Create the .Xauthority file if it is missing

```
ls -l ~/.Xauthority
touch ~/.Xauthority
```

### Step 3: Set the correct permissions

```
chmod 600 ~/.Xauthority
```

Expected: `-rw------- 1 <username> <group> ... .Xauthority`

### Step 4: Generate a new authentication cookie

```
xauth generate $DISPLAY . trusted
```

### Step 5: Verify the cookie entry

```
xauth list
```

Confirm that an entry for the current display (`$DISPLAY`) is listed, for example:

```
hostname/unix:10  MIT-MAGIC-COOKIE-1  <hex string>
```

## Validation

1. Run `echo $XAUTHORITY`. It should return the path to `~/.Xauthority`, or be empty if the default is used.
2. Launch a test application, such as `xclock` or `xterm`.
3. Launch the intended application (for example, Allegro) and confirm that it opens without errors.

!!! tip
    **Expected outcome:** XAUTHORITY is correct, a valid `.Xauthority` file is present, X11 authentication is restored, and GUI applications function as expected.

## Troubleshooting

<span id="symptom"></span><span id="likely-cause"></span><span id="action"></span>

<table ac:local-id="ec4d371b9d8f" data-layout="default"><tbody><tr ac:local-id="72ab661fb8ac"><th ac:local-id="d251624cd60c"><p local-id="0f060f39580d">Symptom</p></th><th ac:local-id="6cb811f11d90"><p local-id="b459e7ecc5a8">Likely cause</p></th><th ac:local-id="37c0d9c83703"><p local-id="aa3306adcc30">Action</p></th></tr><tr ac:local-id="15166c87bb22"><td ac:local-id="7bd641ffd962"><p local-id="1b93102d4884"><code>xauth: file ... does not exist</code></p></td><td ac:local-id="6e47ae122f33"><p local-id="da91d6ea8055">File was missing</p></td><td ac:local-id="cec765981813"><p local-id="e3d7f22d084e">Complete Steps 2 to 4</p></td></tr><tr ac:local-id="826426671172"><td ac:local-id="3d3a0b2d2f62"><p local-id="de88b9644103"><code>xauth: unable to generate an authority file name</code></p></td><td ac:local-id="6a89c5ada0ef"><p local-id="533474db98d6"><code>$HOME</code> or <code>$DISPLAY</code> not set</p></td><td ac:local-id="77a574be4e03"><p local-id="6fe6a3166b1d">Check <code>echo $HOME $DISPLAY</code></p></td></tr><tr ac:local-id="207442893a23"><td ac:local-id="e5257653f78c"><p local-id="c03c008d89fa"><code>Can't open display</code></p></td><td ac:local-id="6d96edb0f54b"><p local-id="8172ddf43c28"><code>$DISPLAY</code> not set or wrong</p></td><td ac:local-id="b630d8b90ce5"><p local-id="4197c2924e37">Reconnect the session</p></td></tr><tr ac:local-id="18c3530075c3"><td ac:local-id="ccc8da800b2f"><p local-id="8994b18f8495"><code>X11 connection rejected because of wrong authentication</code></p></td><td ac:local-id="9a3adb80e49e"><p local-id="82245c658cce">Stale cookie</p></td><td ac:local-id="b3a352c42406"><p local-id="635e17fa7c11">Run <code>rm ~/.Xauthority</code>, then repeat Steps 2 to 5</p></td></tr><tr ac:local-id="4f69c4f0955b"><td ac:local-id="0fbfa42863a4"><p local-id="4424b31e7955"><code>xauth list</code> is empty after Step 4</p></td><td ac:local-id="3a6266835a97"><p local-id="08fa5926c5d6">X server refused the request</p></td><td ac:local-id="6a8d7d473963"><p local-id="2d02afff7392">Log out, log back in, and repeat the steps</p></td></tr><tr ac:local-id="025926786a59"><td ac:local-id="e2eef2a9d8e3"><p local-id="22208ae1b80a">Works in the shell but not over SSH</p></td><td ac:local-id="f12d9717e9c0"><p local-id="a13c88ce2092">X forwarding is off</p></td><td ac:local-id="c38e960930a6"><p local-id="e8e42f058639">Connect with <code>ssh -X</code> or <code>ssh -Y</code></p></td></tr><tr ac:local-id="23c1feab27a7"><td ac:local-id="01e73d71b1b8"><p local-id="3f28c6942d1b">Still fails</p></td><td ac:local-id="0b8d00b2e286"><p local-id="d3f22181e480">Disk quota or home directory problem</p></td><td ac:local-id="cb6e15011124"><p local-id="7441d71af691">Check <code>quota -s</code> or <code>df -h ~</code></p></td></tr></tbody></table>

## Impact Analysis

- Applications that are already running continue to work, because X11 authentication is validated only when an application connects.
- Newly launched applications use the updated authentication cookie.
- No interruption to active sessions is expected under normal conditions.
- In rare cases, applications that reconnect to the X server may need to re-authenticate.
- Remote or forwarded X11 sessions may require a re-login if cookie inconsistencies occur.

## Applicability

- Linux systems using X11 (not Wayland)
- tcsh and bash environments
- Remote sessions (SSH with X forwarding, VDI)
- GUI-based tools such as Allegro and similar applications

## FAQ

<details class="confluence-expand"><summary>Is it safe to delete ~/.Xauthority?</summary><p local-id="df32a2858087">Yes. The file is recreated at the next login or by <code>xauth generate</code>.</p></details>

<details class="confluence-expand"><summary>Why must the permissions be 600?</summary><p local-id="0fffbfb9912a">The file holds an authentication cookie, so only the owner should be able to read or write it.</p></details>

<details class="confluence-expand"><summary>Do I need to set XAUTHORITY at all?</summary><p local-id="7b92b8755fbd">Usually not. If it is unset, applications default to <code>~/.Xauthority</code>. Set it only if it points to the wrong file.</p></details>

<details class="confluence-expand"><summary>Will this close my running applications?</summary><p local-id="53a7539232e2">No. Running applications are unaffected.</p></details>

## Escalation

If the issue persists, contact [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and attach the output of:

```
echo $DISPLAY
echo $XAUTHORITY
ls -l ~/.Xauthority
xauth list
```

## Notes

- Ensure the `$DISPLAY` variable is set correctly before running any `xauth` command.
<span id="category"></span><span id="linux-gui-x11-authentication"></span>

<table ac:local-id="00af91050525" data-layout="default"><tbody><tr ac:local-id="86a02fb17616"><th ac:local-id="4b6f1845fb00"><p local-id="6c1104397bf2"><strong>Category</strong></p></th><td ac:local-id="cc1207fba411"><p local-id="626357cae1e6">Linux | GUI | X11 Authentication</p></td></tr><tr ac:local-id="429a54d6d836"><th ac:local-id="3e43e1a04f66"><p local-id="3bf31b8763d6"><strong>Severity</strong></p></th><td ac:local-id="feb1e65815c7"><p local-id="fa5fc70b6b90">Medium (GUI applications unavailable)</p></td></tr><tr ac:local-id="ec75cb4c93e3"><th ac:local-id="c60c616e682f"><p local-id="2e553c8357db"><strong>Author</strong></p></th><td ac:local-id="5e36f2f8bc76"><p local-id="164ebd6d2173">Praveen Futado</p></td></tr><tr ac:local-id="791dae051a62"><th ac:local-id="607c21f5bf77"><p local-id="e2a659564d75"><strong>Owner</strong></p></th><td ac:local-id="44eafa30f4b4"><p local-id="003db91b6f40">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Symptoms](#symptoms)
- [Root Cause](#root-cause)
- [Prerequisites](#prerequisites)
- [Resolution](#resolution)
- [Validation](#validation)
- [Troubleshooting](#troubleshooting)
- [Impact Analysis](#impact-analysis)
- [Applicability](#applicability)
- [FAQ](#faq)
- [Escalation](#escalation)
- [Notes](#notes)
