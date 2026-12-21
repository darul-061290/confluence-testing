# How to connect to and manage your VDI – Updated

## Overview

A VDI (Virtual Desktop Infrastructure) machine is your personal Linux desktop, hosted in the data center. This article explains how to connect to your VDI and how to manage it.

## VDI Details

|  |  |
| --- | --- |
| **Host name format** | `<username>-lx01.<domain>.analog.com` |
| **Example** | `juser-lx01.adsdesign.analog.com` |
| **Base configuration** | 16 GB memory, 6 CPUs |
| **Supported connection tools** | ETX (Exceed TurboX), VNC, and PuTTY (command line only) |

## Connecting to Your VDI

### Option 1: ETX (Exceed TurboX)

1. Follow the [ETX Quick Start Guide](etx-quick-start-guide-full.md).
2. For FAQs and troubleshooting, see the [RHEL 8 FAQs and Troubleshooting Guide](rhel-8-faqs-and-troubleshooting-guide.md).

### Option 2: VNC

1. If VNC Viewer is not installed, request it from [GetITServices](https://getit.corpnt.analog.com/).
2. Launch VNC Viewer on your PC or laptop.
3. Connect to the following address and sign in with your Linux credentials:

   ```
   <hostname>-lx01.<domain>.analog.com:5999
   ```
4. For more detail, see the [VNC6 User Documentation](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281603).

### Option 3: PuTTY

For command-line access, see the [PuTTY](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281361) article.

## Managing Your VDI

To reboot or reconfigure your VDI, use [AutoVM](https://autovm.eng.analog.com) or [CSSP](https://cssp.web.analog.com/).

## FAQ

Request help through [ServiceNow (SNow)](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=new_service_request), or raise an [IT Support Ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) with Engineering IT.

Run the following command on the command line to find out:

```
df ~
```

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | Informational article |
| **Related tool or process** | VDI, ETX, VNC |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
