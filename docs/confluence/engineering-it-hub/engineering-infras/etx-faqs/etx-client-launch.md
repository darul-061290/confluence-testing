# ETX Client Launch Failure – “Failed to start ETX client” (Compatibility Setting Scenario)

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109953622/ETX+Client+Launch+Failure+Failed+to+start+ETX+client+Compatibility+Setting+Scenario](etx-client-launch.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109953622 |
| Space | EEKMS |
| Created | 2026-05-20T05:41:40.139Z |
| Created by | Nandha Kannan |
| Last updated | 2026-06-28T17:17:08.015Z |
| Last updated by | Nandha Kannan |
| Version | 5 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

## **Issue Summary**

Users may encounter the following error while launching the ETX client:

> **“Failed to start ETX client”**

This error can occur due to multiple reasons, including authentication failures, security tool interference, or local system configuration issues.

---

## **Scope of This Article**

This KB documents **one specific and known cause** of the issue:

> Misconfigured Windows compatibility setting – **“Run this program as an administrator” enabled**

---

## **Symptoms**

- ETX client fails immediately upon launch
- Error message: **“Failed to start ETX client”**
- No browser or SSO login prompt appears
- Issue started after:

  - Display/resolution troubleshooting
  - Compatibility setting changes
- Occurs in environments using:

  - SSO authentication
  - Security tools (e.g., Netskope, proxy)

---

## **Root Cause**

In this scenario, the issue occurs when the compatibility setting:

> **“Run this program as an administrator”**

is enabled for the ETX executable.

This forces the application to always run with **elevated (administrator) privileges**, whereas the ETX client is designed to run under a **standard user context**.

This mismatch prevents proper interaction with authentication and security components, leading to launch failure.

---

## **Technical Explanation**

When the “Run as administrator” option is enabled, Windows stores this configuration in the registry:

`HKCU\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers`

This creates a compatibility flag that enforces elevated execution.

### **Impact of This Setting**

It can disrupt:

1. **SSO authentication flow**
2. **Browser-to-application communication**
3. **Security integrations** (e.g., Netskope, proxy agents)

---

## **Resolution Steps**

### **Step 1: Open Command Prompt**

- Go to **Windows Search**
- Type **Command Prompt**
- Open it (no admin privileges required)

---

### **Step 2: Check Compatibility Entries**

Run: `reg query "HKCU\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers"`

- Review the output for any entry related to the ETX executable path

---

### **Step 3: Remove the ETX Compatibility Entry**

Run: `reg delete "HKCU\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers" /v "C:\Path\to\ETX.exe" /f`

> Replace `C:\Path\to\ETX.exe` with the actual ETX executable path.

---

### **Step 4: Relaunch ETX Client**

- Launch the ETX session again
- Verify that the application starts successfully

---

## **Validation**

After performing the above steps:

- ETX client launches without error
- No administrator prompt is triggered
- SSO/authentication flow works as expected

---

## **When to Use This KB**

Apply this solution **only if**:

- The issue started after changing compatibility/display settings
- The ETX client fails immediately on launch
- No network or authentication errors are observed
- The system uses SSO or secured access mechanisms

---

## **When NOT to Use This KB**

Do **not** use this fix if:

- The issue is related to:

  - Network connectivity
  - VPN or proxy issues
  - SSO login failures (with browser prompt appearing)
  - Security tool blocking (e.g., Netskope policy)

In such cases, follow the respective troubleshooting KBs.

---

## **Outcome**

After removing the compatibility flag:

- The ETX client launches normally
- Application runs under standard user context
- Normal functionality is restored

---

## **Key Takeaways**

- Do not enable **“Run this program as an administrator”** for:

  - Web-based applications
  - SSO-integrated tools
- Compatibility settings may persist in the registry even after temporary changes
- Incorrect compatibility flags can:

  - Prevent application launch
  - Break authentication mechanisms
  - Interfere with security tools

---

## **Image Reference**

*[attachment not copied: Screenshot 2026-05-19 160019 (1).png]* [open the file](../../../assets/109953622/Screenshot%202026-05-19%20160019%20%281%29.png)

*[attachment not copied: Screenshot 2026-05-19 154900 (1).png]* [open the file](../../../assets/109953622/Screenshot%202026-05-19%20154900%20%281%29.png)

---

## **Reference**

[**INC1180750 | Incident | ServiceNow**](#)

---

## **Related articles**

<span id="audience"></span><span id="green-user-red-linux-admin"></span>

| **Audience** |  |
| --- | --- |
| **Document Type** |  |
| **Related Tools** |  |
| **UDE-Function** |  |
| **Author** | Nandha Kannan |
| **Date Published** |  |
| **Date updated** |  |
