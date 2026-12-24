# VNC Screen Resolution – Updated

## Overview

This article explains how to check and change the screen resolution of a Linux session running over VNC. It covers these scenarios:

- A request to change the screen resolution.
- Only one screen resolution is available in the Linux session.

## Prerequisites

- An active VNC session on a Linux host.
- Access to a terminal inside the VNC session.
- A PuTTY (or equivalent SSH) client, if a new VNC session is required.

## Procedure

### Step 1: Check the current resolution

Run the following command to list the available resolutions:

```
xrandr
```

!!! info
    An asterisk (**\***) marks the current resolution.

noteb49c2370b15epanel\_c1

**Example output (illustrative; your values will differ):**

```
Screen 0: minimum 8 x 8, current 1920 x 1080, maximum 32767 x 32767
VNC-0 connected primary 1920x1080+0+0
   1920x1080     60.00*
   1600x1200     60.00
   1280x1024     60.00
   1024x768      60.00
```

**Example output (illustrative; your values will differ):**

```
Screen 0: minimum 8 x 8, current 1920 x 1080, maximum 32767 x 32767
VNC-0 connected primary 1920x1080+0+0
   1920x1080     60.00*
   1600x1200     60.00
   1280x1024     60.00
   1024x768      60.00
```

### Step 2: Select the required resolution

Choose a resolution from the list by its index number `n`:

```
xrandr -s <n>
# Example
xrandr -s 1
```

### Step 3: Add resolutions if the list is empty or incomplete

If the required resolution is not listed, create a VNC configuration file in your home directory and add the resolutions you need.

```
/home/<userid>/.vnc/config
```

note0da3532755f9panel\_c1

[Add the configuration entries and screenshot from the original article. The original text names the file `.vnc/.config`; please confirm the exact file name for your VNC server before publishing.]

[Add the configuration entries and screenshot from the original article. The original text names the file `.vnc/.config`; please confirm the exact file name for your VNC server before publishing.]

### Step 4: Create a new session

Create a new PuTTY session so that the new resolution settings are applied.

note12031cf203a3panel\_c1

**In PuTTY:**

1. Open PuTTY and enter the VNC server host name in the **Host Name** field.
2. Enter a name for the new session under **Saved Sessions**.
3. Click **Save**, then click **Open** to connect.

**In PuTTY:**

1. Open PuTTY and enter the VNC server host name in the **Host Name** field.
2. Enter a name for the new session under **Saved Sessions**.
3. Click **Save**, then click **Open** to connect.

### Step 5: Log in to the new desktop

After the new session is created, log in to the VNC server and connect to the new desktop.

note2d5343de59a0panel\_c1

**In your VNC viewer:**

1. Enter the VNC server address followed by the new desktop number, for example `servername:2`.
2. Click **Connect** and enter your credentials when prompted.
3. Confirm that the desktop opens at the new resolution.

**In your VNC viewer:**

1. Enter the VNC server address followed by the new desktop number, for example `servername:2`.
2. Click **Connect** and enter your credentials when prompted.
3. Confirm that the desktop opens at the new resolution.

## Validation

1. In the new VNC session, run `xrandr`.
2. Confirm that the required resolution is listed and marked with an asterisk (**\***).

!!! tip
    **Expected outcome:** The VNC session runs at the selected screen resolution.

## Troubleshooting

<span id="symptom"></span><span id="action"></span>

<table ac:local-id="6169251ae873" data-layout="default"><tbody><tr ac:local-id="18889d45dbb8"><th ac:local-id="d9758b10ccde"><p local-id="9cd721503497">Symptom</p></th><th ac:local-id="a701746ac899"><p local-id="8254ad866dd5">Action</p></th></tr><tr ac:local-id="9530fd209ce1"><td ac:local-id="1a183fd8e964"><p local-id="ad23f20afd71">Only one resolution is listed by <code>xrandr</code></p></td><td ac:local-id="971d010bae63"><p local-id="009a4e841f4e">Add the required resolutions as described in Step 3, then create a new session.</p></td></tr><tr ac:local-id="36df4149e610"><td ac:local-id="1a66abbdb627"><p local-id="3dbc2b4d4fa3">The resolution does not change after <code>xrandr -s</code></p></td><td ac:local-id="e50f0ce68c44"><p local-id="e1e55fa08503">Re-run <code>xrandr</code> and confirm the index number, then use a new VNC session.</p></td></tr></tbody></table>

## Escalation

If the issue persists, contact [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and attach the output of `xrandr`.

**Related issues**

[EEHELP-3041](https://jira.analog.com/browse/EEHELP-3041)

<span id="audience"></span><span id="user"></span>

<table ac:local-id="003f6c90d29d" data-layout="default"><tbody><tr ac:local-id="d9f419d212ce"><th ac:local-id="678c066a6153"><p local-id="e721b296ea09"><strong>Audience</strong></p></th><td ac:local-id="04b7e3fd1e21"><p local-id="469a4b69708b">User</p></td></tr><tr ac:local-id="54576b38770e"><th ac:local-id="3734c386b5bf"><p local-id="637e96f82779"><strong>Document Type</strong></p></th><td ac:local-id="6f34bd6f7596"><p local-id="0665eb438ce3">How-to article</p></td></tr><tr ac:local-id="2e5abe3cd1d4"><th ac:local-id="ae05654a800a"><p local-id="62d54cd412cb"><strong>UDE Function</strong></p></th><td ac:local-id="185a363e957e"><p local-id="1784a03e4e28">Engineering Infrastructure</p></td></tr><tr ac:local-id="b8e11dfb43bc"><th ac:local-id="82ee11cf70d8"><p local-id="04be9db62e67"><strong>Author</strong></p></th><td ac:local-id="515eda7d3921"><p local-id="c8383022cde9">Praveen Futado</p></td></tr><tr ac:local-id="d70ff781807e"><th ac:local-id="1202a4615032"><p local-id="36549511d61a"><strong>Owner</strong></p></th><td ac:local-id="5567b08ef2ab"><p local-id="31889f907ed1">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Procedure](#procedure)
- [Validation](#validation)
- [Troubleshooting](#troubleshooting)
- [Escalation](#escalation)
