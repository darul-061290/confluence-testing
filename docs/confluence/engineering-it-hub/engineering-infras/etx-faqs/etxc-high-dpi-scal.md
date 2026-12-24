# ETXC High DPI Scaling Override Option Grayed Out

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/215842895/ETXC+High+DPI+Scaling+Override+Option+Grayed+Out</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>215842895</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-06-27T13:40:35.593Z</td></tr><tr><th>Created by</th><td>Nandha Kannan</td></tr><tr><th>Last updated</th><td>2026-06-27T15:01:05.297Z</td></tr><tr><th>Last updated by</th><td>Nandha Kannan</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table data-layout="default" data-table-display-mode="fixed" data-table-width="520"><colgroup><col style="width: 144.0px;"/><col style="width: 204.0px;"/></colgroup><tbody><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>Audience</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p> </p></td></tr><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>Document Type</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p></p></td></tr><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>Related tool or process</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p> </p></td></tr><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>UDE Function</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p></p></td></tr><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>Author</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p><span class="copied-mention">Nandha Kannan</span></p></td></tr><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>Date updated</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p>77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystem67c000d2-256b-43eb-bea0-c72c76d54f90ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampHandy TimestampinlineExtensionPRODUCTIONnativemacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98The last page updateMM/dd/yyyy hh:mm a1782572008885Handy Timestamp67c000d2-256b-43eb-bea0-c72c76d54f9077d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystem67c000d2-256b-43eb-bea0-c72c76d54f90ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampHandy TimestampinlineExtensionPRODUCTIONnativemacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98The last page updateMM/dd/yyyy hh:mm a1782572008885Handy Timestamp67c000d2-256b-43eb-bea0-c72c76d54f90</p></td></tr><tr><td data-highlight-colour="#f0f1f2" valign="top"><p><strong>Date published</strong></p></td><td data-highlight-colour="#ffffff" valign="top"><p>77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystemHandy TimestampinlineExtensionmacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestamp9568725a-1b77-49e0-8fac-b227d983c23enativePRODUCTION19.200000762939453Publishing the pageMM/dd/yyyy hh:mm a1782572030548Handy Timestamp9568725a-1b77-49e0-8fac-b227d983c23e77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestampcom.atlassian.ecosystemHandy TimestampinlineExtensionmacro215842895page1EEKMS109838336ari:cloud:confluence:f13c12e8-ffd3-4914-a413-4c0b4b467b98:workspace/6f04497b-2c51-4f60-b830-ef8605337fe1712020:0e6b4db6-c35a-4e50-965c-47b6be29d56bf13c12e8-ffd3-4914-a413-4c0b4b467b98ari:cloud:ecosystem::extension/77d58a55-29d9-4a5b-ae34-e0dcd3a651b5/fd0291d6-3ad7-4323-8f13-318aa97391c8/static/timestamp9568725a-1b77-49e0-8fac-b227d983c23enativePRODUCTION19.200000762939453Publishing the pageMM/dd/yyyy hh:mm a1782572030548Handy Timestamp9568725a-1b77-49e0-8fac-b227d983c23e</p></td></tr></tbody></table>

- [Issue Summary](#issue-summary)
- [Scope of This Article](#scope-of-this-article)
- [Symptoms](#symptoms)
- [Root Cause](#root-cause)
- [Technical Explanation](#technical-explanation)
- [Resolution Steps](#resolution-steps)
- [Step 1: Locate the ETXC Executable](#step-1-locate-the-etxc-executable)
- [Step 2: Open Compatibility Settings](#step-2-open-compatibility-settings)
- [Step 3: Open All Users Compatibility Settings](#step-3-open-all-users-compatibility-settings)
- [Step 4: Remove Existing DPI Overrides](#step-4-remove-existing-dpi-overrides)
- [Step 5: Verify](#step-5-verify)
- [Validation](#validation)
- [When to Use This KB](#when-to-use-this-kb)
- [When NOT to Use This KB](#when-not-to-use-this-kb)
- [Outcome](#outcome)
- [Key Takeaways](#key-takeaways)
- [Image Reference](#image-reference)
- [Reference](#reference)
- [Related Articles](#related-articles)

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

![image](../../../assets/unavailable-image.svg){ width="610" }![image](../../../assets/unavailable-image.svg){ width="610" }![image](../../../assets/unavailable-image.svg){ width="352" }

---

## Reference

[INC1205714 | Incident | ServiceNow](https://analogdevicesprod.service-now.com/incident.do?sys_id=73e998fc0fed0b5cbc24bcc300d1b21d&sysparm_stack=&sysparm_view=)

---

## Related Articles

ETX Client Launch Failure – “Failed to start ETX client” (Compatibility Setting Scenario) *(source page: ETX Client Launch Failure &ndash; &ldquo;Failed to start ETX client&rdquo; (Compatibility Setting Scenario))*

[ETX FAQs](index.md)
