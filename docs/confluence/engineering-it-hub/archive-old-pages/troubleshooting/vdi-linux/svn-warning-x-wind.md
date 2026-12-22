# [svn] *WARNING* X Window Display Initialization failure

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011789">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011789</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011789</td></tr><tr><th>Sys ID</th><td>920e872f935a4610f669377efaba1033</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>VDI/Linux</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>VDI/Linux</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-05-30T00:00:00</td></tr><tr><th>Valid to</th><td>2025-05-27T00:00:00</td></tr><tr><th>Author</th><td>Govardhan Mallangi</td></tr><tr><th>Views / uses</th><td>0.0 / 3.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Table of Contents**

1. **Error Message**
2. **Purpose**
3. **Process**
4. **Categorization**

 

**1. Error message**

**When user do cds20 &, got a warning**

**\*WARNING\* X Window Display Initialization failure**

**\*WARNING\* (DISPLAY "<not defined>")**

**![e60e0b2f-Error-Message.png](../../../../assets/337281075/e60e0b2f-Error-Message.png)**

**2. Purpose**

**The purpose of creating the KB Article is to fix the "\*WARNING\* X Window Display Initialization failure" while launching the cadence (cds20&)  on the Linux Terminal****.**

**3. Process**

**This problem may be resolved by setting the correct DISPLAY value**

- - **First, open a new Terminal/Konsole window and execute this command:**

**echo $DISPLAY**

- - **Remember the exact output of that command**
  - **Then back in your original terminal session, run this command:**

**setenv DISPLAY hostname:3**

- - **In my example, the output of the first command was :3 but yours might be :1.0 or :2, etc., and use the exact output of the first command. Now suggest the user give a try with " cds20 & "**

**![a20e0b2f-setenv.png](../../../../assets/337281075/a20e0b2f-setenv.png)**

**4. Categorization**

- **Service: Engineering Development Environment**
- **Configuration Item: VDI/Linux**
