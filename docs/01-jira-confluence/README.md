# Jira and Confluence with an AI Agent

Connect your AI Agent to **Jira** (tickets) and **Confluence** (documents). Then you can ask things like:

- "Summarize the *Checkout v2* spec page and list the open questions."
- "Create 5 stories in project PROJ from these meeting notes."
- "Which bugs in PROJ are still open and have high priority?"

We use the **official Atlassian Rovo MCP Server** from Atlassian: [atlassian/atlassian-mcp-server](https://github.com/atlassian/atlassian-mcp-server). It runs in Atlassian's cloud, and you sign in with your browser (OAuth), so you do not need to create any token.

## Before you start

- [ ] An **Atlassian Cloud** site, for example `your-company.atlassian.net`, with Jira and/or Confluence.
- [ ] Your normal Atlassian login. The agent can only see and do what **your account** can.
- [ ] For Claude Code: [Claude Code installed](../00-basics/install-claude-code.md).

> [!IMPORTANT]
> Your company's Atlassian admin may need to **allow** the Atlassian MCP Server or AI tools first. If sign-in fails with a permission or IP message, ask your Atlassian admin. See [Troubleshooting](../troubleshooting.md#atlassian-permission-or-ip-error).

## Choose your option

```mermaid
flowchart TD
    Q{"Do you use Claude Code<br/>(the terminal)?"}
    Q -- "No, I use the Claude app" --> A["Option A<br/>Claude app connector"]
    Q -- "Yes" --> B["Option B (recommended)<br/>Atlassian plugin<br/>= MCP + Skills in one step"]
    Q -- "Yes, but I only want MCP" --> C["Option C<br/>Manual: claude mcp add"]
```

| Option | Best for | Gives you | Guide |
| --- | --- | --- | --- |
| **A. Claude app connector** | Non-technical users, no terminal | MCP | [Setup MCP → Option A](setup-mcp.md#option-a-claude-app-no-terminal) |
| **B. Atlassian plugin** | Claude Code users (recommended) | MCP + ready-made Skills | [Setup MCP → Option B](setup-mcp.md#option-b-claude-code-with-the-atlassian-plugin-recommended) |
| **C. Manual MCP** | People who want full control | MCP only | [Setup MCP → Option C](setup-mcp.md#option-c-claude-code-manual-mcp-only) |

## Guides in this section

1. [Set up the Atlassian MCP](setup-mcp.md)
2. [Set up Atlassian Skills](setup-skills.md)
3. [Prompts for BAs](prompts-for-ba.md)

## Using Jira or Confluence Server / Data Center?

The official server above is for **Atlassian Cloud**. For self-hosted Jira or Confluence, a popular community option is [sooperset/mcp-atlassian](https://github.com/sooperset/mcp-atlassian) (MIT license). It needs more technical setup. Read its README and ask your IT team before you use it.
