# RAB FAQs and Troubleshooting Guide

## Overview

The **Resource Allocation Booking (RAB)** tool lets you reserve compute boxes from the Resource Scheduler (RS) farm so you can use all of a box's resources for a scheduled period. This guide helps you use RAB and fix common problems yourself, without admin access. If a problem needs an administrator, it tells you what to send in a ticket.

## Quick Troubleshooting

<span id="what-you-see"></span><span id="what-to-do"></span>

| What you see | What to do |
| --- | --- |
| Error: could not connect to -1 | See . Submit a ticket to fix your location. |
| Error: could not connect to .[domain].analog.com | RAB is not supported at your site. See . |
| Error: unable to authenticate with public key (when searching) | Submit a ticket. See . |
| RS jobs are running on my reserved box | This is expected in some cases. See . |
| My job stays pending on an MBD host | See . |
| My reservation did not start or end on time | See . |
| I got a warning email about my idle reservation | See . |
| I am running out of quota | See . |
| rlogin says "Connection reset by peer" | Use `ssh` instead. See . |

## Before You Reserve

Make sure you need a reservation, and choose a box that suits your job.

- When you connect with ssh, the login message shows the machine's CPUs and frequency. Each thread uses a core, and a faster CPU, for example above 3.3 GHz, runs jobs faster.
- Watch CPU and memory with `htop`. If memory runs out, swap is used and your runtime increases a lot, so avoid that. If all cores are busy, concurrent jobs on the same machine can slow each other down.
- If your own machine is not powerful enough, use [RS](https://cad.analog.com/tools/rs) or RAB ([rab.eng.analog.com](https://rab.eng.analog.com/)).
- EDA licenses are limited, so check your license usage, for example for orphaned jobs.

## Making Reservations

### How far in advance can I reserve?

You can reserve boxes in the current quarter and the next quarter.

### Can I make reservations at other sites?

Not by default. Submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and state the reason. You can still be added to reservations made by other owners at any site.

### Which boxes can I reserve?

To list the boxes RS considers available for you to reserve in RAB, run:

```
bload -available <your_unix_id>
```

A box is available when it is not closed, not dashed out, not user restricted, not conspicuously low on resources, not owned, and running no jobs or only dispensable jobs. Not every box in the output is a RAB box.

### Can anyone still send jobs to a box I reserved?

No. RAB schedules boxes that are closed off from the RS farm so you can use all of the box's resources during your reservation. In a few cases RS jobs still appear. See .

## RAB Quota

### What is my RAB quota?

See the **My Profile** tab at [rab.eng.analog.com](http://rab.eng.analog.com/reservations.php). The default quota is **60 days per quarter**.

### What if I am running out of quota this quarter?

- To get more quota, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) with valid reasons.
- In some cases RAB lets you borrow from next quarter. For example, if a reservation starts this quarter and ends next quarter and your quota this quarter is not enough, RAB deducts the difference from next quarter.

## Idle Reservations

**What happens if I make a reservation and leave it idle?**

Each site has limited compute resources, and RAB pulls reserved boxes out of the compute farm. A RAB monitor warns you if a reserved box is not being used properly.

!!! info
    **Improper utilization** means less than **20%** of the system's resources are in use: either under 20% of CPU, or under 20% of memory consumed by all user jobs. An example is reserving a server for several days just to view a large layout.

<span id="when"></span><span id="what-happens"></span>

| When | What happens |
| --- | --- |
| First 4 days | You receive two reminder emails. Your reservation is not changed. Log in and run your jobs as planned, or cancel the reservation to release the resource. |
| Day 5 | You receive a third email warning that the reservation will be cancelled in 48 hours if the box is still not used properly. The server is reopened to the RS farm, but you can still log in and use it. If you log in and use the box, RAB detects it and makes the box dedicated to you again. |
| Day 7 | If the box is still not used properly, your reservation is cancelled. You receive an email, all your logins and processes are ended, and the box returns to the RS farm for the next reservation. |

!!! tip
    **Tip:** if you no longer need a box, cancel the reservation so others can use it.

## RS Jobs on a Reserved Box

**Why are there RS jobs running on my RAB box?**

This is **expected behavior**, not a bug. When your reservation starts, RS may not allow RAB to reserve the box, and the box stays open to the farm. RS does not release the box to RAB when it is:

- **User restricted:** access is limited to certain users.
- **Low on resources:** it is conspicuously short of resources.
- **Owned:** it belongs to a specific owner.
- **Running indispensable jobs:** jobs on it cannot be interrupted.

Options to relieve this:

- **Close the box to the farm** so no new jobs can be submitted to it. Jobs already running are not stopped.
- **Reserve a different box.** Check for another available box with the same resources and reserve that one instead.

note0b2ca11e326fpanel\_c1

These are proposed ways to relieve this behavior. The solution to be implemented has not been finalized and will be decided by management.

These are proposed ways to relieve this behavior. The solution to be implemented has not been finalized and will be decided by management.

## My Reservation Did Not Start or End

RAB monitors reservations, and support is alerted when a reservation stays in the starting or ending state for more than an hour. If your reservation still has not started, or you are still logged out or blocked after it should have ended, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and include:

- The box name and site.
- The reservation start and end date and time.
- What you see: not started, or not ended.
- Whether you can log in to the box.

Do not reboot the box yourself, because other people's jobs may be running on it.

## May Be Dedicated Hosts

MBD hosts let you run large jobs on RS machines without reserving them through RAB, so other jobs do not squash yours. For the full reservation process, see [Reserve-A-Box](#).

### Which jobs can run on an MBD host?

- The job must request the MBD resource and half or more of the cores, for example: `bsub -R "MBD==1" -nproc 6:12 ...`
- If an MBD host is not in use by a qualified job, it can run **dispensable** jobs.
- A job is dispensable if it was submitted as part of a multi-job `bsub` (see the `-a` option) with more jobs than 2 x `IMBALANCE_MIN_RUN` (default 20), or if its priority is below 3.
- When a qualified job is granted an MBD host, all dispensable jobs are migrated away.

### My job targeting a host stays pending

If you submit with `bsub -m <host>` and the host looks idle (shown with a + status in `bload`), but even a simple job stays in PEND, run `bjobs -l` and read the pending reason. Read multiple characters together, from right to left. For example `cY` means:

- **Y:** a host was excluded by `bsub -m` or by HOSTS on the queue.
- **c:** a potential host may be dedicated to a single job, which is the MBD case.

If you see this, the host is probably an MBD host. Resubmit with the MBD resource request shown above, or without `-m` so RS can choose another host. If it still stays pending, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) with the output of `bjobs -l`.

## Troubleshooting Errors

### Error: could not connect to -1

**Issue:** when you log in to RAB, you get *"Error: could not connect to -1. Please email rab@eng.analog.com for assistance."*

**Cause:** your location information in the RAB user database may be incorrect.

**Solution:** submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) to have your location corrected.

### Error: could not connect to .[domain].analog.com

**Issue:** when you log in to RAB, you get *"Error: could not connect to .[domain].analog.com. Please email rab@eng.analog.com for assistance."*

**Cause:** RAB is not supported at your site.

**Solution:** check the [Application Support Status](https://cad.analog.com/adi-sites/application-support-status) page for the sites where RAB is enabled. To have RAB set up at your site, contact your local ENGIS or submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

### Error: unable to authenticate with public key (when searching RAB)

**Issue:** when you search RAB, you get *"Error: unable to authenticate with public key. Please email rab@eng.analog.com for assistance."*

**Cause:** RAB cannot log in to your local site's RS server to check the status of boxes.

**Solution:** submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

### rlogin: Connection reset by peer

rsh and rlogin are disabled because they are not secure. Use `ssh` instead.

## Support

If you cannot resolve a RAB issue with this guide, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket). Include the exact error message, your site, your Unix ID, and the box name if there is one.

<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | FAQ and troubleshooting guide |
| **Related tool or process** | RAB, RS, MBD |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
