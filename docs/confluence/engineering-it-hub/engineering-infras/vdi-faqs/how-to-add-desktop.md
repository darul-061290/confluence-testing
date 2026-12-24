# How to Add Desktops/Workspaces on the VDI Taskbar – Updated

## Overview

The VDI taskbar normally shows several virtual desktops (workspaces) so you can organize your windows. If the desktops are missing, or you need more of them, you can add or extend them from the KDE **Virtual Desktops** settings.

## Issue

Desktops/workspaces are missing from the VDI taskbar, or you need more desktops than are shown. This does not stop your work, but when you open many windows or terminals it becomes hard to tell them apart.

## Cause

One of the following:

- KDE settings are corrupted.
- The number of desktops is set to zero, or virtual desktops are not enabled.

## Solution

Add or extend the desktops from the KDE settings:

1. Click the **Application Launcher** (Kickoff) on the taskbar.
2. Search for **desktops** and select **Virtual Desktops**.
3. Set the following options:

   - **Number of desktops:** the number of desktops you need, for example `6`.
   - **Number of rows:** how many rows the desktops are arranged in. For example, 6 desktops in 2 rows are arranged as 3 columns by 2 rows.
   - **Desktop names:** rename the desktops if you want.
4. Click **Apply**, then **OK**. The desktops now appear on the taskbar.

!!! tip
    **Expected outcome:** the taskbar shows the number of desktops you set.

!!! info
    If the desktops still do not appear, KDE settings may be corrupted. Rename `~/.kde` and `~/.config` as described in the [RHEL 8 FAQs and Troubleshooting Guide](../how-to-connect-to/rhel-8-faqs-and-tr.md), then log in again. If it persists, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

<span id="audience"></span><span id="user"></span>

<table data-layout="default"><tbody><tr><th><p><strong>Audience</strong></p></th><td><p>User</p></td></tr><tr><th><p><strong>Document Type</strong></p></th><td><p>Troubleshooting article</p></td></tr><tr><th><p><strong>Related tool or process</strong></p></th><td><p>VDI, KDE</p></td></tr><tr><th><p><strong>Author</strong></p></th><td><p>Praveen Futado</p></td></tr><tr><th><p><strong>Owner</strong></p></th><td><p>Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Issue](#issue)
- [Cause](#cause)
- [Solution](#solution)
