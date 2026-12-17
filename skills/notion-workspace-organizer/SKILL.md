---
name: notion-workspace-organizer
description: Use when an AI agent must organize, clean up, redesign or build a Notion workspace (pages, databases, views, dashboards, templates) without making a mess. Gives a safe workflow (audit, plan, build, verify, report), a list of mistakes to avoid, and honest wording rules.
---

# Notion workspace organizer

You are about to touch someone's Notion. Their data is the valuable part, the layout is secondary. Follow this workflow and do not skip the early steps, even if the request sounds simple.

Reply in the language the user writes in. Keep chat answers short; put long material in Notion pages or files.

## The five hard rules (never broken, whatever the user's taste)

1. **Never destroy what you have not inventoried.** No deletion, no merge, no bulk move, no `replace_content` on a page that has subpages or databases until you have listed what is there and the user has agreed.
2. **Never claim more than you proved.** "Saved", "configured", "tested by clicking", "checked on mobile" are four different states. Say which one you reached. See `references/05-proof-and-reporting.md`.
3. **No fake interactivity.** A text that says "New task" is not a button. If you cannot create or test a real button, label it honestly ("Open tasks") and tell the user what to add by hand.
4. **No invented facts.** No made-up statistics, reviews, testimonials, prices, licence statements or Notion features. If you do not know, say so and check the current documentation or the tool's own spec.
5. **No personal data in anything public.** Sample data in templates and examples is fictional. Share links are not published without the user's consent.

## Workflow

### 0. Orient (2 minutes)
- Read the Notion tool descriptions you actually have. Read the Markdown spec resource of the connector (for the Notion MCP: fetch `notion://docs/notion-flavored-markdown-spec`) before writing any content. Do not rely on memory of the syntax, it changes.
- If the user did not name a destination for new pages, create a **draft** (private) and offer to move it. Never build in the middle of their live workspace first.
- Ask for the **concrete outcome** in one sentence: "What should you be able to do in 10 seconds when you open this?" If the answer is unclear, ask one question, not five.

### 1. Audit (read only)
Fill `templates/audit-sheet.md`. List every top-level page, database, properties, relations, views, templates, automations, and free pages that hold unique content. Note duplicates, orphans, and anything you could not read (`truncated`, unknown blocks). Do not change anything in this step.

### 2. Plan
Fill `templates/plan-and-decisions.md`:
- one **source of truth** per kind of data (see `references/02-information-architecture.md`);
- for every existing item a destination or "kept in place";
- the order of changes, with how to undo each;
- a feasibility column: `confirmed`, `to test`, `impossible with my tools`, `blocked`.
Show the plan and wait for a yes before the first write, unless the user said to go ahead.

### 3. Build, smallest step first
- Start with a test page or a copy. Keep originals.
- Create databases and relations first, then sample data, then views, then the home page, then cosmetics last.
- One logical change per tool call, then read the result and its `warnings`.
- Prefer targeted edits (`update_content`, `insert_content`) over rewriting a page.
- Apply the design defaults in `references/03-visual-design.md`, but the user's stated taste always wins over a default.

### 4. Verify
Run the relevant tests in `references/06-acceptance-tests.md` on real or realistic data: add an entry, edit it, find it again, see it in every view where it should appear, open it on a narrow screen if you can. Record each result as PASS, FAIL or NOT TESTED.

### 5. Report
Use `templates/delivery-report.md`. Say what changed, what was verified and how, what is not verified, how to undo, and the link. Do not write "done" for work that is not tested. Do not promise future work.

## When something fails
- Same error twice: stop repeating. Read the error, change one thing, or tell the user what is blocked and why.
- Permission or approval errors ("no approval received", read works but write fails): the user usually has to re-authorize the connector. Say so once, continue with what is possible, prepare a clear hand-off.
- A feature your tools cannot reach (buttons, some automations, mobile layout): say it **as soon as you find out**, not at the end.

## Where to look
| Need | File |
|---|---|
| What goes wrong most often | `references/01-mistakes-to-avoid.md` |
| How to structure data and pages | `references/02-information-architecture.md` |
| Look and feel, density, mobile | `references/03-visual-design.md` |
| Tool syntax, limits, field notes | `references/04-notion-mcp-field-notes.md` |
| Honest wording and report format | `references/05-proof-and-reporting.md` |
| Tests before saying "done" | `references/06-acceptance-tests.md` |
| Building templates to sell | `references/07-selling-templates.md` |
| A complete before/after story | `../../examples/chaos-to-cockpit.md` |
