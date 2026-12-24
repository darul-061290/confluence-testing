# RAB FAQs and Troubleshooting Guide

## Overview

The **Resource Allocation Booking (RAB)** tool lets you reserve compute boxes from the Resource Scheduler (RS) farm so you can use all of a box's resources for a scheduled period. This guide helps you use RAB and fix common problems yourself, without admin access. If a problem needs an administrator, it tells you what to send in a ticket.

## Quick Troubleshooting

<span id="what-you-see"></span><span id="what-to-do"></span>

<table ac:local-id="df9e3a536252" data-layout="default"><tbody><tr ac:local-id="52601cd537f1"><th ac:local-id="9b80e4a4e8d7"><p local-id="1072aff39be3">What you see</p></th><th ac:local-id="bf852d5ce5eb"><p local-id="e227a662c54d">What to do</p></th></tr><tr ac:local-id="5e81f92819c9"><td ac:local-id="f622beaa2f3c"><p local-id="5d09b6e9d6a1">Error: could not connect to -1</p></td><td ac:local-id="de4f466bf03c"><p local-id="37d1240959db">See <a href="#troubleshooting-errors">Troubleshooting Errors</a>. Submit a ticket to fix your location.</p></td></tr><tr ac:local-id="7b652826907b"><td ac:local-id="a41f0e223524"><p local-id="be27da223854">Error: could not connect to .[domain].analog.com</p></td><td ac:local-id="5c17913be253"><p local-id="bec0cd3213ae">RAB is not supported at your site. See <a href="#troubleshooting-errors">Troubleshooting Errors</a>.</p></td></tr><tr ac:local-id="f3a490f69845"><td ac:local-id="147214e03e2d"><p local-id="a2d595688f43">Error: unable to authenticate with public key (when searching)</p></td><td ac:local-id="3480a286c98d"><p local-id="8128664ca72a">Submit a ticket. See <a href="#troubleshooting-errors">Troubleshooting Errors</a>.</p></td></tr><tr ac:local-id="12058ffdca8d"><td ac:local-id="cf6bf36068b2"><p local-id="d0651972056e">RS jobs are running on my reserved box</p></td><td ac:local-id="97207bc3a537"><p local-id="27a4e2d90c7b">This is expected in some cases. See <a href="#rs-jobs-on-a-reserved-box">RS Jobs on a Reserved Box</a>.</p></td></tr><tr ac:local-id="51c637b3924d"><td ac:local-id="af4006060383"><p local-id="60318389934f">My job stays pending on an MBD host</p></td><td ac:local-id="b1fd8014d2b0"><p local-id="20403ebdd980">See <a href="#may-be-dedicated-hosts">May Be Dedicated Hosts</a>.</p></td></tr><tr ac:local-id="7548296c68b9"><td ac:local-id="aae2302188a6"><p local-id="48738ad53af3">My reservation did not start or end on time</p></td><td ac:local-id="9a46aa5ec4b8"><p local-id="9ba767a2ce82">See <a href="#my-reservation-did-not-start-or-end">My Reservation Did Not Start or End</a>.</p></td></tr><tr ac:local-id="2b8c5857acb0"><td ac:local-id="7c26c17e2c30"><p local-id="ff34c7579473">I got a warning email about my idle reservation</p></td><td ac:local-id="e71e8b4e8751"><p local-id="7d976c904939">See <a href="#idle-reservations">Idle Reservations</a>.</p></td></tr><tr ac:local-id="ab1bb51d9662"><td ac:local-id="1bd592a0186f"><p local-id="d96dd73c3c3f">I am running out of quota</p></td><td ac:local-id="133f5b86c375"><p local-id="d48d32834110">See <a href="#rab-quota">RAB Quota</a>.</p></td></tr><tr ac:local-id="9b1e5297ee76"><td ac:local-id="7f7afb6a941a"><p local-id="75c1e5bc3f61">rlogin says "Connection reset by peer"</p></td><td ac:local-id="e3375aceda24"><p local-id="38be19214fb8">Use <code>ssh</code> instead. See <a href="#troubleshooting-errors">Troubleshooting Errors</a>.</p></td></tr></tbody></table>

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

