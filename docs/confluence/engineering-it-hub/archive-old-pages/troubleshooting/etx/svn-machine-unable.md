# [svn] Machine unable to reach all kerberized mounts -  /cad, /home, /proj, /cache, /nobackup

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011522">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011522</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011522</td></tr><tr><th>Sys ID</th><td>27ed604f2fe6c35021feb86e8ea4e363</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ETX</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-08-11T00:00:00</td></tr><tr><th>Valid to</th><td>2027-08-11T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>8.0 / 39.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ETX, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Machine unable to reach all kerberized mounts -  /cad, /home, /proj, /cache, /nobackup**<span id="escalation"></span><span id="categorization"></span>

<table border="1" cellpadding="0" cellspacing="0" style="border-collapse: collapse;width: 98.0%;border-width: 0.0px;border-spacing: 0.0px;height: 103.052px;background-color: rgb(255,255,255);"><colgroup><col style="width: 6.68773%;"/><col style="width: 38.7889%;"/><col style="width: 16.6903%;"/><col style="width: 37.8002%;"/></colgroup><tbody><tr style="height: 30.3125px;"><td colspan="2" style="width: 585.0pt;color: white;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;border: 0.5pt solid windowtext;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 30.3125px;"><span style="color: rgb(0,0,0);font-size: 14.0pt;">Escalation</span></td><td colspan="2" style="border-width: 0.5pt 0.5pt 0.5pt medium;width: 693.0pt;color: white;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 30.3125px;border-style: solid;"><span style="color: rgb(0,0,0);font-size: 14.0pt;">Categorization</span></td></tr><tr style="height: 34.6146px;"><td style="border-width: medium 0.5pt 0.5pt;border-style: none solid solid;width: 84.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-style: normal;white-space: nowrap;height: 34.6146px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L1</strong></span></td><td style="border-width: medium 0.5pt 0.5pt medium;border-style: none solid solid none;width: 501.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-weight: 400;font-style: normal;white-space: nowrap;text-align: left;height: 34.6146px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong> IT Service Desk</strong></span></td><td style="border-width: medium 0.5pt 0.5pt medium;border-style: none solid solid none;width: 209.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: left;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-style: normal;white-space: nowrap;height: 34.6146px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service</strong></span></td><td style="border-width: medium 0.5pt 0.5pt medium;border-style: none solid solid none;width: 484.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-weight: 400;font-style: normal;white-space: nowrap;text-align: left;height: 34.6146px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong> Engineering Development Environment</strong></span></td></tr><tr style="height: 38.125px;"><td style="border-width: medium 0.5pt 0.5pt;border-style: none solid solid;width: 84.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-style: normal;white-space: nowrap;height: 38.125px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L2</strong></span></td><td style="border-width: medium 0.5pt 0.5pt medium;border-style: none solid solid none;width: 501.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-weight: 400;font-style: normal;white-space: nowrap;text-align: left;height: 38.125px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong> ENG IS</strong></span></td><td style="border-width: medium 0.5pt 0.5pt medium;border-style: none solid solid none;width: 209.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: left;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-style: normal;white-space: nowrap;height: 38.125px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service Offering</strong></span></td><td style="border-width: medium 0.5pt 0.5pt medium;border-style: none solid solid none;width: 484.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;text-align: left;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;color: black;font-weight: 400;font-style: normal;white-space: nowrap;height: 38.125px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong> Engineering Storage/Space</strong></span></td></tr></tbody></table>

## Table of Contents

