# ETX Client Launch Failure – “Failed to start ETX client” (Compatibility Setting Scenario)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109953622/ETX+Client+Launch+Failure+Failed+to+start+ETX+client+Compatibility+Setting+Scenario</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109953622</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-05-20T05:41:40.139Z</td></tr><tr><th>Created by</th><td>Nandha Kannan</td></tr><tr><th>Last updated</th><td>2026-06-28T17:17:08.015Z</td></tr><tr><th>Last updated by</th><td>Nandha Kannan</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

![Screenshot 2026-05-19 160019 (1).png](../../../assets/109953622/Screenshot%202026-05-19%20160019%20%281%29.png)

![Screenshot 2026-05-19 154900 (1).png](../../../assets/109953622/Screenshot%202026-05-19%20154900%20%281%29.png)

---

## **Reference**

[**INC1180750 | Incident | ServiceNow**](#)

---

## **Related articles**

<span id="audience"></span><span id="green-user-red-linux-admin"></span>

<table data-layout="default"><tbody><tr><th><p><strong>Audience</strong></p></th><th><p></p></th></tr><tr><td data-highlight-colour="#f4f5f7"><p><strong>Document Type</strong></p></td><td data-highlight-colour="#f4f5f7"><p></p></td></tr><tr><td data-highlight-colour="#f4f5f7"><p><strong>Related Tools</strong></p></td><td data-highlight-colour="#f4f5f7"><p></p></td></tr><tr><td data-highlight-colour="#f4f5f7"><p><strong>UDE-Function</strong></p></td><td data-highlight-colour="#f4f5f7"><p></p></td></tr><tr><td data-highlight-colour="#f4f5f7"><p><strong>Author</strong></p></td><td data-highlight-colour="#f4f5f7"><p><span class="copied-mention">Nandha Kannan</span></p></td></tr><tr><td data-highlight-colour="#f4f5f7"><p><strong>Date Published</strong></p></td><td data-highlight-colour="#f4f5f7"><p></p></td></tr><tr><td data-highlight-colour="#f4f5f7"><p><strong>Date updated</strong></p></td><td data-highlight-colour="#f4f5f7"><p></p></td></tr></tbody></table>

- [Issue Summary](#issue-summary)
- [Scope of This Article](#scope-of-this-article)
- [Symptoms](#symptoms)
- [Root Cause](#root-cause)
- [Technical Explanation](#technical-explanation)
- [Impact of This Setting](#impact-of-this-setting)
- [Resolution Steps](#resolution-steps)
- [Step 1: Open Command Prompt](#step-1-open-command-prompt)
- [Step 2: Check Compatibility Entries](#step-2-check-compatibility-entries)
- [Step 3: Remove the ETX Compatibility Entry](#step-3-remove-the-etx-compatibility-entry)
- [Step 4: Relaunch ETX Client](#step-4-relaunch-etx-client)
- [Validation](#validation)
- [When to Use This KB](#when-to-use-this-kb)
- [When NOT to Use This KB](#when-not-to-use-this-kb)
- [Outcome](#outcome)
- [Key Takeaways](#key-takeaways)
- [Image Reference](#image-reference)
- [Reference](#reference)
- [Related articles](#related-articles)
