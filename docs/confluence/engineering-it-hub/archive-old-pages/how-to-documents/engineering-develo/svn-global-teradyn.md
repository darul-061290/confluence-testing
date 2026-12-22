# [svn] Global - Teradyne IGXL Installation

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010281">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010281</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010281</td></tr><tr><th>Sys ID</th><td>cc47a6308339e69002cb9ff16daad3fb</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Service</th><td>Device Apps Store</td></tr><tr><th>Service offering</th><td>IGXL</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2025-06-04T00:00:00</td></tr><tr><th>Valid to</th><td>2026-05-26T00:00:00</td></tr><tr><th>Author</th><td>Rainier Dumalag</td></tr><tr><th>Views / uses</th><td>14.0 / 287.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Device Apps Store, IGXL, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

Global - IGXL Installation

<span id="escalation"></span><span id="categorization"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 15.0in;border-collapse: collapse;height: 109.944px;"><thead><tr style="height: 22.2222px;"><td colspan="2" style="width: 515.0pt;border: 1.0pt inset;background: rgb(0,204,255);padding: 0.75pt;height: 22.2222px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;color: white;">Escalation</span></strong></p>
</td><td colspan="2" style="width: 687.15pt;border-top: 1.0pt inset;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: none;background: rgb(0,204,255);padding: 0.75pt;height: 22.2222px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;color: white;">Categorization</span></strong></p>
</td></tr></thead><tbody><tr style="height: 25.0833px;"><td style="width: 85.85pt;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: 1.0pt inset;border-top: none;padding: 0.75pt;height: 25.0833px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;">L1</span></strong></p>
</td><td style="width: 429.15pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 25.0833px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">IT Service Desk</span></p>
</td><td style="width: 258.0pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 25.0833px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;"><strong>  Service</strong></span></p>
</td><td style="width: 429.2pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 25.0833px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;">Device Apps Store</span></p>
</td></tr><tr style="height: 22.2222px;"><td style="width: 85.85pt;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: 1.0pt inset;border-top: none;padding: 0.75pt;height: 22.2222px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;">L2</span></strong></p>
</td><td style="width: 429.15pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 22.2222px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;">For help with installation issues, please contact <a href="mailto:donal.whelan@analog.com" rel="nofollow"><span style="text-decoration: underline;">Donal Whelan</span></a> </span></p>
</td><td style="width: 258.0pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 22.2222px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;"><strong>  Service Offering</strong></span></p>
</td><td style="width: 429.2pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 22.2222px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;">IGXL</span></p>
</td></tr><tr style="height: 18.1944px;"><td style="width: 85.85pt;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: 1.0pt inset;border-top: none;padding: 0.75pt;height: 18.1944px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;"> </span></strong></p>
</td><td style="width: 429.15pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 18.1944px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;">For IGXL VDI issues, escalate the ticket to Endpoint Productivity Devices Support Ops </span></p>
</td><td style="width: 258.0pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 18.1944px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;"><strong> </strong></span></p>
</td><td style="width: 429.2pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 18.1944px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"> </span></p>
</td></tr><tr style="height: 22.2222px;"><td style="width: 85.85pt;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: 1.0pt inset;border-top: none;padding: 0.75pt;height: 22.2222px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;"> </span></strong></p>
</td><td style="width: 429.15pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 22.2222px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">For ADGT IGXL VDI issues, follow <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011333" rel="nofollow" title="">KB0011333</a> </span></p>
</td><td style="width: 258.0pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 22.2222px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;"><strong> </strong></span></p>
</td><td style="width: 429.2pt;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt 0.75pt 0.75pt 30.0pt;height: 22.2222px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"> </span></p>
</td></tr></tbody></table>

# **Purpose**

This provides instructions how to install Teradyne IGXL Offline Simulator

**Background**

**It is recommended that IG-XL is run on your own Virtual Desktop Infrastructure (VDI).**

Users needs IG-XL5 VDI for MicroFlex or IG-XL8 VDI for UltraFlex

**Teradyne supports the following configurations of Windows OS and Excel for offline development environment:**

![9847e670-Pasted-image.png](../../../../assets/337281213/9847e670-Pasted-image.png)

1. User must have temporary admin rights to install the software.
2. User must have IGXL installer. Ask for the IGXL version they need. **For IGXL 5.10** - Request in GetIT <https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_teradyne_igxl>
3. User must have a VDI depending on the version of IGXL they need.
4. **To Request the IGXL VDI,** assign the ticket to Endpoint Productivity Devices Support Ops or Craig Fisher for all other sites. For ADGT, follow [KB0011333](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011333 "KB0011333")
5. User must have lower version of Microsoft Excel (2003/2010)
6. Once VDI has been created, user can access IGXL inside the VDI
7. For IGXL Offline Installation refer here [IG-XL Offline Installation | TE Portal (analog.com)](https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation) If TE Portal site is not accessible, you may also refer to the Secad site [IG-XL Offline Installation | this is an archive, refer to TEPortal for up-to-date Test Engineering information (analog.com)](https://www.secad.analog.com/tek/testers/flex/igxl_installation)

**Reference:** [https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation](https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation "https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation")

<https://www.secad.analog.com/tek/testers/flex/igxl_installation>

<span id="relevant-kbs"></span><span id="version-history"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 15.25in;border-collapse: collapse;"><tbody><tr style="height: 9.75pt;"><td style="width: 553.5pt;border: inset 1.0pt;background: rgb(0,204,255);padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="text-align: center;line-height: normal;margin: 0.0in 0.0in 8.0pt;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;color: white;">Relevant KBs</span></strong></p>
</td><td style="width: 544.5pt;border: inset 1.0pt;border-left: none;background: rgb(0,204,255);padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="text-align: center;line-height: normal;margin: 0.0in 0.0in 8.0pt;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 14.0pt;font-family: Verdana , sans-serif;color: white;">Version History</span></strong></p>
</td></tr><tr style="height: 9.75pt;"><td style="width: 553.5pt;border: inset 1.0pt;border-top: none;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<ul style="margin-bottom: 0.0in;margin-top: 0.0px;list-style-position: inside;"><li style="font-size: 14.0pt;font-family: Verdana , sans-serif;"><a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011333" rel="nofollow">ADGT - IGXL VDI Support Guide</a></li></ul>
</td><td style="width: 544.5pt;border-top: none;border-left: none;border-bottom: inset 1.0pt;border-right: inset 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<ul style="margin-bottom: 0.0in;margin-top: 0.0px;list-style-position: inside;"><li style="font-size: 14.0pt;font-family: Verdana , sans-serif;"><em>MM –10/07/2021 – created KA</em></li><li style="font-size: 14.0pt;font-family: Verdana , sans-serif;"><span style="font-size: 14.0pt;"><em>LB - 1/23/2024 - Updated KB and KBA format</em></span></li><li style="font-size: 14.0pt;font-family: Verdana , sans-serif;"><span style="font-size: 14.0pt;"><em>KAR 2024-04-22 Fixed font tags</em></span></li></ul>
</td></tr></tbody></table>
