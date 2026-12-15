# Google Workspace with an AI Agent

Connect your AI Agent to **Gmail**, **Google Calendar**, **Google Drive**, **Google Docs**, **Google Sheets** and **Google Slides**. Then you can ask things like:

- "Summarize the emails from the client about the Checkout project this week."
- "Find the latest BRD in Drive and list the open questions."
- "Read our requirements tracker sheet and show rows with no owner."
- "Find a 1-hour slot next week for a workshop with the product team."

## Two ways to connect

```mermaid
flowchart TD
    Q{"What do you need?"}
    Q -- "The easy way<br/>(most people)" --> A["Option A (recommended)<br/>Claude connectors for Google<br/>Claude app + Claude Code"]
    Q -- "My IT team wants its own<br/>Google Cloud project and OAuth app" --> B["Option B (advanced)<br/>Google's official<br/>Workspace MCP servers"]
```

| Option | Best for | You need | Guide |
| --- | --- | --- | --- |
| **A. Claude connectors** | Most people. No terminal. | A Claude account and a Google account | [Setup → Option A](setup.md#option-a-claude-connectors-for-google-recommended) |
| **B. Google Workspace MCP servers** | IT teams that want full control, or other AI tools | A Google Cloud project and an OAuth client | [Setup → Option B](setup.md#option-b-googles-official-workspace-mcp-servers-advanced) |

> [!TIP]
> **Claude Code users:** if you sign in to Claude Code with your Claude account, the connectors you add in the Claude app (Option A) are **automatically available** in Claude Code. You do not need to set them up twice.

## Before you start

- [ ] A **Google account**. For a company account, your Google Workspace admin may need to allow the Claude app first (see the setup guide).
- [ ] A **Claude account**. On Team or Enterprise plans, an Owner may need to turn on the Google connectors for your organization.
- [ ] Read your company's rules about AI and email or document data.

## Guides in this section

1. [Set up Google connectors and MCP](setup.md)
2. [Prompts for BAs](prompts-for-ba.md)
