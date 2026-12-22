# [svn] SVN Authentication issue to run as cron job

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011352>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011352 |
| Sys ID | 3cce7ff183791a9402cb9ff16daad35b |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Legacy Design Management |
| Service | Engineering Design Infrastructure & HPC |
| Service offering | SubVersion (SVN) |
| Workflow state | Published |
| Published | 2024-11-13T00:00:00 |
| Valid to | 2025-11-12T00:00:00 |
| Author | Sajan Varier |
| Views / uses | 0.0 / 53.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Legacy Design Management, Engineering Design Infrastructure & HPC, SubVersion (SVN), Published |

*This page is a read-only copy. Edits belong on the original.*

**SVN Authentication issue to run as cron job**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Engineering Design Infrastructure & HPC |
| **L2** | Engineering and User Services SME, L3: CAD/EE (Naveen Lokam) | **Service Offering** | SubVersion (SVN) |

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

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| N/A | - *JA - 11/12/2024 - Updated KB format.* |
