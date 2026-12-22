# [svn] Global - How to unload an ICM workspace?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0013143">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0013143</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0013143</td></tr><tr><th>Sys ID</th><td>f121da2d83c2be5002cb9ff16daad3aa</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>Engineering Applications</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-01-21T00:00:00</td></tr><tr><th>Valid to</th><td>2026-12-26T00:00:00</td></tr><tr><th>Author</th><td>Jonathan Angeles</td></tr><tr><th>Views / uses</th><td>0.0 / 0.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Engineering Infrastructure, Engineering Applications, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**How to unload an ICM workspace?**

<span id="escalation"></span><span id="categorization"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.24%;border-collapse: collapse;"><tbody><tr style="height: 29.95pt;"><td colspan="2" style="width: 44.64%;border-width: 1.0px;border-style: solid;background: rgb(53,152,219);padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Escalation</span></strong></p>
</td><td colspan="2" style="width: 55.26%;border-width: 1.0px;border-style: solid;background: rgb(53,152,219);padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Categorization</span></strong></p>
</td></tr><tr style="height: 34.05pt;"><td style="width: 9.84%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L1</span></strong></p>
</td><td style="width: 34.8%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">IT Service Desk</span></p>
</td><td style="width: 18.46%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service</span></strong></p>
</td><td style="width: 36.78%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Engineering Development Environment</span></p>
</td></tr><tr style="height: 37.5pt;"><td style="width: 9.84%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L2</span></strong></p>
</td><td style="width: 34.8%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Raise <a href="https://jira.analog.com/servicedesk/customer/portal/15/group/38" rel="nofollow">EEHELP ticket</a></span></p>
</td><td style="width: 18.46%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service Offering</span></strong></p>
</td><td style="width: 36.78%;border-width: 1.0px;border-style: solid;padding: 0.75pt;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Engineering Applications</span></p>
</td></tr></tbody></table>

### Issue

After a long period of inactivity, an ICM workspace may be unloaded automatically. When this happens, you may see the following message:

> *Client `<client_name>` has been unloaded, and must be reloaded to be used.*

### Cause

ICM unloads inactive client workspaces to free up system resources.

### Resolution

Reload the ICM workspace using the following command:

```
icmp4 reload -c <client_name>
```

### Example

```
icmp4 reload -c kathy.zhao+hs97+hs97a+269
```

### Notes

> Ensure you have the required permissions to reload the client.

> Once reloaded, the workspace should be available for normal use.

<span id="related-kbs"></span><span id="version-history"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.0%;border-collapse: collapse;"><tbody><tr style="height: 58.0pt;"><td style="width: 45.82%;background: rgb(53,152,219);padding: 0.0in 5.4pt;border-style: solid;border-width: 1.0px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Related KBs</span></strong></p>
</td><td style="width: 54.16%;border-width: 1.0px;border-style: solid;background: rgb(53,152,219);padding: 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Version History</span></strong></p>
</td></tr><tr style="height: 82.7pt;"><td style="width: 45.82%;border-width: 1.0px;border-style: solid;padding: 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"> </span></strong></p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;">N/A</span></strong></p>
</td><td style="width: 54.16%;border-width: 1.0px;border-style: solid;padding: 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
<ul style="margin-bottom: 0.0in;margin-top: 0.0px;list-style-position: inside;"><li style="font-size: 8.0pt;font-family: Verdana , sans-serif;color: black;"><span style="font-size: 8.0pt;"><em>JLA - 12/26/2025 - Created KBA.</em></span></li></ul>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
</td></tr></tbody></table>
