# What will happen if I make a reservation and leave it idle?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848424/What+will+happen+if+I+make+a+reservation+and+leave+it+idle](what-will-happen-i.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848424 |
| Space | EEKMS |
| Created | 2024-08-01T12:21:52.237Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-05T10:52:33.618Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, rab, engineering-infrastructure, rab-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Because we have limited compute resources in each site, we hope the resources can be used as efficiently as possible. RAB pulls the resources out of the compute farm each time. Therefore, a monitoring system is added to check the resource and protect it from mismanage.

For example, sometimes you may forget that you've reserved a system.

When you are not properly utilizing a system which you have reserved, you will receive warning emails. Improper utilization means less than**20%** of the system's resources are being used (20% of CPU on the system OR 20% of the systems memory for all users jobs consume). An example of improper utilization is to reserve a server to open a big size layout for viewing for several days.

The RAB Monitor will send you two friendly reminder emails in the first four days of your reservation for improper utilization. You should login to run jobs as planned or you should cancel the reservations to release the resource. Nothing is changed on your reservations though. **On day 5**, if your reservation is still unused properly, you'll receive the third email warning you that in 48 hours your reservation will be cancelled if you do not use the system properly. At this time, the server will be re-opened to the RS farm but you will still be able to log into it and use it. If you do login and utilize the box, the RAB monitor will detect it and make the box dedicated to you again. Otherwise, **On day 7**, if your reservation is still unused properly, you will receive an email telling you that your reservation has been cancelled and all your logins and processes have exited. The resource will be returned to RS farm and it will be available for the next reservation.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1215253"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
