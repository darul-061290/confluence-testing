# [svn] Gray screen on ETX ( VDI )

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012031">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012031</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012031</td></tr><tr><th>Sys ID</th><td>bf8fc2070f6c8bd0f6e733d300d1b226</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>VDI/Linux</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>VDI/Linux</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-05-19T00:00:00</td></tr><tr><th>Valid to</th><td>2027-05-04T00:00:00</td></tr><tr><th>Author</th><td>Govardhan Mallangi</td></tr><tr><th>Views / uses</th><td>10.0 / 97.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Gray screen on ETX ( VDI )**

**Proccess:**

When a user launches the ETX profile, the caller may see a blank, grayed screen. To fix this issue, follow the steps below.

![f38f0a07-Pasted-image.png](../../../../assets/337281091/f38f0a07-Pasted-image.png)

**Root Cause:**

There are multiple ways this issue can occur:

1. The problem might be caused by a corrupt ".KDE" directory in the user's home directory.
2. There could be a Kerberos issue on the machine.

**Resolution:**

**Case-1: End-User Resolution:**

If you encounter this issue due to a corrupt .KDE directory, you can follow the steps below to resolve it:

1. Close all your active & suspended ETX sessions.

2. Open File Explorer and enter "  \\cifs.adbldesign.analog.com\<Username> " in the Quick Access window.  (For the complete "CIFS Server list," scroll to the bottom of the page.)

3. Rename .kde folder to .kde\_old

4. Start a new ETX session

Please note that these steps should help resolve the issue caused by a corrupt .KDE directory on your home directory.

**Case-2:** Due to Kerberos issue

**Resolution from Support Admin:**

Jump on the user's machine via SSH and check if we encounter any 'Permission denied' errors.                                            # ssh                                       

                                                                  # ssh username-lx01.adbldesign.analog.com

![bf8f0a07-Pasted-image.png](../../../../assets/337281091/bf8f0a07-Pasted-image.png)

Give it a try with 'kdestroy; kinit'. If the issue still persists, reach out to senior support to reinstall 'Kerberos' on the machine.

**Note: Why Gray screen error due to Kerberos?**

Due to a Kerberos issue on the machine, the home directory cannot be mounted, resulting in a gray screen error. Deleting/renaming .kde via CIFS will not resolve the issue in this case.

**CIFS Servers List:**

<span id="site"></span><span id="cifs-hostname"></span>

<table border="1" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 226.4pt;background: white;border-collapse: collapse;border: none;"><tbody><tr style="height: 25.9pt;"><td style="width: 67.3pt;border: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;"><strong><span style="color: rgb(85,85,85);">Site</span></strong></span></p>
</td><td style="width: 159.1pt;border: solid rgb(221,221,221) 1.0pt;border-left: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;"><strong><span style="color: rgb(85,85,85);">CIFS hostname</span></strong></span></p>
</td></tr><tr style="height: 25.4pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Ashburn</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.engus1.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Bangalore</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.adbldesign.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Beijing</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.bdcdesign.analog.com\</span></p>
</td></tr><tr style="height: 25.4pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Cairo</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.caidesign.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Cavite</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.adgtdesign.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Colorado</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.csdesign.analog.com\</span></p>
</td></tr><tr style="height: 25.4pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Limerick</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.adbvdesign.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Munich</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.mundesign.analog.com\</span></p>
</td></tr><tr style="height: 25.4pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Milan</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.engeu1.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Santa Clara</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.adsiv.analog.com\</span></p>
</td></tr><tr style="height: 25.9pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Valencia</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.valdesign.analog.com\</span></p>
</td></tr><tr style="height: 25.4pt;"><td style="border: solid rgb(221,221,221) 1.0pt;border-top: none;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">Wilmington</span></p>
</td><td style="width: 159.1pt;border-top: none;border-left: none;border-bottom: solid rgb(221,221,221) 1.0pt;border-right: solid rgb(221,221,221) 1.0pt;background: rgb(249,249,249);padding: 6.0pt 6.0pt 6.0pt 6.0pt;" valign="top">
<p style="margin: 0.0cm 0.0cm 15.0pt;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(85,85,85);">\\cifs.adsdesign.analog.com\</span></p>
</td></tr></tbody></table>
