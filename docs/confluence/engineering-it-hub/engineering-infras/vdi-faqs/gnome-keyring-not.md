# GNOME Keyring Not Unlocking After Linux/LDAP Password Change

## Overview

After a Linux/LDAP password change, the **GNOME Keyring may not unlock**. You can sign in with the new Linux password, but the keyring prompt does not accept it. This happens because the existing keyring is still protected by your *previous* password.

<span id="item"></span><span id="password-it-expects"></span>

<table ac:local-id="4f734fec-1ad1-3715-a54f-6a2cb6c066d6" data-layout="default"><tbody><tr ac:local-id="d5f3a200-e796-387d-a0d1-803a852dc2da"><th ac:local-id="a2d25feb-a1ef-30db-85ec-da5eda83b1d6"><p local-id="981b9533-04e8-3548-8a1b-161f0568ce48">Item</p></th><th ac:local-id="3c27f74e-d246-388d-8f1a-de78c5f5aa78"><p local-id="b985934f-3b26-3aad-809d-49bc2837bebd">Password it expects</p></th></tr><tr ac:local-id="e1da9c6d-d69f-30e6-b941-61a5a0401180"><td ac:local-id="5a0b5027-eb31-3aae-97cd-ed6c73e9d99b"><p local-id="9ca7bb94-45bc-390a-9b29-8193ef938801">Linux/LDAP login</p></td><td ac:local-id="2bb16837-7405-35d6-b36a-ae88904f518e"><p local-id="29238849-5869-333f-90a2-5bd5b7a2d25b">New password</p></td></tr><tr ac:local-id="7d6e1728-254a-3b29-b5b4-4368954c20a5"><td ac:local-id="4caff1e1-6404-3c6e-be29-540cf53a0214"><p local-id="6395dd93-64e6-3fd0-8d10-411458e99829">Existing GNOME Keyring</p></td><td ac:local-id="47b0ee57-3e85-353d-bade-267241f71a65"><p local-id="f4306b07-10f6-3c0b-a9ba-0bc9d0f9948a">Old password</p></td></tr></tbody></table>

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

<table ac:local-id="8c0528a1-9950-3125-af52-775146e8a311" data-layout="default"><tbody><tr ac:local-id="417917c3-206e-35d7-84fd-ad942f398415"><th ac:local-id="52a14bb1-4128-35af-b0ee-5957a425db77"><p local-id="7f5f4f58-1e3a-3cca-bec8-9afc142a9089"><strong>Audience</strong></p></th><td ac:local-id="0203fb39-e9ae-3803-ab1f-a20b138ead2c"><p local-id="472e8b7e-1e7f-3728-afc4-358f63d6fe25">User</p></td></tr><tr ac:local-id="c229c3d9-c335-327d-9159-daedcd768b3c"><th ac:local-id="4438cc53-dcdf-380c-8930-d28caf7775d3"><p local-id="65587163-72a4-330a-8544-88d9ab05f21c"><strong>Document Type</strong></p></th><td ac:local-id="d796dc5f-9252-36d6-8019-ca706f11d7c7"><p local-id="8ab7c9bb-d31e-3261-ab82-d332d1de3aa0">Troubleshooting article</p></td></tr><tr ac:local-id="4f399700-9b6d-3c57-b759-3478eae22def"><th ac:local-id="c4c7d8aa-2413-3227-85cd-7418257a9542"><p local-id="098a6cef-9619-3c4a-9faf-a42090318c7e"><strong>Related tool or process</strong></p></th><td ac:local-id="e36b8873-1204-3702-95c7-d2a0ebd84a7b"><p local-id="550bdf6c-c15b-35d1-b728-acc4418fe17d">GNOME Keyring, VDI, Linux/LDAP password</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Symptoms](#symptoms)
- [When to Use This Article](#when-to-use-this-article)
- [Resolution Steps](#resolution-steps)
- [Validation](#validation)
