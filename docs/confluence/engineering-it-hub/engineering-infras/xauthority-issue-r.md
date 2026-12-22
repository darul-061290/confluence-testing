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

| Check | Command | Expected result |
| --- | --- | --- |
| Display is set | `echo $DISPLAY` | A value such as `:10.0` or `localhost:10.0` |
| Home directory is writable | `ls -ld ~` | Owned by you, with write permission |
| Correct user | `whoami` | Your own user ID |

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

| Symptom | Likely cause | Action |
| --- | --- | --- |
| `xauth: file ... does not exist` | File was missing | Complete Steps 2 to 4 |
| `xauth: unable to generate an authority file name` | `$HOME` or `$DISPLAY` not set | Check `echo $HOME $DISPLAY` |
| `Can't open display` | `$DISPLAY` not set or wrong | Reconnect the session |
| `X11 connection rejected because of wrong authentication` | Stale cookie | Run `rm ~/.Xauthority`, then repeat Steps 2 to 5 |
| `xauth list` is empty after Step 4 | X server refused the request | Log out, log back in, and repeat the steps |
| Works in the shell but not over SSH | X forwarding is off | Connect with `ssh -X` or `ssh -Y` |
| Still fails | Disk quota or home directory problem | Check `quota -s` or `df -h ~` |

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

Yes. The file is recreated at the next login or by `xauth generate`.

The file holds an authentication cookie, so only the owner should be able to read or write it.

Usually not. If it is unset, applications default to `~/.Xauthority`. Set it only if it points to the wrong file.

No. Running applications are unaffected.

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

|  |  |
| --- | --- |
| **Category** | Linux | GUI | X11 Authentication |
| **Severity** | Medium (GUI applications unavailable) |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