No. RAB schedules boxes that are closed off from the RS farm so you can use all of the box's resources during your reservation. In a few cases RS jobs still appear. See [RS Jobs on a Reserved Box](#rs-jobs-on-a-reserved-box).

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

<table ac:local-id="adcd6ce7a936" data-layout="default"><tbody><tr ac:local-id="4c378d2dce59"><th ac:local-id="b391a3eca186"><p local-id="1783e954c6e8">When</p></th><th ac:local-id="b083e611f094"><p local-id="e2694877ffad">What happens</p></th></tr><tr ac:local-id="4729a0e9698e"><td ac:local-id="935cf26ec932"><p local-id="d27115da1841">First 4 days</p></td><td ac:local-id="a15ef980acfe"><p local-id="22f190cd4308">You receive two reminder emails. Your reservation is not changed. Log in and run your jobs as planned, or cancel the reservation to release the resource.</p></td></tr><tr ac:local-id="d9a014e7d673"><td ac:local-id="78551615db39"><p local-id="3d3f3ea77e6e">Day 5</p></td><td ac:local-id="5ec575a7ba55"><p local-id="4535aa36fbd9">You receive a third email warning that the reservation will be cancelled in 48 hours if the box is still not used properly. The server is reopened to the RS farm, but you can still log in and use it. If you log in and use the box, RAB detects it and makes the box dedicated to you again.</p></td></tr><tr ac:local-id="64d9168db639"><td ac:local-id="50b51f548549"><p local-id="d47350a1a51f">Day 7</p></td><td ac:local-id="18232b96ed2d"><p local-id="640b553792a2">If the box is still not used properly, your reservation is cancelled. You receive an email, all your logins and processes are ended, and the box returns to the RS farm for the next reservation.</p></td></tr></tbody></table>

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

MBD hosts let you run large jobs on RS machines without reserving them through RAB, so other jobs do not squash yours. For the full reservation process, see Reserve-A-Box.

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

<table ac:local-id="913ab994fd82" data-layout="default"><tbody><tr ac:local-id="914e2286fea8"><th ac:local-id="28c06231e4ae"><p local-id="9ea2d70e4341"><strong>Audience</strong></p></th><td ac:local-id="dafbda36e38b"><p local-id="61a8ca42ad09">User</p></td></tr><tr ac:local-id="ac8a11d0ba16"><th ac:local-id="026748fb2d05"><p local-id="3ae4b8784210"><strong>Document Type</strong></p></th><td ac:local-id="23e93c5b2f3f"><p local-id="e878e5a8da1a">FAQ and troubleshooting guide</p></td></tr><tr ac:local-id="025a3ef3ac6d"><th ac:local-id="af1a5ff34416"><p local-id="400d86c247e6"><strong>Related tool or process</strong></p></th><td ac:local-id="e0dffe5d37c1"><p local-id="db6743fbacec">RAB, RS, MBD</p></td></tr><tr ac:local-id="8d4d01f1e745"><th ac:local-id="eef93527908d"><p local-id="a50171777907"><strong>Author</strong></p></th><td ac:local-id="12a78fc94767"><p local-id="5d0a0eb671f6">Praveen Futado</p></td></tr><tr ac:local-id="414d7291b7b0"><th ac:local-id="e7dcdeae2035"><p local-id="eada03fa6f05"><strong>Owner</strong></p></th><td ac:local-id="1b89ba7b76db"><p local-id="3cb8ecebdcf9">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Quick Troubleshooting](#quick-troubleshooting)
- [Before You Reserve](#before-you-reserve)
- [Making Reservations](#making-reservations)
- [RAB Quota](#rab-quota)
- [Idle Reservations](#idle-reservations)
- [RS Jobs on a Reserved Box](#rs-jobs-on-a-reserved-box)
- [My Reservation Did Not Start or End](#my-reservation-did-not-start-or-end)
- [May Be Dedicated Hosts](#may-be-dedicated-hosts)
- [Troubleshooting Errors](#troubleshooting-errors)
- [Support](#support)
