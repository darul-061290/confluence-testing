# ETX Icon Not Visible on Windows Taskbar - Multimonitor Profile

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="etx-icon-not-visib.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/387940388/ETX+Icon+Not+Visible+on+Windows+Taskbar+-+Multimonitor+Profile</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>387940388</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-08-19T17:02:49.543Z</td></tr><tr><th>Created by</th><td>Nandha Kannan</td></tr><tr><th>Last updated</th><td>2026-08-19T17:14:29.990Z</td></tr><tr><th>Last updated by</th><td>Nandha Kannan</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

This article explains why the ETX icon may not appear on the Windows Taskbar when a session is launched with the Multimonitor profile, and how to restore it.

!!! note
    **Issue summary:** In the ETX Multimonitor profile, ETX may launch successfully but show its icon only in the Windows System Tray / Notification Area instead of on the Taskbar.

# Symptoms

- ETX session launches successfully.
- The ETX icon is not displayed on the Windows Taskbar.
- The ETX icon is visible in the System Tray / Notification Area.
- The ETX session continues to function normally.
- The issue occurs when launching a new ETX session with the Multimonitor profile.

# Cause

ETX is configured to display its icon in the Windows Notification Area/System Tray. When **Show Icon in the Notification Area** is enabled, Windows may show the ETX icon in the System Tray rather than on the Taskbar.

!!! info
    **Important:** This behavior is specific to the **ETX Multimonitor profile**. The session itself is not failing; only the icon location is affected.

# Resolution

Follow these steps to make the ETX icon appear on the Windows Taskbar.

1. Start the ETX session using the **Multimonitor profile**.
2. Check the **System Tray / Notification Area** on the Windows Taskbar and locate the **ETX icon**.
3. If the icon is not immediately visible, select the **^** arrow to open the hidden icons area.
4. Right-click the **ETX icon**.
5. Select **View** from the context menu.
6. Locate **Show Icon in the Notification Area**.
7. Disable or uncheck this option.

!!! tip
    **Expected result:** After disabling **Show Icon in the Notification Area**, the ETX icon should no longer appear in the System Tray and should instead appear on the Windows Taskbar.

# Expected Result

<span id="before-resolution"></span><span id="after-resolution"></span>

<table data-layout="default" data-table-width="760"><tbody><tr><th><p>Before Resolution</p></th><th><p>After Resolution</p></th></tr><tr><td><p>ETX icon visible in System Tray</p></td><td><p>ETX icon visible on Taskbar</p></td></tr><tr><td><p>ETX icon missing from Taskbar</p></td><td><p>ETX icon available on Taskbar</p></td></tr><tr><td><p><strong>Show Icon in the Notification Area</strong> enabled</p></td><td><p><strong>Show Icon in the Notification Area</strong> disabled</p></td></tr></tbody></table>

# Troubleshooting

If the ETX icon still does not appear on the Taskbar after disabling **Show Icon in the Notification Area**, try the following:

1. Confirm that the ETX session is still running.
2. Check the System Tray and hidden icons area again.
3. Close and relaunch the ETX session.
4. Verify that the **Multimonitor profile** is being used.
5. If the issue persists, collect ETX client/session details and escalate for further investigation.

# Scope

- **Applicable to:** ETX sessions launched using the **Multimonitor profile**.
- **Issue type:** ETX UI / Windows Taskbar icon visibility.
- **Impact:** The ETX session remains operational, but the ETX application icon may not be readily accessible from the Windows Taskbar.

note540d2d7271cb

**Quick resolution:** System Tray → Right-click ETX icon → View → Disable **Show Icon in the Notification Area** → Verify ETX icon on Taskbar.

wide760

**Quick resolution:** System Tray → Right-click ETX icon → View → Disable **Show Icon in the Notification Area** → Verify ETX icon on Taskbar.

# Image Reference

![Screenshot 2026-08-19 214218.png](../../../assets/387940388/Screenshot%202026-08-19%20214218.png)

# Ticket Reference

[INC1270932 | Incident | ServiceNow](https://analogdevicesprod.service-now.com/incident.do?sys_id=23a4a3adcf7e0f50792eb2e34d851c7b&sysparm_view=&sysparm_record_target=task&sysparm_record_row=15&sysparm_record_list=assignment_groupDYNAMICd6435e965f510100a9ad2572f2b47744%5Eactive%3Dtrue%5Esys_class_name%21%3Dsc_req_item%5Estate%3D2%5Eassigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe%5Eopened_atDATEPARTAugust%40javascript%3Ags.datePart%28%27month%27%2C%27aug%27%2C%27EE%27%29%5Eopened_atDATEPART2026%40javascript%3Ags.datePart%28%27year%27%2C%272026%27%2C%27EE%27%29%5EORDERBYopened_at&sysparm_record_rows=16)
