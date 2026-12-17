# Example: from chaos to a working home page

Fictional person, fictional data. A freelance photographer who keeps everything in Notion.

## Before

- 14 top-level pages: "Notes", "Notes 2", "Ideas", "Clients", "Clients old", "Todo", "Todo this week", "Invoices", "Projects", "Random", "Planner", "Home", "Home v2", "Untitled".
- Tasks written as checkboxes in six different pages. Ticking one changes nothing elsewhere.
- A home page made of six colored boxes, each a link to another page.
- Emoji in front of every title, a different cover on every page.
- Two databases of clients with slightly different properties.

## What the user said they need

"When I open Notion in the morning I want to see what I shoot or deliver today, which invoices are late, and add an idea in two seconds."

## Step 1. Audit (read only)

Result of the audit sheet, summarized:

| Finding | Detail |
|---|---|
| Duplicates | Two client databases, 31 and 12 rows, 9 clients appear in both |
| Orphans | "Untitled", "Random" hold one useful list each |
| Unique content | "Ideas" has 40 notes with no dates, "Planner" has a shooting checklist not found elsewhere |
| Not readable | One page was truncated, 3 blocks unknown, marked "do not overwrite" |
| Plan | Free plan, so no paid automations |

## Step 2. Plan (shown and approved)

- Sources of truth: **Clients**, **Projects** (shoots), **Tasks**, **Invoices**, **Inbox**.
- Merge the two client databases into one on a **copy**, keep the old ones until compared.
- Migration map: each of the 14 pages has a destination, or "kept in place" (the truncated page).
- Home page first screen: today's tasks, late invoices, one capture entry, then navigation.

| Operation | Status |
|---|---|
| Databases, relations, views | confirmed |
| "New idea" button creating an Inbox entry | to test, may need manual creation in the interface |
| Phone layout | to test |

## Step 3. Build

Order: test page, databases and relations, fictional sample rows, views, home page, cosmetics.

Home page structure (desktop). Phone shows the same blocks in one column in this order.

```text
Today                      | Late invoices
(Tasks, scheduled today    | (Invoices, due date past,
 or overdue, not done)     |  not paid, with days late)

Inbox: add an idea         | Next shoot
(real button or honest     | (Projects, date >= today,
 link "Open Inbox")        |  first row)

Navigation (5 entries): Clients, Projects, Invoices, Notes, Archive
Maintenance (toggle, bottom): source databases, settings, change log
```

Design choices: one accent color, native icons of one family, no cover, plain labels.

## Step 4. Verify

| Test | Result | Observation |
|---|---|---|
| First visit, 30 seconds | PASS | Tester found "add idea" and today's list without scrolling |
| Quick capture | PASS | Title-only entry lands in Inbox with creation date |
| One record, many views | PASS | Task visible in project and today views, gone when marked done |
| Empty project | FAIL then fixed | Showed "0%", now shows "No tasks yet" |
| Button creates an Inbox entry | NOT TESTED | No tool to create or click it, manual step given to the user |
| Phone | NOT TESTED | No phone access in this session |

## Step 5. Report (what the user received)

- **Changed**: new structure under a draft page "Studio (new)", home page, five databases. Old pages untouched.
- **Verified**: items marked PASS above.
- **Not verified**: the button, the phone layout.
- **Undo**: nothing old was deleted or moved. Delete "Studio (new)" to go back.
- **Hand-off**: add one Button block "Add idea" to the Inbox section (steps in two lines), then check on the phone.

## What this example shows

- The audit found content that would have been lost in a "clean up".
- The plan listed what was impossible before promising it.
- The report separates proven from unproven.
