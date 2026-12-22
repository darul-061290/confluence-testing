# Unable to switch tabs using "Left Alt + Tab" – Updated

## Overview

When a user presses **Left Alt + Tab** inside a VDI session, the keystroke is handled by the local Windows machine instead of the VDI. Window switching therefore happens outside the VDI session, not inside it.

## Cause

The issue is likely caused by the **Alt** key setting in the user's ETX profile, which sends the Alt key to the local machine rather than the remote session.

## Prerequisites

- Access to the ETX client and the affected ETX profile (Windows Mode or Multi Monitor Mode).
- Permission to create and edit profile copies.

## Resolution

### Step 1: Create a copy of the ETX profile

Create a copy of the ETX session profile you normally use (Windows Mode or Multi Monitor Mode). Use the copy for the remaining steps, so the original profile stays unchanged.

### Step 2: Open the profile in Advanced mode

Select **Edit** on the copied profile, then choose **Advance mode**.

### Step 3: Change the Alt setting

1. Go to the **Input** column.
2. Change the **Alt** option to **Both Remote**.
3. Save the profile.

!!! info
    **Settings summary**

    <span id="where"></span><span id="setting"></span><span id="value"></span>

    | Where | Setting | Value |
    | --- | --- | --- |
    | ETX profile list | Copy of the profile (Windows Mode or Multi Monitor Mode) | Created |
    | Profile > Edit | Mode | **Advance mode** |
    | Input column | Alt | **Both Remote** |

## Validation

1. Start a VDI session using the new profile.
2. Open two or more applications inside the VDI.
3. Press **Left Alt + Tab** and confirm that it switches between windows inside the VDI, not on the local Windows machine.

!!! tip
    **Expected outcome:** Left Alt + Tab switches windows inside the VDI session.

## Notes

- Keep the original profile as a fallback in case you need to revert.
- Use the updated profile for every future VDI session where Alt + Tab is required.

## Escalation

If the issue persists, contact [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and include the name of the ETX profile you are using.

<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | Troubleshooting article |
| **Related tool or process** | VDI |
| **UDE Function** | Engineering Infrastructure |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
