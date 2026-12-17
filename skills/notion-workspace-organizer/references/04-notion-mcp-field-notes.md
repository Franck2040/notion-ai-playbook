# Notion connector (MCP) field notes

Checked against the Notion MCP tool descriptions and Markdown spec on **2026-12-17**. Tools and syntax change. When this file and the live tool description disagree, the live description wins, and you should note the difference for the maintainers.

Tool names below are the ones of the official Notion MCP (`notion-fetch`, `notion-create-pages`, ...). Other clients may prefix them differently.

## 1. Read before you write

- Read the Markdown spec: `notion-fetch` with `id: notion://docs/notion-flavored-markdown-spec`. Do not invent syntax.
- Read the view configuration spec before creating views: `notion://docs/view-dsl-spec`.
- Fetch a page or database before changing it. For a database, the fetch gives the `collection://...` data source URL and the exact property names.
- In a fetch result, check `truncated`, `unknown_block_count` and `unknown_block_ids`. If part of the page was not read, you are not allowed to overwrite it.

## 2. Writing pages

- The page title goes in `properties.title`, not in the content.
- Outside a database the only allowed property is the title.
- Other HTML tags than those listed in the spec (`<div>`, `<details>`, `<mark>`, `<small>`...) are saved as literal text.
- Useful blocks from the spec: `<callout icon="..." color="...">`, `<toggle heading="h2" color="...">`, `<columns><column ratio="50">`, `<tabs><tab icon="...">`, `<table fit-page-width="true" header-row="true">`, `<table-of-contents />`, `<database url=... inline="true">`, `<page url=...>`.
- Color a whole block with its `color` attribute (`gray`, `brown`, `orange`, `yellow`, `green`, `blue`, `purple`, `pink`, `red`, and `_bg` variants for background).
- Nested content: children follow a blank line inside the container tag. Plain `<h1>` to `<h4>` have no children. For collapsible sections use `<toggle heading="h2">`.
- Old syntax such as `## Title {toggle="true"}` or `{color="orange"}` after headings appeared in earlier sessions. Do not reuse it, use the tag forms of the current spec.
- Use native mentions for pages, people and dates, not plain text. Use normal Markdown links for external URLs.
- Folders cannot be created from Markdown.
- Always put code in fenced blocks.

## 3. Updating pages safely

- Prefer `update_content` (search and replace with the smallest unique `old_str`) and `insert_content` (add blocks at a position, e.g. after an anchor).
- `replace_content` rewrites the whole page. If the new content leaves out an existing `<page>` or `<database>` tag, the subpage or database would be deleted. The tool refuses unless `allow_deleting_content` is true. Show the list to the user and ask. Do not retry with `true` on your own.
- Icon, cover and properties can be updated alone with `update_properties`.
- `allow_async`: updates may return an async task. Wait for it to succeed before depending on the result.
- Do not fetch just to verify an update that returned no warnings, but do fetch when a later step needs the exact saved state, or when there were warnings.

## 4. Databases and rows

- Create databases with `notion-create-database` using a SQL-like `CREATE TABLE` schema, or the canonical types `tasks`, `projects`, `skills`.
- Before adding rows, fetch the database, then use its `collection://` URL as `data_source_id`. Never put a database ID where a page ID is expected.
- Property value formats that trip people up:
  - Dates are split: `date:Due:start`, optional `date:Due:end`, `date:Due:is_datetime` (0 or 1).
  - Checkbox: `__YES__` or `__NO__`.
  - Numbers are numbers, not strings.
  - Relations are arrays of page URLs or IDs.
  - A property literally named `id` or `url` must be written `userDefined:id` or `userDefined:url`.
- Option names in select properties cannot contain commas.
- Self-relations need two steps: create the database first, then add the relation with `update_data_source`.

## 5. Views

- Create views with `notion-create-view` (table, board, list, calendar, timeline, gallery, form, chart, map, dashboard). Give exactly one placement: `database_id` (new tab on the database), `parent_page_id` (linked view inside a page), or `dashboard_view_id`.
- Typical configuration directives: `FILTER`, `SORT BY`, `GROUP BY`, `SHOW`, `CALENDAR BY`, `TIMELINE BY`, `CARD SIZE`, `COVER`, `ICON`.
- The linked view on the home page should point at the same data source as the source database.
- Field note (observed in practice, re-check): rewriting a `<database>` tag through a page content update can reset the view of that linked database. Create and configure views last, and avoid rewriting the surrounding page content afterwards.

## 6. Buttons, forms, automations

- The Markdown spec does not list a button block. Buttons, and some automations, may be unreachable through this connector. Do not claim to have created or tested one unless you did it in the Notion interface and clicked it.
- If you cannot build the real thing: use an honest link label, and give the user a short manual checklist ("add a Button block that creates a page in Inbox").
- A form view can be created with `notion-create-view` (type `form`). Creating the form is not the same as testing a submission. Submit a test entry and read the resulting row.

## 7. Permissions and errors

- Reading can work while writing is refused ("no approval received" style errors). The connector usually has to be re-authorized by the user in their settings. Say it once, clearly, and continue with what you can do.
- Some tools need a paid plan or specific rights (verification, some views, automations). Check, do not assume.
- Create pages in `draft` mode if the user gave no destination. Draft pages are private at workspace level; tell the user and offer to move them.

## 8. Using a browser agent for what the connector cannot do

Field notes from earlier work, to confirm in each environment:

- Build structure through the connector first (pages, databases, relations, sample data), and adjust visual details in the browser last.
- Open pages by their direct URL from the Notion web app and avoid cross-domain redirects during uploads.
- Give the browser agent short, targeted tasks (one section at a time). Long scripts can time out.
- Look at screenshots of the top, middle and bottom of the page before saying a step succeeded.
- A browser session uses far more quota than API calls. Use it only for what the API cannot do.

## 9. Things not to promise

- A native switch that changes the whole workspace theme or recolors every icon.
- Automatic translation of page text.
- Custom CSS or JavaScript inside Notion pages. HTML can only be shown through an uploaded attachment and an `<embed>`.
- A clock, weather or counter that works without an external embed.
