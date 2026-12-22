# [svn] Global - Accessing console of old PowerEdge R610 servers

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011517>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011517 |
| Sys ID | 3504610f2fe6475021feb86e8ea4e335 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Compute Servers (CLLs) |
| Workflow state | Published |
| Published | 2026-08-11T00:00:00 |
| Valid to | 2027-08-11T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 8.0 / 8.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Compute Servers (CLLs), Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - Accessing console of old PowerEdge R610 servers**

<span id="escalation"></span><span id="categorization"></span>

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | Engineering Development Environment |
| **L2** | ENG IS Support | **Service Offering** | Other - Engineering Development Environment |

 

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
