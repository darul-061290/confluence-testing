# [svn] RAB4 Troubleshooting Doc

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011327">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011327</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011327</td></tr><tr><th>Sys ID</th><td>bfda324e93865a10f669377efaba1016</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>RAB</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-25T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>0.0 / 36.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, RAB, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**RAB4 Troubleshooting Doc**

## **Who should read this**

Helpdesk, hosting operations and developers.

## **Monitoring**

RAB4 backend exports application metrics in Prometheus format (<https://rab.eng.analog.com:8000/monitoring/>), which is collected by a Prometheus server regularly, with alert rules specifically written for RAB. The alerts are sent to PagerDuty to notify the on-call person(s).

## **Alert Handling**

Below are the instructions on how to handle alerts in PagerDuty.

Note that if the alert condition exists but you mark it as 'Resolved' in PagerDuty, it will retrigger. The 'correct' way of handling is to:

1. Acknowledge the alert in PagerDuty to indicate you are working on it (so others won't step on your toes)
2. fix the underlying errors, verify it no longer exists (on <http://adsweb5.adsdesign.analog.com:9090/alerts>, this is the real-time data, Prometheus/PagerDuty will have some delay when resolving an alert).
3. When the alert condition no longer exists, the alert should automatically resolve. If it doesn't, escalate it to the development team.

### **A reservation is stuck in the starting queue**

<span id="alert-title"></span><span id="contains-rab-has-reservations-stuck-starting-cflxxxxx"></span>

<table><colgroup><col/><col/></colgroup><tbody><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">Alert title</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">contains "rab has reservations stuck starting cflxxxxx"</span></td></tr><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">It means</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">a reservation is stuck starting for at least 1 hour</span></td></tr></tbody></table>

#### **Troubleshooting Steps for Helpdesk and/or Hosting Operations:**

- Look into the alert body in PagerDuty, example below

![3bda324e-trouble_helpdesk.png](../../../../assets/337281375/3bda324e-trouble_helpdesk.png)

- Pay attention to the box, site, status, and owner (you should know who the VIPs are).
- Find out if the box-in-question is accessible (in the example above, the box refers to cfl10005 in site Colorado Springs)
- If the status is 'Not Started':  
  - If the box is down or inaccessible, reboot it
  - If the box is up and healthy, make sure there isn't a reservation stuck in the ending queue on it (check the other PagerDuty alerts)
  - verify no one is logged in and reboot it (this may fix any autofs issues which causes RS daemon to hang)
- If the status is 'Limits file made':  
  - If the box is down or inaccessible, reboot it
  - If the box is up, try running 'puppet agent -t' as root on that box, find out if any issues with Puppet
- If you have access to Wilmington servers, check the log file ([adsweb5.adsdesign.analog.com](http://adsweb5.adsdesign.analog.com/):/webtools/adsweb5/rab4.adsdesign.analog.com/backend/logs/app.log), it may give you some clue.
- If all of the above are done and the reservations remains stuck, escalate to the development team for further investigation

#### **Troubleshooting Steps for Developers:**

- Check the log file: [adsweb5.adsdesign.analog.com](http://adsweb5.adsdesign.analog.com/):/webtools/adsweb5/[rab4.adsdesign.analog.com/backend/logs/app.log](http://rab4.adsdesign.analog.com/backend/logs/app.log), find out the error related to the box-in-question
- If needed, manually run the scheduler job for the site:  
  - become rab on adsweb5
  - run 'cdrab4' (which is an alias to put you in the right path and python env)
  - run the scheduler for the site (you can refer to the crontab for the site name):  
    - python /webtools/adsweb5/[rab4.adsdesign.analog.com/backend/rab\_app/scheduled\_tasks/reservation\_update.py](http://rab4.adsdesign.analog.com/backend/rab_app/scheduled_tasks/reservation_update.py) -s Colorado\_Springs
- Fix any errors you observe while the script runs.  
  - If the error says "\*ERROR\*, badmin: badmin hreserve: Host is inaccessible. Command failed.", follow the steps for operations team (reboot usually fixes the problem)
  - If the error says "\*ERROR\*, badmin: badmin hreserve: unknown host "cfl08043". Command failed", it means the box is no longer on the farm but a reservation was made before it was taken out. Trying change to an available box for the owner.
- If there has been a change in Puppet server location AFTER the reservation status changed to "Limits file made",  
  - you need to make sure /cad/adi/etc/yaml/site\_variables.yaml is up to date (look for 'puppet\_server' variable for that site).
  - Then run a POST to sites/ for force a sync before the daily scheduler kicks in. This will update puppet\_server variables of sites in RAB db.
  - Copy the limits file from the original site to the new Puppet site (/cad/local/rab/limits/limits.conf.<thehost>)

### **A reservation is stuck in the ending queue**

<span id="alert-title"></span><span id="contains-rab-has-reservations-stuck-ending-cflxxxxx"></span>

<table><colgroup><col/><col/></colgroup><tbody><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">Alert title</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">contains "rab has reservations stuck ending cflxxxxx"</span></td></tr><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">It means</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">a reservation is stuck ending for at least 1 hour</span></td></tr></tbody></table>

#### **Troubleshooting Steps for Helpdesk and/or Hosting Operations:**

- Look into the alert body in PagerDuty, example below

![f7da324e-trouble_helpdesk2.png](../../../../assets/337281375/f7da324e-trouble_helpdesk2.png)

- Pay attention to the box, site, status. No need to look at the owner because this is less urgent than 'stuck at starting' (unless it is preventing the next reservation from starting)
- If the status says "Started"  
  - This means RAB cant even log in to the box to initiate the end of reservation. Verify if the box is still accessible, reboot it if needed.
- If the status says 'Verifying reboot'  
  - It means RAB has rebooted the box but it can't verify whether the box has rebooted (RAB compares the /proc/uptime before it triggers the reboot and verify it has decreased after the reboot)
  - Check if the box is 'stuck' shutting down or starting up, force a power cycle if needed.
- If none of the above fixes the problem, escalate to the development team.

#### **Troubleshooting Steps for Developers:**

- Check logs as usual
- Manually run the scheduler (instructions above), find out the exact error. Provide the necessary fixes and update this doc.

### **RAB daily scheduler is stuck**

<span id="alert-title"></span><span id="contains-rab-daily-scheduler-is-stuck"></span>

<table><colgroup><col/><col/></colgroup><tbody><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">Alert title</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">contains "rab daily scheduler is stuck"</span></td></tr><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">It means</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">a daily scheduler is stuck</span></td></tr></tbody></table>

#### **Troubleshooting Steps for Helpdesk and/or Hosting Operations:**

- Look into the alert body in PagerDuty, example below:

![7bda324e-daily_scheduler.png](../../../../assets/337281375/7bda324e-daily_scheduler.png)

- Pay attention to the 'task\_name' value  
  - If task\_name is "create\_or\_update\_sites\_against\_yaml", verify there's no recent change on "/cad/adi/etc/yaml/site\_variables.yaml"
  - If task\_name is "sync\_all\_ldap\_users", verify the RO LDAP servers are working in Wilmington ([wilmrhldapha.adsdesign.analog.com](http://wilmrhldapha.adsdesign.analog.com/))
  - If task\_name is "site\_and\_box\_update", verify RS servers are up in all datacenters (RS dashboard: <https://grafana.adbldesign.analog.com/d/OLxrC0GZkf/rs-monitor-rs-current-status-global?orgId=1>)
  - If task\_name is "update\_user\_projects\_against\_adv", verify ADV website is working (<https://advantage.adsdesign.analog.com:8080/>), check if there's any recent change/release
- If no obvious way to fix, escalate to the development team.

#### **Troubleshooting Steps for Developers:**

- Manually run the daily scheduled job in question  
  - become rab on adsweb5
  - run 'cdrab4' (which is an alias to put you in the right path and python env)
  - run the daily scheduler manually
- find out the exact error. Provide the necessary fixes and update this doc.

### **RAB reservation scheduler is stuck**

<span id="alert-title"></span><span id="contains-rab-reservation-scheduler-is-stuck"></span>

<table><colgroup><col/><col/></colgroup><tbody><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">Alert title</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">contains "rab reservation scheduler is stuck"</span></td></tr><tr><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">It means</span></td><td><span style="font-family: verdana , geneva;font-size: 14.0pt;">a site reservation scheduler is stuck</span></td></tr></tbody></table>

#### **Troubleshooting Steps for Helpdesk and/or Hosting Operations:**

You should never receive this because the reservation schedulers are 'self unlocking', i.e. when it is stuck, it will kill the previous pid and restart.

If you do, please

- Look into the alert body in PagerDuty, example below:

![7bda324e-reservation_scheduler.png](../../../../assets/337281375/7bda324e-reservation_scheduler.png)

- Pay attention to the site\_name (in the example above, the site does not exist in /cad/adi/etc/yaml/site\_variables.yaml, which is the reason why it is stuck)
- Escalate to the Development team

#### **Troubleshooting Steps for Developers:**

- Follow the same steps as the "rab has reservations stuck starting" alert.
