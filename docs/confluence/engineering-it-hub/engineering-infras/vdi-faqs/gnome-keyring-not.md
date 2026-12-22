# GNOME Keyring Not Unlocking After Linux/LDAP Password Change

## Overview

After a Linux/LDAP password change, the **GNOME Keyring may not unlock**. You can sign in with the new Linux password, but the keyring prompt does not accept it. This happens because the existing keyring is still protected by your *previous* password.

<span id="item"></span><span id="password-it-expects"></span>

| Item | Password it expects |
| --- | --- |
| Linux/LDAP login | New password |
| Existing GNOME Keyring | Old password |

Because the two no longer match, authentication succeeds but the keyring unlock fails. The fix is to move the old keyring aside so GNOME Keyring creates a new one protected by your current Linux password.

## Symptoms

- The issue starts after a Linux/LDAP password change.
- You can sign in with the new Linux password.
- GNOME Keyring does not unlock automatically and prompts for a password.
- The keyring does not accept your current Linux password.
- `gnome-keyring-daemon` may report an error about the keyring control socket:

```
gnome-keyring-daemon[1287572]: couldn't access control socket:
/run/user/59625/keyring/control: No such file or directory
```

The session D-Bus logs may also show:

```
Activating service name='org.gnome.keyring.SystemPrompter'
Successfully activated service 'org.gnome.keyring.SystemPrompter'
```

## When to Use This Article

!!! tip
    **Use this article if** the problem began after a Linux/LDAP password change, you can sign in with the new password, and GNOME Keyring does not unlock, does not accept your current password, or keeps prompting.

!!! note
    **Do not use this article if** you cannot sign in to Linux, the new password itself does not work, SSSD authentication or LDAP connectivity is failing, the account has expired, the LDAP configuration is wrong, or you have a general KDE/desktop login failure. For those, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

## Resolution Steps

noted25f4300-7b27-329b-820d-12301944a456panel\_c1

Back up the old keyring files instead of deleting them. Credentials stored in the old keyring will not be available in the new one, so you may need to re-enter saved passwords in applications afterwards.

Back up the old keyring files instead of deleting them. Credentials stored in the old keyring will not be available in the new one, so you may need to re-enter saved passwords in applications afterwards.

### Step 1: Check the existing keyring files

```
ls -la ~/.local/share/keyrings/
```

### Step 2: Back up the existing keyring files

Create a backup folder and move the keyring files into it:

```
mkdir -p ~/keyring-backup
mv ~/.local/share/keyrings/* ~/keyring-backup/
```

This keeps the old files in case you need them later.

### Step 3: Reinitialize the GNOME Keyring

1. Allow GNOME Keyring to create a new keyring. You should get a prompt asking for the keyring password.
2. Enter your **current Linux password**.
3. Confirm that the keyring directory now contains the new keyring files:

```
default
Default_keyring.keyring
```

## Validation

- You can sign in with your current Linux password.
- GNOME Keyring accepts your current Linux password and no longer prompts repeatedly.
- `default` and `Default_keyring.keyring` exist in `~/.local/share/keyrings/`.
- The affected keyring functionality is restored.
<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | Troubleshooting article |
| **Related tool or process** | GNOME Keyring, VDI, Linux/LDAP password |

**On this page**
