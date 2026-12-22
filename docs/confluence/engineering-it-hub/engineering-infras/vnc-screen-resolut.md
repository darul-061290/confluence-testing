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

| Symptom | Action |
| --- | --- |
| Only one resolution is listed by `xrandr` | Add the required resolutions as described in Step 3, then create a new session. |
| The resolution does not change after `xrandr -s` | Re-run `xrandr` and confirm the index number, then use a new VNC session. |

## Escalation

If the issue persists, contact [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and attach the output of `xrandr`.

**Related issues**

[EEHELP-3041](https://jira.analog.com/browse/EEHELP-3041)

<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | How-to article |
| **UDE Function** | Engineering Infrastructure |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
