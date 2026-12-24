# Why are there RS jobs running on my RAB box?

## Question

Why are there Resource Scheduler (RS) jobs running on my RAB box during my reservation?

## Answer

This is **expected behavior**, not a bug. When your RAB reservation starts, RS may not allow RAB to reserve the box, and the box stays open to the farm. This is noted on the RAB website.

## Why RS keeps a box open

RS does not release the box to RAB when the box is:

- **User restricted:** access to it is limited to certain users.
- **Low on resources:** it is conspicuously short of resources.
- **Owned:** it belongs to a specific owner.
- **Running indispensable jobs:** jobs on it cannot be interrupted.

## What you can do

- **Close the box to the farm** so that no new jobs can be submitted to it. Jobs already running are not stopped.
- **Reserve a different box.** Check for another available box with the same resources and reserve that one instead.

notepanel\_c1

Both options are proposed ways to relieve this behavior. The solution to be implemented has not been finalized and will be decided by management.

Both options are proposed ways to relieve this behavior. The solution to be implemented has not been finalized and will be decided by management.

## Need help?

If you need help with a RAB reservation, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

<span id="audience"></span><span id="user"></span>

<table data-layout="default"><tbody><tr><th><p><strong>Audience</strong></p></th><td><p>User</p></td></tr><tr><th><p><strong>Document Type</strong></p></th><td><p>FAQ</p></td></tr><tr><th><p><strong>Related tool or process</strong></p></th><td><p>RAB, RS</p></td></tr></tbody></table>

**On this page**

- [Question](#question)
- [Answer](#answer)
- [Why RS keeps a box open](#why-rs-keeps-a-box-open)
- [What you can do](#what-you-can-do)
- [Need help?](#need-help)