- [Purpose](#purpose)
- [Process and Troubleshooting Pathway](#process-and-troubleshooting-pathway)
- [FAQs](#faqs)
- [Escalation](#escalation)

# Purpose

Provide troubleshooting steps for systems that cannot access kerberized mount points such as /cad, /home, /proj, /cache, and /nobackup.

when you try to SSH to the system and access kerberized mountpoints you would see messages like -*"Could not chdir to home directory /home/prajendr: No such file or directory"**": No such file or directory" -* when cd to /proj/<proj>, /cad/adi**Note** :- Generally this is seen in freshly installed system, you may need to manually install the ETX client and register the machine to ETX using - **/cad/adi/admin/ETX/install\_etxcn.sh -i** script as well

---

# **Process and Troubleshooting Pathway**

**Following are steps to fix the issue.**

- Check /etc/krb5.conf   
  - compare with working client
- Check /etc/sysconfig/nfs   
  - RHEL6 must contain SECURE\_NFS = "yes"
  - CentOS must contain SS\_USE\_PROXY="yes"
- Check /etc/krb5.keytab   
  - run "kinit -k' to test, no output mean success. If it fails run:   
    - RHEL6 "\rm /etc/krb5.keytab; puppet agent -t --tags krb5\_keytab;service rpcgssd restart"
    - **CentOS7 "\rm /etc/krb5.keytab; puppet agent -t --tags krb5\_keytab;systemctl restart gssproxy" -- Important step**
- Check validity of host credential   
  - RHEL6: Check existance of /tmp/krb5cc\_machine\_ANALOG.COM if missing run service restart rpcgssd
  - CentOS7: Remove /tmp/krb5cc\_0 & /var/lib/gssproxy/clients/krb5cc\_0 and restart gssproxy (systemctl gssproxy restart)
- Restart services and recheck access after each   
  - gssproxy
  - rpcgssd
  - autofs
  - nfs
- Verify ldap access

---

# FAQs

**Q: Why does the ETX session show a grey screen?**  
A: The KDE configuration stored in `/home` is inaccessible due to failed kerberized mounts.

**Q: What does successful `kinit -k` look like?**  
A: No output indicates success.

**Q: Is this common on newly installed systems?**  
A: Yes. The ETX client may need to be installed and registered.

---

# Escalation

**L1 - IT Service Desk**

- Perform all validation and troubleshooting steps.
- Document errors, screenshots, and commands executed.

**L2 - ENG IS**

Escalate when:

- Kerberized mounts remain inaccessible.
- Kerberos authentication continues to fail.
- ETX registration or storage access issues persist.

Assignment Group: ENG IS

 

<span id="relevant-kbs"></span><span id="version-history"></span>

<table border="0" cellpadding="0" cellspacing="0" style="border-collapse: collapse;width: 1262.0px;"><colgroup><col style="width: 553.0px;"/><col style="width: 708.0px;"/></colgroup><tbody><tr style="height: 23.5pt;"><td style="width: 309.0pt;color: white;font-size: 10.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;border: 0.5pt solid black;background: rgb(35,111,161);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;"><span style="font-size: 14.0pt;">Relevant KBs</span></td><td style="border-width: 0.5pt 0.5pt 0.5pt medium;width: 595.0pt;color: white;font-size: 10.0pt;font-weight: bold;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;background: rgb(35,111,161);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;"><span style="font-size: 14.0pt;">Version History</span></td></tr><tr style="height: 52.0pt;"><td style="border-top: none;width: 309.0pt;color: windowtext;font-size: 10.0pt;font-family: Verdana , sans-serif;text-align: center;vertical-align: middle;border-right: 0.5pt solid black;border-bottom: 0.5pt solid black;border-left: 0.5pt solid black;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;"><span style="font-size: 14.0pt;"><a href="https://analogdevicesprod.service-now.com/kb_view.do?sys_kb_id=b61ad9208739c914587c31573cbb351a&amp;sysparm_rank=9&amp;sysparm_tsqueryId=116e0c4a87a429d4cf034197cebb3558" rel="nofollow"><span style="color: windowtext;font-family: Verdana , sans-serif;">NA</span></a></span></td><td style="border-top: none;border-left: none;width: 595.0pt;color: rgb(21,25,32);font-size: 10.0pt;font-family: Verdana , sans-serif;text-align: left;vertical-align: middle;border-right: 0.5pt solid black;border-bottom: 0.5pt solid black;padding-left: 15.0px;padding-top: 1.0px;padding-right: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;"><span style="font-size: 14.0pt;">BM – 1/9/2024 – Updated format, added escalation path</span></td></tr></tbody></table>
