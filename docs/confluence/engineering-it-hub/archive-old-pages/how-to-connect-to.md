# How to connect to and manage your VDI

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109851710/How+to+connect+to+and+manage+your+VDI](how-to-connect-to.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109851710 |
| Space | EEKMS |
| Created | 2024-05-08T06:55:37.114Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-06-05T10:21:27.586Z |
| Last updated by | Deeksha Durgad |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, informational-article, custom-design-flows, adflow, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# VDI (Virtual Desktop Infrastructure) Info

The standard naming convention for a user's VDI Machine is username -lx01. domain .[analog.com](http://analog.com) (i.e., [juser-lx01adsdesign.analog.com](http://juser-lx01adsdesign.analog.com)). The Base Model is currently built with 16GB memory and 6 CPU's.  ETX and VNC are the supported tools for connecting to your VDI machine from your PC/Laptop.

## How to Connect to a VDI Machine Using ETX (Exceed TurboX)

Please follow the [ETX Quick Start Guide](../engineering-infras/etx-faqs/etx-quick-start-gu.md).

For additional information, see the [ETX User Guide](how-to-documents/engineering-infras/etx-user-guide.md).

## How to Connect to a VDI Machine Using VNC

To install VNC, go to [GetITServices](https://getit.corpnt.analog.com/) .

Launch VNC Viewer from your PC/Laptop and connect to hostname -lx01. domain .[analog.com](http://analog.com):5999, and login using your Linux credentials.

For additional information, see the [VNC6 User Documentation](../engineering-infras/infrastructure-faq/vnc6-user-document.md) .

## How to Connect to a VDI Machine Using PuTTY

Refer to the [PuTTY](how-to-documents/engineering-infras/putty.md).

## How to Manage your VDI

To reboot, reconfigure your VDI, go to [AutoVM](https://autovm.eng.analog.com) .

## VDI FAQ's

1. Who do I contact if I have issues/questions with the VDI Machine?   
   Get Help via [SNow](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=new_service_request) .
2. Where does my homedir reside now?   
   To determine where your homedir is, enter df ~ on the command line.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1399433"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.  *[contentbylabel macro removed in this copy — resolves against the new space]* |
