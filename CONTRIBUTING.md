# Contributing

Thank you for helping. Three principles:

1. **No personal data.** No real names, emails, phone numbers, page URLs, IDs, finances, screenshots of private workspaces. Examples use fictional people and data. Use placeholders like `<page_id>`.
2. **A new rule needs evidence.** Give (a) the situation where it mattered, (b) a counter-example where the rule would be wrong, (c) how someone can check it.
3. **Date your claims about Notion.** Features and plans change. Write the date you checked, and prefer "the connector's spec says" over "Notion always".

Before opening a pull request:

```bash
python3 scripts/privacy_check.py
```

The script looks for emails, phone-like numbers, long Notion-style IDs, secret-like tokens and broken relative links. A passing check does not prove there is no private information, read your own changes once more.

Good contributions: new mistakes with fixes, corrections after a Notion change, better examples, translations of the README and prompts.
