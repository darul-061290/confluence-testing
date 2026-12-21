# [svn] Global - VNC - Connection Setup and Support Guide

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010299>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010299 |
| Sys ID | 170501880f8187d8f6e733d300d1b29b |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Endpoint Engineering Dev Env |
| Service offering | Other-Endpoint Engineering Dev Env |
| Workflow state | Published |
| Published | 2026-05-19T00:00:00 |
| Valid to | 2027-05-19T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 20.0 / 398.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Endpoint Engineering Dev Env, Other-Endpoint Engineering Dev Env, Published |

*This page is a read-only copy. Edits belong on the original.*

**VNC Connection Setup and Support Guide**

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | **IT Service Desk** | **Service** | **Endpoint Engineering Dev Env** |
| **L2** | **ENG IS Support** | **Service Offering** | **Other-Endpoint Engineering Dev Env** |

## Table of Contents

- [Purpose](#mcetoc_1hfsm1f0d19)
- [Process](#mcetoc_1hfsm1f0d1a)
  - [A. Configuration for LINUX Users:](#mcetoc_1hfsm1f0d1b)
  - [B. Configuration for VDI Users:](#mcetoc_1hfsm1f0d1c)
  - [C. All other issues:](#mcetoc_1hfsm1f0d1d)

# 

<span id="mcetoc_1hfsm1f0d19"></span>

# **Purpose**

This document covers how to install & setup a VNC Session. There are separate procedures for folks with a Linux workstations and those using VDI.

<span id="mcetoc_1hfsm1f0d1a"></span>

# **Process**

Applicable to Linux Workstation Users and VDI Users

<span id="mcetoc_1hfsm1f0d1b"></span>

## **A. Configuration for LINUX Users:**

1. Make sure the VNC Software is installed, if it is not install, please do so from the software center, it can also be ordered from [GetIT Catalog Form](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_realvnc).
2. Go to Start > Programs > Real VNC Folder > VNC Viewer
3. When prompted for the machine name, type: machinename.adsiv.analog.com:5999
4. VNC will ask to generate an encryption, hit YES
5. VNC will now prompt the user for their Linux ID & password, have the user enter their credentials
6. The user should now be logged into their Linux box
7. If this does not work, document error messages encountered and **assign ticket to L1.5 ENG IS Support group in Service Now**

<span id="mcetoc_1hfsm1f0d1c"></span>

## **B. Configuration for VDI Users:**

1. Make sure the VNC Software is installed, if it is not install, please do so from the software center, it can also be ordered from [GetIT Catalog Form](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_realvnc).
2. Go to Start > Programs > Real VNC Folder > VNC Viewer
3. When prompted for the machine name, type: userID-LX01.adsiv.analog.com:5999Example:  rchang-lx01.adsiv.analog.com:5999
4. VNC will ask to generate an encryption, hit YES
5. VNC will now prompt the user for their Linux ID & password, have the user enter their credentials
6. The user should now be logged into their Linux box
7. If this does not work, document error messages encountered and **assign ticket to L1.5 ENG IS Support group in Service Now**

<span id="mcetoc_1hfsm1f0d1d"></span>

## **C. All other issues:**

1. Document error messages encountered and assign ticket to L1.5 **ENG IS Support** group in Service Now
