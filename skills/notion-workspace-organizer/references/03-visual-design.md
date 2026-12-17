# Visual design

These are **defaults** that produce a calm, readable workspace. If the user states a different taste, follow the user. The only non-negotiable parts are readability, honesty, and mobile order.

## 1. Principles

- Clarity before decoration. Every visual element answers "what does this help me decide or do?".
- Few colors with meaning. Color marks status or category, not mood.
- Density that fits one screen. The first screen shows the working information without scrolling on a small laptop.
- One idea per block.

## 2. Icons

- Prefer **native Notion icons** from one family and one accent color (for the Notion MCP, icon identifiers look like `icons/<name>_<color>` and are returned by fetch).
- Emoji used as a decorative substitute for an icon is the most common cause of a "generic AI template" look. If the user likes emoji, keep them consistent and rare.
- Pick icons by function and keep the same one for the same action across the workspace: add, back, open, edit, search, archive, delete.
- Do not duplicate the icon in the title (no leading emoji in the title when the page icon already shows it).

## 3. Color

- A light, neutral base plus **one accent** chosen for the space (not automatically blue). Add a second or third color only when it carries a meaning (alert, category, status).
- Use color attributes on the whole block (`color="gray_bg"` etc.), not scattered colored words.
- Do not put important information in pale gray text.
- Check the result in light and in dark mode if the user uses both.
- Do not promise a one-click recolor of the whole workspace. Notion does not offer it natively.

## 4. Covers and images

- No cover is a valid choice. A cover costs vertical space.
- If you use one, there must be a reason (identity of the space, orientation). Check how it crops on a phone.
- Never use an image you do not have the right to use, especially in something that will be shared or sold.

## 5. Text

- Short, plain labels. Say what the thing is or does.
- No slogans, no motivational quotes, no decorative sentences.
- Same word for the same thing everywhere ("Tasks", not "Tasks / To-dos / Actions").
- Action labels start with a verb or a plus sign: "Add task", "Open projects".

## 6. Layout

- Use columns only when the content really reads side by side. Define the one-column order for phones first.
- Tabs and toggles are for secondary material, not for hiding the main action.
- Lists for short actions, boards for pipelines, galleries for visual items, calendars for time-based work. A table with many columns belongs on a specialized page, not on the home page.
- Open records in a side or center peek when possible so the user keeps context.

## 7. Mobile

Check these on a narrow screen or say that you could not:

- Where are capture, today's tasks and the next event?
- Do columns stack in a sensible order?
- Are tap targets large enough?
- No horizontal scrolling that the user does not expect.

## 8. Quick anti-template tests

1. Replace the real data with six generic titles. If the home page looks just as good and just as useless, the design is superficial.
2. Remove colors and covers. Can the user still find the actions?
3. Remove icon labels. Is the meaning still clear from context?
4. Open it on a phone. Is the first screen useful?
5. Read the statuses. Is "To review" clearly different from "Verified"?
