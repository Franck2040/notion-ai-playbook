# Acceptance tests

Run the ones that apply, on real or realistic data. Mark each PASS, FAIL or NOT TESTED, with a one-line observation. "Planned" never counts as "passed".

## Core tests

| # | Test | Pass when | Typical failure |
|---|---|---|---|
| 1 | **First visit, 30 seconds.** Someone who has never seen the workspace opens the home page. | They find where to add a task and where to see what is next, without scrolling or reading a manual | They must open several pages first |
| 2 | **Quick capture.** Add "idea" with only a title. | Entry is saved in the Inbox, with its creation date, and appears in "To sort" | Creation blocked until many properties are filled |
| 3 | **One record, many views.** Create a task linked to a project, schedule it, mark it done. | The same record appears in the project view and today view, leaves the open-tasks view when done, history kept | Copies that diverge, decorative checkbox |
| 4 | **Find it later.** Look for an old note knowing only its topic. | Search or a filter finds it, with source and context | Old content archived without metadata or deleted |
| 5 | **Relations.** Open a project, change a linked task. | Status is consistent in project view and home view | Project is just a link to notes |
| 6 | **Rename safety.** Rename a status option on a copy. | Filters, formulas and views still work, or the dependency list was updated | Silent breakage |
| 7 | **Empty and error states.** Project with no tasks, task with no date. | Nothing misleading (no fake 0% or error values) | `NaN`, empty boxes, wrong totals |
| 8 | **Mobile.** On a phone width, capture a note, find today's tasks, change a status. | Readable first screen, usable controls, no unexpected horizontal scroll | Desktop layout squeezed into a phone |
| 9 | **Data preserved.** Compare with the audit sheet. | Every source item has a destination or "kept in place", originals reachable | Missing items |
| 10 | **Hand-over.** Give the short guide to someone else. | They complete the frequent tasks without help | They ask what each part is for |

## Extra tests for buttons, forms, automations

- Click the button on a test record. Read the created or changed record. Check no duplicate appears on a double click.
- Submit the form with realistic values. Read the row: are all properties filled as intended?
- For a recurring task: complete it, check exactly one next occurrence, undo on the test record.
- Write down the plan or rights each one needs.

## Extra tests for templates that will be shared or sold

- Duplicate the template into a fresh workspace on the lowest plan the buyer might have. Do the tests above there.
- Remove all private data and check no private link remains (page mentions, files, comments).
- Confirm every image and icon can legally be redistributed.

## Result table to paste in the report

| Test | Result | Observation |
|---|---|---|
| 1 First visit | PASS / FAIL / NOT TESTED | |
| 2 Quick capture | | |
| ... | | |
