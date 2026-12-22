# [svn] Machine unable to reach all kerberized mounts -  /cad, /home, /proj, /cache, /nobackup

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011522>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011522 |
| Sys ID | 27ed604f2fe6c35021feb86e8ea4e363 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ETX |
| Workflow state | Published |
| Published | 2026-08-11T00:00:00 |
| Valid to | 2027-08-11T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 8.0 / 39.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ETX, Published |

*This page is a read-only copy. Edits belong on the original.*

**Machine unable to reach all kerberized mounts -  /cad, /home, /proj, /cache, /nobackup**<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| Escalation | | Categorization | |
| **L1** | **IT Service Desk** | **Service** | **Engineering Development Environment** |
| **L2** | **ENG IS** | **Service Offering** | **Engineering Storage/Space** |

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

|  |  |
| --- | --- |
| Relevant KBs | Version History |
| [NA](https://analogdevicesprod.service-now.com/kb_view.do?sys_kb_id=b61ad9208739c914587c31573cbb351a&sysparm_rank=9&sysparm_tsqueryId=116e0c4a87a429d4cf034197cebb3558) | BM – 1/9/2024 – Updated format, added escalation path |
