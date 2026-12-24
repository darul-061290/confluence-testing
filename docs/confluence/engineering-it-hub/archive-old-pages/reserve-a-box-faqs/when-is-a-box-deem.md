# When is a box deemed reservable by RS?

## Question

When does Resource Scheduler (RS) consider a box available to reserve in RAB?

## Answer

To list the boxes RS considers available for you to reserve in RAB, run:

```
bload -available <your_unix_id>
```

A box is deemed available when it meets all of these conditions:

- It is **not closed**.
- It is **not dashed out**.
- It is **not user restricted**.
- It is **not conspicuously low on resources**.
- It is **not owned**.
- It is running **no jobs, or only dispensable jobs**.

notepanel\_c1

Not every box in the `bload -available` output is a RAB box, so a listed box may not appear in RAB.

Not every box in the `bload -available` output is a RAB box, so a listed box may not appear in RAB.

## Related

If RS jobs are running on a box you reserved, see [Why are there RS jobs running on my RAB box?](../why-are-there-rs-j.md)

## Need help?

If you need help with RAB or RS, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

<span id="audience"></span><span id="user"></span>

<table data-layout="default"><tbody><tr><th><p><strong>Audience</strong></p></th><td><p>User</p></td></tr><tr><th><p><strong>Document Type</strong></p></th><td><p>FAQ</p></td></tr><tr><th><p><strong>Related tool or process</strong></p></th><td><p>RAB, RS</p></td></tr></tbody></table>

**On this page**

- [Question](#question)
- [Answer](#answer)
- [Related](#related)
- [Need help?](#need-help)
