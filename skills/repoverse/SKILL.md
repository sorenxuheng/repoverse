---
name: repoverse
description: Build an interactive 3D star map and guided code tour of a Git repository, with optional offline commit snapshots. Use for visual onboarding, codebase exploration, RepoVerse or 仓库星图.
---

# RepoVerse

Identify the target Git root and current HEAD. This tool reads committed trees, excluding working changes. If the user wants an explanation, inspect the relevant code and tests before drafting a route through the project.

For a guided tour, choose a short sequence of actual tracked files from entry point to implementation and tests. Write a UTF-8 JSON object mapping each repository-relative path to a short note in the user's language. Preserve reading order. Explain a concrete behavior and what to follow next. Treat inferred imports as leads, and verify them against code before claiming a relationship.

Run Python 3.10+ with Git on PATH. Resolve the script from this skill folder. Choose a new output path.

    python scripts/export.py /path/to/repo atlas.html --tour notes.json

Omit --tour for a plain map. For historical comparisons add --history N (1–20, default 1). Older snapshots can contain deleted names. The HTML embeds paths, sizes, commit hashes, matched declarations, import names and any supplied notes. Review those before sharing. No repository upload is required.

Open the file in a modern browser. Check that the title and count match the intended tree, and inspect at least one tour stop. For large maps explain that the initial view samples files and search reaches the rest. Deliver the HTML and a concise reading route. Distinguish projected orbits from code relationships. Only the selected file's dashed links represent inferred imports.
