# [svn] Global - Accessing console of old PowerEdge R610 servers

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011517">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011517</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011517</td></tr><tr><th>Sys ID</th><td>3504610f2fe6475021feb86e8ea4e335</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Compute Servers (CLLs)</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-08-11T00:00:00</td></tr><tr><th>Valid to</th><td>2027-08-11T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>8.0 / 8.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Compute Servers (CLLs), Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Global - Accessing console of old PowerEdge R610 servers**

<span id="escalation"></span><span id="categorization"></span>

<table border="1" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 100.0%;border-collapse: collapse;"><thead><tr style="height: 18.75pt;"><td colspan="2" style="width: 46.7327%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong><span style="color: black;">Escalation</span></strong></span></p>
</td><td colspan="2" style="width: 53.3281%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong><span style="color: black;">Categorization</span></strong></span></p>
</td></tr></thead><tbody><tr style="height: 21.0pt;"><td style="width: 13.3791%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L1</strong></span></p>
</td><td style="width: 33.3536%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">IT Service Desk</span></p>
</td><td style="width: 19.9745%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service</strong></span></p>
</td><td style="width: 33.3536%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Engineering Development Environment</span></p>
</td></tr><tr style="height: 14.25pt;"><td style="width: 13.3791%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L2</strong></span></p>
</td><td style="width: 33.3536%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">ENG IS Support</span></p>
</td><td style="width: 19.9745%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service Offering</strong></span></p>
</td><td style="width: 33.3536%;padding: 0.75pt;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Other - Engineering Development Environment</span></p>
</td></tr></tbody></table>

 

# Purpose

Provide guidance for accessing and managing older Dell PowerEdge R610 servers when browser SSL incompatibility prevents access to the iDRAC console.

---

**Troubleshooting Pathway and Process**

We may encounter SSL incompatibility error "ERR\_SSL\_VERSION\_OR\_CIPHER\_MISMATCH" when attempting to access console of old R610 machines using a modern browser, preventing us from taking corrective actions like reset of the machine ,quick and dirty way around it  to reset the machine using ssh session to idrac.

 

Following are the steps to connect to iDRAC on SSH and reset the machine.

 

1.SSH into the idrac using root using and standard idrac root password , you will end end up on the prompt of idrac as admin.

 

**ssh -l root cfl06007-drac.adbvdesign.analog.com**

**/admin1->**

 

2. We have just one system associated with the idrac so we can cd to system1

 

**/admin1-> cd system1**

 

3. Execute racadm hardreset command.

 

**/admin1/system1-> racadm serveraction hardreset**  
**Server power operation successful**

 

4. exit from the prompt

 

**/admin1/system1-> exit**  
**CLP Session terminated**

![fd04e10f-Pasted-image.png](../../../../assets/337281384/fd04e10f-Pasted-image.png)

Alternatively, Dionis has set up an RHEL6 despaill6-lx01.engus1.analog.com with older version firefox installed ( though it may vulnerable and slow) we can access on etx at engus1 and then use it to access older idrac consoles.

![7904e10f-Pasted-image.png](../../../../assets/337281384/7904e10f-Pasted-image.png)

---

# FAQs

**Q: Why can't I access the iDRAC console from a modern browser?**  
A: Older R610 iDRAC interfaces use legacy SSL protocols that are not supported by modern browsers.

**Q: How can I reset the server if the iDRAC console is inaccessible?**  
A: SSH to the iDRAC and run:racadm serveraction hardreset

**Q: Is there an alternative method to access old iDRAC consoles?**  
A: Yes. Use: despaill6-lx01.engus1.analog.comwhich has an older Firefox version installed.

---

# Escalation

### L1 - IT Service Desk

### L2 - ENG IS Support

Escalate if:

- iDRAC is not reachable via SSH.
- Hard reset fails.
- Server remains inaccessible after reset.
- Additional infrastructure investigation is required.
