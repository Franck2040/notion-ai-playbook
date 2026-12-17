# Notion AI Playbook

A small, open **skill and rulebook for AI assistants that work inside Notion**. It teaches an AI to organize a workspace carefully instead of making a mess: audit first, plan, build in small steps, test, then report honestly.

Français : voir [README.fr.md](README.fr.md).

## The problem it solves

AI assistants connected to Notion tend to repeat the same mistakes: they create pages nobody asked for, copy data into several places, put emoji everywhere, add buttons that do nothing, overwrite pages they could not fully read, and announce "done" without testing.

This repository gives an assistant a clear workflow and a list of mistakes to avoid, written from real sessions.

## Quick start

1. Give your assistant the link to this repository, or copy the prompt from [prompts/start-here.md](prompts/start-here.md).
2. Say what you want in one sentence ("see today's tasks and late invoices on one page").
3. Check the plan it proposes before it changes anything.

## What is inside

| Path | Content |
|---|---|
| [skills/notion-workspace-organizer/SKILL.md](skills/notion-workspace-organizer/SKILL.md) | The skill: five hard rules and a five-step workflow |
| [references/01-mistakes-to-avoid.md](skills/notion-workspace-organizer/references/01-mistakes-to-avoid.md) | The mistakes list, with what to do instead |
| [references/02-information-architecture.md](skills/notion-workspace-organizer/references/02-information-architecture.md) | One source of truth, linked views, home page, safe migration |
| [references/03-visual-design.md](skills/notion-workspace-organizer/references/03-visual-design.md) | Icons, color, covers, text, mobile |
| [references/04-notion-mcp-field-notes.md](skills/notion-workspace-organizer/references/04-notion-mcp-field-notes.md) | Current Notion connector syntax, limits and pitfalls |
| [references/05-proof-and-reporting.md](skills/notion-workspace-organizer/references/05-proof-and-reporting.md) | Honest wording and the delivery report |
| [references/06-acceptance-tests.md](skills/notion-workspace-organizer/references/06-acceptance-tests.md) | Tests to pass before saying "done" |
| [references/07-selling-templates.md](skills/notion-workspace-organizer/references/07-selling-templates.md) | Extra rules for templates that are shared or sold |
| [templates/](skills/notion-workspace-organizer/templates) | Audit sheet, plan, delivery report |
| [examples/chaos-to-cockpit.md](examples/chaos-to-cockpit.md) | A complete fictional before and after |
| [prompts/start-here.md](prompts/start-here.md) | Copy-paste prompts, including a "stop and repair" prompt |

## Design philosophy in four lines

- Data first, decoration last.
- One source of truth, many views.
- Never claim more than you tested.
- The user's taste beats the defaults in this repository.

## Scope and limits

- It is guidance, not a Notion template and not an installable component library.
- Notion changes often. `references/04-notion-mcp-field-notes.md` states the date it was checked. If the live tool description disagrees, trust the tool and open an issue.
- No personal data is in this repository and none should be added. Run `python3 scripts/privacy_check.py` before contributing.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: a new rule needs a real situation, a counter-example, and a way to check it.

## Licence

MIT, see [LICENSE](LICENSE).
