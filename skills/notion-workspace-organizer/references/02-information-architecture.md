# Information architecture

## 1. Start from questions, not from pages

Write the five questions the user asks most often. Examples: "What must I do today?", "Where is that document?", "Which invoices are late?", "What is the next step on project X?". Each question becomes a **view** on a **database**. A page layout comes after.

## 2. One source of truth per kind of data

| Kind of data | Lives in | Seen elsewhere through |
|---|---|---|
| Tasks | Tasks database | Linked views (today, by project, waiting) |
| Projects | Projects database | Linked views, relation from tasks |
| Notes and references | Notes database (Type, Area, Source) | Linked views by area |
| People or clients | Contacts database | Relation from projects, tasks, notes |
| Quick ideas | Inbox (a view of Notes or Tasks with a status "To sort") | Daily review view |

A page that "shows" tasks must show a **linked view** of the Tasks database, never typed copies.

## 3. Properties that earn their place

Keep the visible properties to what drives a decision. A good default for tasks:

- Name (title)
- Status (Not started, In progress, Waiting, Done)
- Scheduled (date you plan to do it) and Due (date it must be done) as two separate fields
- Project (relation)
- Priority (optional, three levels at most)

Everything else can exist but stays hidden in most views.

## 4. Relations and rollups

- Relation both ways when you need to navigate both ways (Task to Project, Project to Tasks).
- A rollup can count open tasks per project. Handle the empty case: a project with no tasks should not display a misleading percentage.
- Test relations on at least two records, not one.

## 5. Navigation

- Maximum three levels deep for anything the user opens daily.
- A short list of entry points (5 to 7 max) is enough. The rest is reached by search, relations and linked views.
- Archive is a **status or a filtered view**, not a place where things disappear.
- Settings, maintenance notes and source databases go at the bottom in a toggle, out of the daily path.

## 6. The home page (cockpit)

Order for the first screen, desktop and mobile:

1. What needs attention now (today, overdue, next event).
2. One capture action (add to Inbox).
3. Active work (current projects, next steps).
4. Navigation to the rest.

If the home page is only links, it is a site map, not a cockpit. Replace links by live filtered views where it helps.

## 7. Migration without loss

For each source item write a destination or "kept in place". Three different proofs, do not mix them:

1. **Exists**: the source is still reachable.
2. **Indexed**: a record in the new structure points to it with correct properties.
3. **Fully migrated**: every list, image, attachment, version and relation was compared with the original.

Keep the original until proof 3 is done and the user agrees.

## 8. Changing the structure later

Before renaming or deleting a property, status or database, search for what depends on it: formulas, rollups, filters in views, templates, buttons, automations, linked views on other pages. Write the dependency list in the maintenance note.
