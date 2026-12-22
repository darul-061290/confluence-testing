# Workaround for Print Screen Key Not Working in ETX Linux VDI Sessions

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="workaround-for-pri.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/471629925/Workaround+for+Print+Screen+Key+Not+Working+in+ETX+Linux+VDI+Sessions</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>471629925</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-09-07T16:40:24.011Z</td></tr><tr><th>Created by</th><td>Nandha Kannan</td></tr><tr><th>Last updated</th><td>2026-09-07T16:57:42.942Z</td></tr><tr><th>Last updated by</th><td>Nandha Kannan</td></tr><tr><th>Version</th><td>4</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Issue / Summary:**  
If `Print Screen` or `Win + Print Screen` does not work inside an Exceed TurboX (ETX) Linux VDI session, the most reliable workaround is to assign a new keyboard shortcut to KDE Spectacle using a key combination that is not intercepted by the local Windows machine.

!!! info
    **Applies to:** ETX remote desktop sessions running Linux desktops such as RHEL with KDE Plasma, accessed from a Windows client.

!!! note
    **Why this happens:** The local Windows operating system, keyboard driver, or ETX client may capture `PrtScn` and `Windows`/`Meta` key events before they reach the remote Linux session.

# Symptoms

- Pressing `PrtScn` does nothing inside the remote Linux desktop.
- Pressing `Win + PrtScn` triggers a local Windows screenshot action instead of a Linux screenshot.
- KDE Spectacle does not open when using the usual screenshot keys.

# Resolution

Create a custom shortcut for Spectacle, such as `Ctrl + Shift + P`, and use that shortcut instead of `Print Screen`-based combinations.

## Configure a custom screenshot shortcut

1. Inside the Linux VDI session, open **System Settings**.
2. Use the search bar and search for **shortcuts**.
3. Select **Shortcuts** from the sidebar.
4. In the Shortcuts search field, type **capt** or **capture**.
5. Under **Applications**, select **Spectacle**.
6. Expand **Capture Entire Desktop** or the capture action you want to change.
7. Disable the default shortcut, such as `Shift+Print` or `Meta+Print`.
8. Click **Add custom shortcut**.
9. Press the new key combination you want to use. Recommended: `Ctrl + Shift + P`.
10. Click **Apply** to save the change.

!!! tip
    **Recommended shortcut:** `Ctrl + Shift + P` is typically a safe alternative because it avoids both the `Print` key and the `Windows`/`Meta` key.

## Verify the workaround

1. Click inside the ETX session window so the remote desktop has focus.
2. Press `Ctrl + Shift + P`.
3. Confirm that the **Spectacle** screenshot window opens.
4. Save the screenshot to a directory of your choice or copy it to the clipboard.

# Key mapping reference

<span id="linux-kde-term"></span><span id="physical-windows-keyboard-key"></span><span id="notes"></span>

<table data-layout="default" data-table-width="760"><tbody><tr><th><p>Linux/KDE term</p></th><th><p>Physical Windows keyboard key</p></th><th><p>Notes</p></th></tr><tr><td><p><code>Meta</code></p></td><td><p><code>⊞ Windows</code> key</p></td><td><p>Often intercepted by the local Windows operating system. Avoid using it in ETX shortcuts.</p></td></tr><tr><td><p><code>Print</code></p></td><td><p><code>PrtScn</code></p></td><td><p>Often captured locally by Windows screenshot or snipping functions.</p></td></tr><tr><td><p><code>Ctrl + Shift + P</code></p></td><td><p><code>Ctrl + Shift + P</code></p></td><td><p>Recommended conflict-free alternative for launching Spectacle.</p></td></tr></tbody></table>

# Additional notes

- Avoid shortcuts that use the `Windows` key, because Linux treats it as `Meta` and Windows may never pass it through to the remote session.
- If `Ctrl + Shift + P` is already in use in your desktop environment or application stack, choose another unused combination that does not rely on `Print` or `Meta`.
- This workaround changes only the screenshot trigger inside the Linux desktop. It does not change Windows host keyboard behavior.

# Image Reference

![Screenshot 2026-09-07 214245.png](../../../assets/471629925/Screenshot%202026-09-07%20214245.png)
