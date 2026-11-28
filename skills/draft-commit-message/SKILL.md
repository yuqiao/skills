---
name: draft-commit-message
description: Draft a Git commit message from staged changes or a user-specified diff. Use when asked for a commit title, commit message, or 提交说明.
---

# Draft a commit message

Use the diff or revision range the user specifies. Otherwise, inspect `git diff --cached --stat` and `git diff --cached`. If the index is empty, report that there are no staged changes. If the request allows a working-tree draft, use `git status --short` to identify candidate files, inspect the relevant unstaged or untracked changes, and label the scope explicitly. If there are no changes in scope, report that there is nothing to summarize.

Follow the repository's documented commit rules. If none are documented, use recent commit subjects (`git log -8 --format=%s`) as a guide when they show a consistent convention. Follow the user's requested language and format when supplied.

Write one subject that captures the main change. Add a short body when the diff or user context supports a reason, migration step, or other consequence that the subject cannot convey. Base the draft on the selected changes and any context the user provided.

Return the message as a copyable draft. Drafting leaves the index and commit history untouched.
