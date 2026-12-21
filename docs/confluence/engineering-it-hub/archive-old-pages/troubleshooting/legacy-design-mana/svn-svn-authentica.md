# [svn] SVN Authentication issue to run as cron job

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011352>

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

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Engineering Design Infrastructure & HPC |
| **L2** | Engineering and User Services SME, L3: CAD/EE (Naveen Lokam) | **Service Offering** | SubVersion (SVN) |

## Table of Contents

- [PURPOSE:](#mcetoc_1icfduio145)
- [Troubleshooting Guide](#mcetoc_1icfduio147)
  - [ISSUE:](#mcetoc_1icfqn9vks)
  - [CAUSE:](#mcetoc_1icfqn9vkt)
  - [SOLUTION:](#mcetoc_1icfqn9vku)
- [Related KBs](#mcetoc_1icfqm5k8k)
- [Version History](#mcetoc_1icfqm5k8l)

<span id="mcetoc_1icfduio145"></span>

# **PURPOSE:**

Fix SVN authentication issues when run as cron

<span id="mcetoc_1icfduio147"></span>

# Troubleshooting Guide

<span id="mcetoc_1icfqn9vks"></span>

## **ISSUE:**

After updating linux credentials scripts fail in SVN when run through cron.  SVN works on a terminal.

Username: svn: E170001: Unable to connect to a repository at URL ...

svn: E170001: OPTIONS of .... authorization failed: Could not authenticate to server: rejected Basic challenge

<span id="mcetoc_1icfqn9vkt"></span>

## **CAUSE:**

Kerberos principal is not updated on the system running cron

<span id="mcetoc_1icfqn9vku"></span>

## **SOLUTION:**

On the system that is running cron job – login and run below and enter password / 2fa  
  
svn info <svn url>  ( eg. svn info [https://adisvn.adsdesign.analog.com/svn/plutus/trunk)](https://adisvn.adsdesign.analog.com/svn/plutus/trunk)  
  
then test the crontab

<span id="mcetoc_1icfqm5k8k"></span>

<span id="mcetoc_1icfqm5k8l"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| N/A | - *JA - 11/12/2024 - Updated KB format.* |
