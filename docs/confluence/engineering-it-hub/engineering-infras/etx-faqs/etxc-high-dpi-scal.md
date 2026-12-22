# ETXC High DPI Scaling Override Option Grayed Out

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/215842895/ETXC+High+DPI+Scaling+Override+Option+Grayed+Out](etxc-high-dpi-scal.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 215842895 |
| Space | EEKMS |
| Created | 2026-06-27T13:40:35.593Z |
| Created by | Nandha Kannan |
| Last updated | 2026-06-27T15:01:05.297Z |
| Last updated by | Nandha Kannan |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

---

## Issue Summary

Users may find that the **"Override high DPI scaling behavior"** option is disabled (grayed out) when attempting to modify ETXC display compatibility settings.

This prevents changes to DPI scaling behavior, making it difficult to troubleshoot display scaling issues on high-resolution monitors.

---

## Scope of This Article

This KB documents a specific Windows compatibility configuration issue where the **High DPI Scaling Override** option becomes unavailable because DPI compatibility settings were previously configured using the **"Change settings for all users"** option.

---

## Symptoms

Users may observe one or more of the following:

- **"Override high DPI scaling behavior"** is grayed out.
- DPI scaling options cannot be modified.
- Users cannot select:

  - **Application**
  - **System**
  - **System (Enhanced)**
- ETXC appears blurry or improperly scaled on high-resolution displays.
- Compatibility settings appear locked or unavailable.

---

## Root Cause

The issue occurs when High DPI compatibility settings have been configured using:

**Properties → Compatibility → Change settings for all users**

Instead of the standard user-level compatibility settings.

When DPI settings are configured at the **All Users** level, Windows stores the compatibility configuration separately and disables the corresponding controls in the normal Compatibility tab. As a result, the **"Override high DPI scaling behavior"** option appears grayed out.

---

<span id="audience"></span><span id="green-user-red-linux-admin"></span>

|  |  |
| --- | --- |
| **Audience** |  |
| **Document Type** |  |
| **Related tool or process** |  |
| **UDE Function** |  |
| **Author** | Nandha Kannan |
| **Date updated** | 77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystem67c000d2-256b-43eb-bea0-c72c76d54f90ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampHandy TimestampinlineExtensionPRODUCTIONnativemacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98The last page updateMM/dd/yyyy hh:mm a1782572008885Handy Timestamp67c000d2-256b-43eb-bea0-c72c76d54f9077d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystem67c000d2-256b-43eb-bea0-c72c76d54f90ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampHandy TimestampinlineExtensionPRODUCTIONnativemacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98The last page updateMM/dd/yyyy hh:mm a1782572008885Handy Timestamp67c000d2-256b-43eb-bea0-c72c76d54f90 |
| **Date published** | 77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystemHandy TimestampinlineExtensionmacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestamp9568725a-1b77-49e0-8fac-b227d983c23enativePRODUCTION19.200000762939453Publishing the pageMM/dd/yyyy hh:mm a1782572030548Handy Timestamp9568725a-1b77-49e0-8fac-b227d983c23e77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystemHandy TimestampinlineExtensionmacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestamp9568725a-1b77-49e0-8fac-b227d983c23enativePRODUCTION19.200000762939453Publishing the pageMM/dd/yyyy hh:mm a1782572030548Handy Timestamp9568725a-1b77-49e0-8fac-b227d983c23e |

## Technical Explanation

Windows maintains compatibility settings at both the user and system ("All Users") levels.

When compatibility options are configured through **Change settings for all users**, Windows prioritizes these settings over user-level compatibility options. Consequently, the DPI scaling controls displayed under the standard Compatibility tab become read-only.

This behavior is by design and is intended to ensure consistency for all users of the application.

---

## Resolution Steps

### Step 1: Locate the ETXC Executable

Navigate to the ETXC executable location.

```
C:\Users\<username>\.etxc-webcache\etxc-<version>-windows-x64.zip-cache\etxc
```

---

### Step 2: Open Compatibility Settings

Right-click the ETXC executable.

Select:

```
Properties
```

Open the:

```
Compatibility
```

tab.

---

### Step 3: Open All Users Compatibility Settings

Click:

```
Change settings for all users
```

Then select:

```
Change high DPI settings
```

---

### Step 4: Remove Existing DPI Overrides

Clear the following options if enabled:

```
Use this setting to fix scaling problems for this program
```

and

```
Override high DPI scaling behavior
```

Click:

```
Apply
OK
```

Close all Properties windows.

---

### Step 5: Verify

Reopen:

```
Properties → Compatibility → Change high DPI settings
```

Confirm that the DPI settings are now editable.

---

## Validation

After completing the above steps, verify that:

- "Override high DPI scaling behavior" is no longer grayed out.
- DPI scaling options are editable.
- Users can select:

  - Application
  - System
  - System (Enhanced)
- ETXC launches normally.
- Display scaling behaves as expected.

---

## When to Use This KB

Use this KB if:

- The High DPI Scaling Override option is grayed out.
- Users cannot modify DPI scaling behavior.
- ETXC display scaling appears incorrect.
- Compatibility settings were previously modified for troubleshooting.

---

## When NOT to Use This KB

Do not use this KB if:

- ETXC fails to launch.
- The issue is related to SSO authentication.
- The issue is caused by Windows display resolution settings.
- The problem is related to graphics drivers or GPU configuration.
- Group Policy is enforcing Windows compatibility settings.

In these scenarios, refer to the corresponding troubleshooting KB.

---

## Outcome

After clearing the All Users compatibility settings:

- High DPI settings become editable.
- Users can configure DPI scaling as required.
- ETXC display scaling can be adjusted normally.
- Standard Windows compatibility functionality is restored.

---

## Key Takeaways

- Configuring DPI settings under **"Change settings for all users"** can lock the standard DPI compatibility controls.
- Clearing the All Users configuration restores user-level control.
- No operating system restart is required.
- The change only affects ETXC compatibility settings.
- Existing ETXC sessions are not impacted.

---

## Image Reference

![]()![]()![]()

---

## Reference

[INC1205714 | Incident | ServiceNow](https://analogdevicesprod.service-now.com/incident.do?sys_id=73e998fc0fed0b5cbc24bcc300d1b21d&sysparm_stack=&sysparm_view=)

---

## Related Articles

ETX Client Launch Failure – “Failed to start ETX client” (Compatibility Setting Scenario) *(source page: ETX Client Launch Failure &ndash; &ldquo;Failed to start ETX client&rdquo; (Compatibility Setting Scenario))*

[ETX FAQs](index.md)
