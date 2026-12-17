# Copy-paste prompts

Replace the parts in `<brackets>`. Works with any AI that can read a GitHub repository and use a Notion connector.

## English

```text
Read this repository first: <URL of this repository>
Start with skills/notion-workspace-organizer/SKILL.md, then references/01-mistakes-to-avoid.md.

Task: <for example "reorganize my Notion so I can see my tasks and projects on one home page">.

Rules for this session:
- Audit first and change nothing until I approved your plan.
- Work in a draft page or a copy, never delete or move my existing pages without asking.
- Tell me what you verified and what you could not verify. Do not say "done" for something not tested.
- If something is impossible with your tools (for example buttons), tell me immediately.
```

## Français

```text
Lis d'abord ce dépôt : <URL du dépôt>
Commence par skills/notion-workspace-organizer/SKILL.md, puis references/01-mistakes-to-avoid.md.

Tâche : <par exemple « réorganiser mon Notion pour voir mes tâches et mes projets sur une seule page d'accueil »>.

Règles pour cette session :
- Fais d'abord un audit et ne change rien avant que j'aie validé ton plan.
- Travaille dans une page brouillon ou une copie, ne supprime et ne déplace jamais mes pages existantes sans me demander.
- Dis-moi ce que tu as vérifié et ce que tu n'as pas pu vérifier. Ne dis pas « terminé » pour ce qui n'est pas testé.
- Si quelque chose est impossible avec tes outils (par exemple les boutons), dis-le-moi tout de suite.
```

## If the AI has been making a mess already

```text
Stop changing my Notion. Read <URL of this repository>, especially
skills/notion-workspace-organizer/references/01-mistakes-to-avoid.md.

Then, without changing anything:
1. List every page and database you created or modified in this conversation, with links.
2. Tell me which of the mistakes in that file you made.
3. Propose a repair plan with an undo for each step, and wait for my yes.
```

## Installing it as a skill

- **Claude Code / agents that use `.claude/skills`**: copy the folder `skills/notion-workspace-organizer` into your project's `.claude/skills/` (or your user-level skills folder).
- **Other assistants**: paste the content of `SKILL.md` into the custom instructions, and give the link of the repository for the `references/` files.
- **Notion**: create a page with the content of `SKILL.md` and ask your assistant to use it. Notion lets you mark reusable instructions as a skill, check the current Notion documentation for how.
