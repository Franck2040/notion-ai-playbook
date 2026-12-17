#!/usr/bin/env python3
"""Basic privacy and link check for this repository.

Usage: python3 scripts/privacy_check.py [--extra-terms "word1,word2"]

Looks for emails, phone-like numbers, Notion-style 32-hex IDs, secret-like tokens,
private Notion URLs, and broken relative Markdown links. Extra terms (for example
your own name) can be passed to be searched case-insensitively.
A pass does not prove the repository is free of private information.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules"}
TEXT_EXT = {".md", ".txt", ".json", ".py", ".yml", ".yaml", ""}

PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone": re.compile(r"(?<!\d)(?:\+?\d[\d .-]{8,}\d)(?!\d)"),
    "notion id (32 hex)": re.compile(r"\b[0-9a-f]{32}\b", re.I),
    "notion id (uuid)": re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I),
    "private notion url": re.compile(r"https?://(?:www\.)?notion\.(?:so|site)/\S+", re.I),
    "secret-like token": re.compile(r"\b(?:ghp_|github_pat_|sk-|secret_|ntn_|xox[abp]-)[A-Za-z0-9_\-]{10,}"),
    "ip address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
}
LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")


def iter_files():
    for p in ROOT.rglob("*"):
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS) and p.suffix in TEXT_EXT:
            yield p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--extra-terms", default="", help="comma separated words to search for")
    args = ap.parse_args()
    extra = [t.strip() for t in args.extra_terms.split(",") if t.strip()]
    problems = []

    for f in iter_files():
        rel = f.relative_to(ROOT)
        if rel.as_posix() == "scripts/privacy_check.py":
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        for name, pat in PATTERNS.items():
            for m in pat.finditer(text):
                s = m.group(0)
                if name == "ip address" and s.startswith(("0.", "127.")):
                    continue
                if name == "phone" and len(re.sub(r"\D", "", s)) < 9:
                    continue
                problems.append(f"{rel}: {name}: {s[:60]}")
        for t in extra:
            if re.search(re.escape(t), text, re.I):
                problems.append(f"{rel}: extra term: {t}")
        if f.suffix == ".md":
            for m in LINK.finditer(text):
                target = m.group(1)
                if re.match(r"^[a-z]+:", target):
                    continue
                if not (f.parent / target).resolve().exists():
                    problems.append(f"{rel}: broken link: {target}")

    if problems:
        print("Problems found:")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: no obvious personal data, secrets or broken relative links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
