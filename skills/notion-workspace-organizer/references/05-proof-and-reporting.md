# Proof and reporting

## 1. Words that mean different things

| Say this | Only when |
|---|---|
| **Planned** | It is described, nothing was written |
| **Created** | The write call succeeded |
| **Saved / read back** | You fetched it again and the content or properties match |
| **Configured** | A setting, relation, view or form has the intended definition (visible when read back) |
| **Tested by clicking** | You ran the real action in the interface and saw the result |
| **Checked on mobile** | You looked at it at a phone width or on a phone |
| **Done** | Everything the user asked for is created, read back, tested, and the limits are written down |

Never write "it works" for something that is only "configured".

## 2. Feasibility check before promising

For each operation fill a small table:

| Operation | Tool that can do it | Rights and plan | How I can test it | Status |
|---|---|---|---|---|
| Add a property | update data source | edit access | fetch the schema | confirmed |
| Create a view | create view | edit access | fetch the view | confirmed |
| Make a button | none found | unknown | click in the interface | impossible with my tools |
| Mobile layout | none | n/a | phone or narrow window | to test |

Statuses: `confirmed`, `to test`, `impossible with my tools`, `blocked`. Continue with the confirmed items, tell the user about the others immediately.

## 3. Delivery report

Use this shape (see `templates/delivery-report.md`):

1. **Changed**: what exists now that did not before, with links.
2. **Verified**: what you checked and how (read back, test entry, clicked, mobile).
3. **Not verified**: what you did not or could not check.
4. **Blocked**: what failed or is out of reach, and why.
5. **Undo**: how to go back (originals kept at..., change log at...).
6. **Hand-off**: manual steps left for the user, if any.

Keep it short. A list is fine here because the reader will scan it.

## 4. Change log

For every significant change keep one line: date, what, where, how to undo. Put it in a page the user can open, not only in chat.

## 5. Statements from other agents

Another agent's report is a lead, not a proof. Re-check the current state before relying on it.
