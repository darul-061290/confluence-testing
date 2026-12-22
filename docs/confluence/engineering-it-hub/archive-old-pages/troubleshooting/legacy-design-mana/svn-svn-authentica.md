# [svn] SVN Authentication issue to run as cron job

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011352">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011352</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011352</td></tr><tr><th>Sys ID</th><td>3cce7ff183791a9402cb9ff16daad35b</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Legacy Design Management</td></tr><tr><th>Service</th><td>Engineering Design Infrastructure &amp; HPC</td></tr><tr><th>Service offering</th><td>SubVersion (SVN)</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-13T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-12T00:00:00</td></tr><tr><th>Author</th><td>Sajan Varier</td></tr><tr><th>Views / uses</th><td>0.0 / 53.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Legacy Design Management, Engineering Design Infrastructure &amp; HPC, SubVersion (SVN), Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**SVN Authentication issue to run as cron job**

<span id="escalation"></span><span id="categorization"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.24%;border-collapse: collapse;height: 125.175px;"><tbody><tr style="height: 37.125px;"><td colspan="2" style="width: 44.64%;border: 1.0px solid rgb(0,0,0);background: rgb(35,111,161);padding: 0.75pt;height: 37.125px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(255,255,255);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Escalation</span></strong></span></p>
</td><td colspan="2" style="width: 55.26%;border: 1.0px solid rgb(0,0,0);background: rgb(35,111,161);padding: 0.75pt;height: 37.125px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(255,255,255);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Categorization</span></strong></span></p>
</td></tr><tr style="height: 40.6px;"><td style="width: 9.84%;border: 1.0px solid rgb(0,0,0);padding: 0.75pt;height: 40.6px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L1</span></strong></p>
</td><td style="width: 34.8%;padding: 0.75pt;height: 40.6px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">IT Service Desk</span></p>
</td><td style="width: 18.46%;padding: 0.75pt;height: 40.6px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service</span></strong></p>
</td><td style="width: 36.78%;padding: 0.75pt;height: 40.6px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Engineering Design Infrastructure &amp; HPC</span></p>
</td></tr><tr style="height: 47.45px;"><td style="width: 9.84%;border: 1.0px solid rgb(0,0,0);padding: 0.75pt;height: 47.45px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L2</span></strong></p>
</td><td style="width: 34.8%;padding: 0.75pt;height: 47.45px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">Engineering and User Services SME, L3: CAD/EE (Naveen Lokam)</span></p>
</td><td style="width: 18.46%;padding: 0.75pt;height: 47.45px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service Offering</span></strong></p>
</td><td style="width: 36.78%;padding: 0.75pt;height: 47.45px;border: 1.0px solid rgb(0,0,0);">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">SubVersion (SVN)</span></p>
</td></tr></tbody></table>

## Table of Contents

- [PURPOSE:](#purpose)
- [Troubleshooting Guide](#troubleshooting-guide)
  - [ISSUE:](#issue)
  - [CAUSE:](#cause)
  - [SOLUTION:](#solution)
- [Related KBs](#related-kbs)
- [Version History](#version-history)

# **PURPOSE:**

Fix SVN authentication issues when run as cron

# Troubleshooting Guide

## **ISSUE:**

After updating linux credentials scripts fail in SVN when run through cron.  SVN works on a terminal.

Username: svn: E170001: Unable to connect to a repository at URL ...

svn: E170001: OPTIONS of .... authorization failed: Could not authenticate to server: rejected Basic challenge

## **CAUSE:**

Kerberos principal is not updated on the system running cron

## **SOLUTION:**

On the system that is running cron job – login and run below and enter password / 2fa  
  
svn info <svn url>  ( eg. svn info [https://adisvn.adsdesign.analog.com/svn/plutus/trunk)](https://adisvn.adsdesign.analog.com/svn/plutus/trunk)  
  
then test the crontab

<span id="related-kbs"></span><span id="version-history"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 96.66%;border-collapse: collapse;height: 185.988px;"><tbody><tr style="height: 76.525px;"><td style="width: 45.82%;border: 1.0pt solid windowtext;background: rgb(35,111,161);padding: 0.0in 5.4pt;height: 76.525px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: black;"> </span></p>
<h1 style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(255,255,255);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Related KBs</span></strong></span></h1>
</td><td style="width: 54.1%;border-top: 1.0pt solid windowtext;border-right: 1.0pt solid windowtext;border-bottom: 1.0pt solid windowtext;border-left: none;background: rgb(35,111,161);padding: 0.0in 5.4pt;height: 76.525px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: black;"> </span></p>
<h1 style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(255,255,255);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Version History</span></strong></span></h1>
</td></tr><tr style="height: 109.463px;"><td style="width: 45.82%;border-right: 1.0pt solid windowtext;border-bottom: 1.0pt solid windowtext;border-left: 1.0pt solid windowtext;border-top: none;padding: 0.0in 5.4pt;height: 109.463px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"> </span></strong></p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;">N/A</span></p>
</td><td style="width: 54.1%;border-top: none;border-left: none;border-bottom: 1.0pt solid windowtext;border-right: 1.0pt solid windowtext;padding: 0.0in 5.4pt;height: 109.463px;" valign="top">
<p> </p>
<ul style="margin-bottom: 0.0in;margin-top: 0.0px;list-style-position: inside;"><li style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"><em>JA - 11/12/2024 - Updated KB format.</em></li></ul>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
</td></tr></tbody></table>
