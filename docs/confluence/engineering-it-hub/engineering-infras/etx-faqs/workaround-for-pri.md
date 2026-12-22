# Workaround for Print Screen Key Not Working in ETX Linux VDI Sessions

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/471629925/Workaround+for+Print+Screen+Key+Not+Working+in+ETX+Linux+VDI+Sessions](workaround-for-pri.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 471629925 |
| Space | EEKMS |
| Created | 2026-09-07T16:40:24.011Z |
| Created by | Nandha Kannan |
| Last updated | 2026-09-07T16:57:42.942Z |
| Last updated by | Nandha Kannan |
| Version | 4 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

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

| Linux/KDE term | Physical Windows keyboard key | Notes |
| --- | --- | --- |
| `Meta` | `⊞ Windows` key | Often intercepted by the local Windows operating system. Avoid using it in ETX shortcuts. |
| `Print` | `PrtScn` | Often captured locally by Windows screenshot or snipping functions. |
| `Ctrl + Shift + P` | `Ctrl + Shift + P` | Recommended conflict-free alternative for launching Spectacle. |

# Additional notes

- Avoid shortcuts that use the `Windows` key, because Linux treats it as `Meta` and Windows may never pass it through to the remote session.
- If `Ctrl + Shift + P` is already in use in your desktop environment or application stack, choose another unused combination that does not rely on `Print` or `Meta`.
- This workaround changes only the screenshot trigger inside the Linux desktop. It does not change Windows host keyboard behavior.

# Image Reference

*[attachment not copied: Screenshot 2026-09-07 214245.png]* [open the file](../../../assets/471629925/Screenshot%202026-09-07%20214245.png)
