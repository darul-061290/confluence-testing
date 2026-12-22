# [svn] TLS / SSL Troubleshooting Guide 2021

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011346">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011346</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011346</td></tr><tr><th>Sys ID</th><td>db4fa40393f59e14f669377efaba1042</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS TOOLS</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-15T00:00:00</td></tr><tr><th>Author</th><td>Sajan Varier</td></tr><tr><th>Views / uses</th><td>0.0 / 19.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS TOOLS, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## TLS / SSL Troubleshooting Guide 2021

## Purpose:

Troubleshooting SSL issues after replacing certificates for the engineering subdomains

## **Support Escalation Path**

L1: For Windows OS, follow troubleshooting guide below, for Linux VDI's assign to Eng IS Escalation: Engineering and User Services SME

## Troubleshooting Guide

(Extracted from https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=103942178 )

### 

### Windows

- Users seeing certificate warnings in Firefox when accessing an internal URL

In the users' Firefox browser, enter 'about:config' (click on Accept the risk and continue).

Enter 'enterprise' in the search bar', you should see '**security.enterprise\_roots.enabled**' set to true.

If it is set to false, it means Firefox does not trust the OS' trust store.

Contact the Desktop Team, and report "user's firefox client needs to trust Analog CA".

- Users seeing certificate warnings in Chrome when accessing an internal URL

Chrome should trust OS' trust store without additional settings. If users are seeing cert errors in Chrome, follow the same troubleshooting steps as 'IE/Edge' below.

- Users seeing certificate warnings in IE/Edge when accessing an internal URL

For any domain joined ADI laptops in the network, this should not happen. If it does, open up a command prompt (cmd) window, run '**certutil -dump**'. Make sure you see "**Analog SHA2 Enterprise Certificate Authority**" in the results. If not, contact the Analog CA Team/Desktop Team, and report "user's laptop is not loading Analog CA to the Windows trust store".

![174fec03-Pasted-image.png](../../../../assets/337281246/174fec03-Pasted-image.png)

![174fec03-Pasted-image.png](../../../../assets/337281246/174fec03-Pasted-image.png)

### Linux

- Users seeing certificate warnings on command line when accessing an internal URL

In Redhat/CentOS, verify the public certificate of the internal CA has been loaded in /etc/pki/ca-trust/source/anchors/AnalogEnterprise.pem.

If the file does not exist, run as root 'puppet agent -t', and it should pull the file down and reload CA trust automatically.

If none of the above work, try copying /etc/pki/ca-trust/source/anchors/AnalogEnterprise.pem from another Linux host, then run 'update-ca-trust' manually. And raise the puppet issue to the Hosting Operations team.

- Users seeing certificate warnings on Firefox when accessing an internal URL

Try to close Firefox, and reload the module (module load firefox), then re-launch Firefox. If it does not work, advise the user to use Chrome. In the meantime, raise the issue to Tools and Automation Team.

- Users seeing certificate warnings on Chrome when accessing an internal URL

Chrome should trust OS' trust store without any configuration. Please follow the troubleshooting steps above (for command line interfaces).
