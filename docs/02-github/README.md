# GitHub with an AI Agent

## Why should a BA care about GitHub?

GitHub is where developers keep the code and talk about changes. As a BA, you often need to know:

- **What is being built right now?** → open Pull Requests (PRs)
- **What was released?** → merged PRs and releases
- **What problems are reported?** → issues

Reading code is hard. An AI Agent connected to GitHub can **read it for you and explain it in plain English**:

- "Explain PR #42 for a non-technical reader. Which screens does it change?"
- "List what was merged this week and write release notes for customers."
- "Does PR #42 cover all the acceptance criteria in PROJ-123?" (with Jira connected too)

We use the **official GitHub MCP Server** from GitHub: [github/github-mcp-server](https://github.com/github/github-mcp-server).

## Before you start

- [ ] A **GitHub account**, and access to the repositories you want to read.
- [ ] [Claude Code installed](../00-basics/install-claude-code.md).
- [ ] 15 minutes to create a token safely (we show you how).

## Choose your option

```mermaid
flowchart LR
    T["Step 1<br/>Create a GitHub token"] --> E["Step 2<br/>Save it as an<br/>environment variable"]
    E --> A["Option A (recommended)<br/>Official GitHub plugin"]
    E --> B["Option B<br/>Manual .mcp.json file"]
```

| Option | Best for | Guide |
| --- | --- | --- |
| **A. Official GitHub plugin** | Most people. One command. | [Setup MCP → Option A](setup-mcp.md#option-a-official-github-plugin-recommended) |
| **B. Manual `.mcp.json`** | Sharing the setup with a team in one folder | [Setup MCP → Option B](setup-mcp.md#option-b-manual-mcpjson-file) |

> [!NOTE]
> **Claude app users:** the Claude app can attach files from a GitHub repository to a chat. For full agent actions (read PRs, create issues), use Claude Code as shown here. GitHub's own notes on Claude apps are in the [official install guide](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-claude.md).

## Guides in this section

1. [Set up the GitHub MCP](setup-mcp.md)
2. [Set up Skills for GitHub](setup-skills.md)
3. [Prompts for BAs](prompts-for-ba.md)
