# [svn] Global - VNC - Connection Setup and Support Guide

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010299">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010299</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010299</td></tr><tr><th>Sys ID</th><td>170501880f8187d8f6e733d300d1b29b</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Service</th><td>Endpoint Engineering Dev Env</td></tr><tr><th>Service offering</th><td>Other-Endpoint Engineering Dev Env</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-05-19T00:00:00</td></tr><tr><th>Valid to</th><td>2027-05-19T00:00:00</td></tr><tr><th>Author</th><td>Rainier Dumalag</td></tr><tr><th>Views / uses</th><td>20.0 / 398.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Endpoint Engineering Dev Env, Other-Endpoint Engineering Dev Env, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**VNC Connection Setup and Support Guide**

<span id="escalation"></span><span id="categorization"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.24%;border-collapse: collapse;height: 126.639px;"><tbody><tr style="height: 37.0417px;"><td colspan="2" style="width: 44.64%;border: 1.0px solid rgb(0,0,0);padding: 0.75pt;height: 37.0417px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Escalation</span></strong></span></p>
</td><td colspan="2" style="width: 55.26%;border: 1.0px solid rgb(0,0,0);padding: 0.75pt;height: 37.0417px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Categorization</span></strong></span></p>
</td></tr><tr style="height: 42.5px;"><td style="width: 9.84%;border: 1.0px solid rgb(0,0,0);padding: 0.75pt;height: 42.5px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L1</span></strong></span></p>
</td><td style="width: 34.8%;padding: 0.75pt;height: 42.5px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">IT Service Desk</span></strong></span></p>
</td><td style="width: 18.46%;padding: 0.75pt;height: 42.5px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service</span></strong></span></p>
</td><td style="width: 36.78%;padding: 0.75pt;height: 42.5px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Endpoint Engineering Dev Env</span></strong></span></p>
</td></tr><tr style="height: 47.0972px;"><td style="width: 9.84%;border: 1.0px solid rgb(0,0,0);padding: 0.75pt;height: 47.0972px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L2</span></strong></span></p>
</td><td style="width: 34.8%;padding: 0.75pt;height: 47.0972px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">ENG IS Support</span></strong></span></p>
</td><td style="width: 18.46%;padding: 0.75pt;height: 47.0972px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(0,0,0);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service Offering</span></strong></span></p>
</td><td style="width: 36.78%;padding: 0.75pt;height: 47.0972px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;"><span style="color: rgb(0,0,0);">Other-Endpoint Engineerin</span>g Dev Env </span></strong></p>
</td></tr></tbody></table>

## Table of Contents

- [Purpose](#purpose)
- [Process](#process)
  - [A. Configuration for LINUX Users:](#a-configuration-for-linux-users)
  - [B. Configuration for VDI Users:](#b-configuration-for-vdi-users)
  - [C. All other issues:](#c-all-other-issues)

# 

# **Purpose**

This document covers how to install & setup a VNC Session. There are separate procedures for folks with a Linux workstations and those using VDI.

# **Process**

Applicable to Linux Workstation Users and VDI Users

## **A. Configuration for LINUX Users:**

1. Make sure the VNC Software is installed, if it is not install, please do so from the software center, it can also be ordered from [GetIT Catalog Form](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_realvnc).
2. Go to Start > Programs > Real VNC Folder > VNC Viewer
3. When prompted for the machine name, type: machinename.adsiv.analog.com:5999
4. VNC will ask to generate an encryption, hit YES
5. VNC will now prompt the user for their Linux ID & password, have the user enter their credentials
6. The user should now be logged into their Linux box
7. If this does not work, document error messages encountered and **assign ticket to L1.5 ENG IS Support group in Service Now**

## **B. Configuration for VDI Users:**

1. Make sure the VNC Software is installed, if it is not install, please do so from the software center, it can also be ordered from [GetIT Catalog Form](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_realvnc).
2. Go to Start > Programs > Real VNC Folder > VNC Viewer
3. When prompted for the machine name, type: userID-LX01.adsiv.analog.com:5999Example:  rchang-lx01.adsiv.analog.com:5999
4. VNC will ask to generate an encryption, hit YES
5. VNC will now prompt the user for their Linux ID & password, have the user enter their credentials
6. The user should now be logged into their Linux box
7. If this does not work, document error messages encountered and **assign ticket to L1.5 ENG IS Support group in Service Now**

## **C. All other issues:**

1. Document error messages encountered and assign ticket to L1.5 **ENG IS Support** group in Service Now
