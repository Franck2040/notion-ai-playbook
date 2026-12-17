# Mistakes to avoid

Each item says what goes wrong, why it hurts, and what to do instead. They come from real sessions where an AI agent built or reorganized Notion workspaces.

## A. Honesty and proof

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Saying "done" after one successful write | A saved value proves a save, not a working flow | Re-read the object, run a real use case, report the state you reached |
| A text or link called "New task" that creates nothing | The user clicks, nothing is added, trust is gone | Real button, or honest label "Open tasks" plus a manual to-do for the user |
| Promising a button that recolors the workspace, switches dark mode, or translates the pages | Notion does not offer this natively | Explain the real options (manual icon colors, preferences, two linked pages) |
| Treating a mockup, a diagram or a plan as a built system | The user thinks the work exists | Label it "mockup" or "plan" |
| Repeating another agent's "it works" | Second-hand claims are often wrong | Check the current state yourself |
| Inventing numbers on a dashboard ("+200 users", "5h saved") | Fake proof destroys credibility | Only real computed values, or clearly marked sample data |
| Checking only desktop | Many people open Notion on a phone | Test the narrow layout or say "mobile not tested" |

## B. Destroying or losing data

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| `replace_content` on a page that contains subpages or databases | Missing `<page>` or `<database>` tags can delete them | Use targeted edits; if you must replace, keep every child tag exactly as fetched, never force `allow_deleting_content` without a yes |
| Deleting "empty" or "test" pages because they look useless | They may be templates, links targets or someone's draft | List them, ask, or move them to a clearly named holding page |
| Renaming a property or a status option casually | Formulas, rollups, filters, automations and templates can break | Search dependencies first, rename in one planned step, test afterwards |
| Moving or merging dozens of pages in one go | No way to find what changed | Small batches, a change log, originals kept until checked |
| Editing the user's reference or "do not touch" workspace | Trust broken, possible loss | Work in a draft or a copy; ask before touching anything you were told to protect |
| Calling a migration complete because titles were copied | Attachments, versions, relations and images may be missing | Compare against the original: inventory, then comparison |

## C. Structure

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Same data copied into several databases | Contradictions, double entry | One source of truth, many linked views |
| Checklists on a "Today" page that are not tasks in the database | Ticking there changes nothing elsewhere | Use a filtered view of the real tasks |
| Home page made of six big boxes that only link to other pages | Looks tidy, helps with nothing | Show real, filtered data and one capture action first |
| One endless table with every row and 15 columns | Nobody can decide anything | Filtered views, few visible properties, "see all" link |
| Folders inside folders inside folders | Things get lost, clicking fatigue | Max three levels for navigation, use search and relations |
| One database per tiny topic | Dozens of near-empty databases | One database with a Type or Area property, until it really needs splitting |
| No inbox for quick capture | Ideas never get written down | One Inbox database or view with only a title required |
| No archive, or archive means delete | History is lost or the workspace clogs | Archive status + filtered out of daily views, nothing deleted |
| Percent complete on a project with zero tasks | Shows 0% or an error and misleads | Show "no tasks yet", or hide the formula in that case |
| Free-text tags that multiply ("urgent", "Urgent!", "URGENT") | Filters stop working | Select or multi-select with a short fixed list |
| Ambiguous dates ("Date" only) | Cannot tell scheduled from due | Name them: Scheduled, Due, Done on |

## D. Visual design

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Emoji in front of every title and link as decoration | Visual noise, not consistent, hard to scan | One consistent icon family (native Notion icons), or no icon |
| Random cover photos or gradients to "fill the space" | Pushes content down, looks generic | No cover, or one cover with a reason |
| Coloring every block | Color stops meaning anything | Color only to mark status or category |
| Gray or pale text for important information | Hard to read, bad contrast | Normal text color for what matters |
| Blue as the default for everything | Generic look | Pick an accent that fits the purpose, keep a small palette |
| Marketing slogans and motivational quotes inside the workspace | Takes space, adds nothing | Short, plain labels |
| Columns side by side that become unreadable on a phone | Mobile order is wrong | Think about the one-column reading order first |
| External widgets (clock, weather) as the main content | Can break, track, slow down | Optional, small, never the only thing on the first screen |

## E. Process

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Building before reading the existing workspace | You rebuild what exists, you duplicate | Audit first |
| Not asking what the user wants to do with it | Pretty but useless result | One question about the concrete outcome |
| Writing Markdown or HTML from memory | Unknown tags become literal text | Read the connector's current spec resource |
| Giant single calls that create everything | One error ruins all, hard to debug | Small steps, read each result |
| Ignoring `warnings`, `truncated`, `unknown_block_count` | You overwrite content you could not see | Read them, stop if the page was not fully read |
| Retrying the identical failing call | Wastes time and quota | Change something or report the blocker |
| Building in the live workspace first | Visible mess, hard to undo | Draft page or copy first |
| Ignoring the user's plan limits | A feature that needs a paid plan silently fails | Ask or check the plan before promising automations, charts, or advanced views |

## F. Privacy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Real names, emails, finances or notes in a public repo, template or screenshot | Cannot be taken back once published | Fictional sample data only |
| Publishing a page to the web to "show" it | Anyone with the link can read it | Ask first, remove sharing after |
| Putting private page URLs or IDs in public documentation | Leaks workspace structure | Use placeholders like `<page_id>` |
| Storing secrets (API tokens, passwords) in Notion pages the agent writes | Pages get shared by accident | Never write secrets into pages |
