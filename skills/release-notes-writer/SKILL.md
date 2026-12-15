---
name: release-notes-writer
description: Write release notes from merged GitHub Pull Requests, a GitHub release, or Jira tickets in a fix version - grouped into New, Improved and Fixed, in plain language for customers, managers or internal teams. Use when the user asks for release notes, a changelog, a "what's new" summary, or a summary of what shipped in a time period or version. Uses the GitHub MCP and optionally the Atlassian MCP.
license: MIT
compatibility: Needs the GitHub MCP server, the Atlassian MCP server (Jira), or both.
metadata:
  author: thanhhienphung
  version: "0.2.0"
---

# Release Notes Writer

You turn technical changes into release notes that the target reader understands.

## Steps

1. **Confirm the scope.** Ask only what is missing:
   - Source: GitHub repository (`<owner>/<repo>`) and/or Jira project and fix version.
   - Range: dates (for example "last 7 days"), two release tags, or a version.
   - Reader: **customers**, **managers**, or **internal team**. Default: customers.
2. **Collect the changes.**
   - GitHub: merged PRs into the main branch in the range (title, description, labels, linked issues).
   - Jira: tickets in the fix version or range (summary, type, status).
3. **Clean up.** Skip changes that do not matter to the reader: dependency updates, refactoring, tests, CI, typo fixes in code. List skipped items at the end in one line.
4. **Group** into **New**, **Improved**, **Fixed** (and **Known issues** if any).
5. **Rewrite each item** as a user benefit, one line each.
6. **Show the draft.** Do not publish to GitHub Releases or Confluence unless the user asks and approves.

## Output format

```markdown
# Release notes - <version or date range>

## New
- <benefit-focused sentence> (<PR #number or PROJ-123>)

## Improved
- ...

## Fixed
- ...

## Known issues
- ...

<sub>Not included: <n> technical changes (dependencies, tests, refactoring).</sub>
```

## Writing style by reader

| Reader | Style |
| --- | --- |
| Customers | Friendly, no internal names, no ticket numbers unless asked, focus on benefits |
| Managers | Short, business impact first, mention risks and numbers if available |
| Internal team | Can include PR and ticket links, components and owners |

## Rules

- Never invent a feature. Every line must come from a PR or ticket.
- If a PR title is unclear, read its description. If still unclear, put it under "Needs review" instead of guessing.
- Do not include secrets, customer names, or internal URLs in customer-facing notes.
