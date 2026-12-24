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

    <table ac:local-id="4f59514b5b68" data-layout="default"><tbody><tr ac:local-id="61efbecdc094"><th ac:local-id="dc9b4c5f4f1f"><p local-id="f401d8a2029d">Where</p></th><th ac:local-id="9f273a7bc813"><p local-id="31aebff12a7f">Setting</p></th><th ac:local-id="180d7a8d3556"><p local-id="06f5a1809aa2">Value</p></th></tr><tr ac:local-id="c09297e2c6f0"><td ac:local-id="e45c7a09c255"><p local-id="fbcbf741c801">ETX profile list</p></td><td ac:local-id="06052d45bdb7"><p local-id="2481dddc1f86">Copy of the profile (Windows Mode or Multi Monitor Mode)</p></td><td ac:local-id="4def97cb2a37"><p local-id="d1b2423a139e">Created</p></td></tr><tr ac:local-id="17531135f55a"><td ac:local-id="083f5603522a"><p local-id="cb162ae3ac3c">Profile &gt; Edit</p></td><td ac:local-id="c55c631456e5"><p local-id="9701fa0d9c62">Mode</p></td><td ac:local-id="a3c0dd4023f3"><p local-id="f70fab2e92d5"><strong>Advance mode</strong></p></td></tr><tr ac:local-id="e3407dc9682f"><td ac:local-id="4535ec993b2d"><p local-id="6344a1b86977">Input column</p></td><td ac:local-id="e8c53e80ee6f"><p local-id="e74d3e721c3a">Alt</p></td><td ac:local-id="06ded094bdfa"><p local-id="4af0645ffc95"><strong>Both Remote</strong></p></td></tr></tbody></table>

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

<table ac:local-id="b31a1fd67448" data-layout="default"><tbody><tr ac:local-id="5b111746b5c1"><th ac:local-id="ee3617655875"><p local-id="fecaa6c5523a"><strong>Audience</strong></p></th><td ac:local-id="4579904d0003"><p local-id="bdc8e6ae8d78">User</p></td></tr><tr ac:local-id="a58802f44e94"><th ac:local-id="2fc582aab2f6"><p local-id="340ac4eed86d"><strong>Document Type</strong></p></th><td ac:local-id="4607ca20ffb6"><p local-id="b886ca2db3b9">Troubleshooting article</p></td></tr><tr ac:local-id="fdf167b45bd1"><th ac:local-id="b3325e52bd95"><p local-id="c4676bb315ff"><strong>Related tool or process</strong></p></th><td ac:local-id="a466f91ef1be"><p local-id="12fa766be758">VDI</p></td></tr><tr ac:local-id="52876028465b"><th ac:local-id="d108b091b117"><p local-id="d9f41d239f89"><strong>UDE Function</strong></p></th><td ac:local-id="6e42bcb65a34"><p local-id="9f8662a723d8">Engineering Infrastructure</p></td></tr><tr ac:local-id="5a9805c7c283"><th ac:local-id="019632598fcd"><p local-id="4137dc509947"><strong>Author</strong></p></th><td ac:local-id="066c9a22af0b"><p local-id="3929607029e7">Praveen Futado</p></td></tr><tr ac:local-id="affab0667a60"><th ac:local-id="ca6ef7db6239"><p local-id="154214a120ec"><strong>Owner</strong></p></th><td ac:local-id="286a8d20e644"><p local-id="2feeb2e87bad">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Cause](#cause)
- [Prerequisites](#prerequisites)
- [Resolution](#resolution)
- [Validation](#validation)
- [Notes](#notes)
- [Escalation](#escalation)
