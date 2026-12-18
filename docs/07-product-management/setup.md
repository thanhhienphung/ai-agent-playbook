# Set up the product management plugin

**Time:** about 10 minutes, plus 2 minutes for each tool you connect. **Level:** beginner.

After this guide, Claude Code has the 8 product management skills from Anthropic, and is connected only to the tools you choose.

**Steps:**

- [Step 1: Add the marketplace](#step-1-add-the-marketplace)
- [Step 2: Install the plugin](#step-2-install-the-plugin)
- [Step 3: Check what was installed](#step-3-check-what-was-installed)
- [Step 4: Connect only the tools you use](#step-4-connect-only-the-tools-you-use)
- [Step 5: Test it](#step-5-test-it)
- [Add your team's context](#add-your-teams-context)
- [Update, turn off or remove](#update-turn-off-or-remove)

## Before you start

- [ ] [Claude Code installed](../00-basics/install-claude-code.md). Check with `claude --version`.
- [ ] You know how to open a terminal: **PowerShell** on Windows, **Terminal** on macOS.

> [!NOTE]
> **Claude app users (Cowork):** these plugins are built for Claude Cowork first. Install them from [claude.com/plugins](https://claude.com/plugins/) and follow the steps there. This guide covers Claude Code.

## Step 1: Add the marketplace

A **marketplace** is a list of plugins. Anthropic's list lives in the GitHub repository `anthropics/knowledge-work-plugins`.

In your terminal, run:

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
```

You should see:

```text
Successfully added marketplace: knowledge-work-plugins (declared in user settings)
```

*Inside Claude Code you can type the same thing as a slash command: `/plugin marketplace add anthropics/knowledge-work-plugins`.*

## Step 2: Install the plugin

```bash
claude plugin install product-management@knowledge-work-plugins
```

You should see:

```text
Successfully installed plugin: product-management@knowledge-work-plugins (scope: user)
```

`scope: user` means the plugin works in every folder on your computer.

If Claude Code is open, close it and start it again with `claude`, so it loads the new plugin.

## Step 3: Check what was installed

```bash
claude plugin details product-management@knowledge-work-plugins
```

You should see 9 skills (the 8 skills plus the `brainstorm` command) and 16 MCP servers:

```text
Skills (9)  brainstorm, competitive-brief, metrics-review, product-brainstorming, roadmap-update, sprint-planning, stakeholder-update, synthesize-research, write-spec
MCP servers (16)  slack, linear, asana, monday, clickup, atlassian, notion, figma, amplitude, amplitude-eu, pendo, intercom, fireflies, google calendar, gmail, similarweb
```

The same command shows the **token cost**. The plugin adds about 700 tokens to every session, and each skill loads its full text (about 800 to 4,500 tokens) only when it runs. That is small, so you can keep it installed.

## Step 4: Connect only the tools you use

The plugin brings 16 MCP servers, but **none of them can read anything until you sign in**. Connect only what you need.

1. Start Claude Code with `claude`.
2. Type `/mcp` and press **Enter**.
3. Select a server from the plugin, for example **plugin:product-management:notion**, then choose **Authenticate**.
4. Your browser opens. Sign in to that tool and click **Allow** or **Accept**.
5. Go back to the terminal. The server should now show as **connected**.

What you will see in `/mcp` before you sign in (tested on 18/12/2026):

| Status | Servers | What it means |
| --- | --- | --- |
| **Needs authentication** | Most servers | Normal. It stays off until you sign in. You can leave it like this. |
| **Not configured** | `gmail`, `google calendar` | These are empty slots. Use the Google connectors from the [Google Workspace guide](../03-google-workspace/README.md), or the [Microsoft 365 guide](../04-microsoft-365/README.md) for Outlook. |
| **Failed to connect** | `asana` | Asana's sign-in did not work with this setup when we tested it. If you need Asana, check the plugin's repository for updates. |

### Tips for BAs

| Tool | Advice |
| --- | --- |
| **Jira and Confluence** | If you already set up the [Atlassian plugin](../01-jira-confluence/setup-mcp.md), **do not** sign in to `plugin:product-management:atlassian`. One Atlassian connection is enough. The skills work with any connected project tracker. If you do not have Atlassian yet, signing in here is a quick way to get it. |
| **Figma** | This is Figma's official MCP server, with its [call limits](../05-figma/README.md#two-ways-to-connect). If you use Talk to Figma, leave this one off. |
| **Slack, Notion, Linear, Intercom, Fireflies** | Connect them if your team uses them. They help `stakeholder-update` and `synthesize-research` find context. |
| **Amplitude, Pendo, Similarweb** | Mostly for product analytics. Ask your product or data team before you connect. |

> [!WARNING]
> When you sign in, the agent gets **your** access in that tool. Connect work tools only if your company allows it, and never paste passwords or customer personal data into the chat.

## Step 5: Test it

Start with a request that changes nothing. Type this in Claude Code:

```text
/product-management:write-spec Customers want to download their order history as a CSV file.
Ask me your questions first. Do not create anything in Jira or Confluence.
```

You should see: the agent asks about the user problem, target users, success metrics and constraints. Then it writes a PRD with problem statement, goals, non-goals, user stories, requirements (P0, P1, P2) with acceptance criteria, success metrics and open questions.

You do not have to type the slash command every time. You can also **just ask** ("Write a spec for CSV export of order history"), and Claude picks the skill.

To see the full list of skills again, run the command from Step 3.

## Add your team's context

The skills are generic. They become much better when Claude knows how **your** team works. Add a few lines to the `CLAUDE.md` file in your project folder (see the [Glossary](../00-basics/glossary.md)):

```markdown
## Product context
- Jira project key: PROJ. Confluence space: PRODUCT.
- Our PRD template has these sections: Background, Scope, User stories, Business rules, Open questions.
- Write acceptance criteria as Given, When, Then.
- Stakeholder updates go to the Head of Product every Friday. Keep them under 200 words.
```

Do not edit the plugin files themselves. An update would replace your changes. If your team needs its own version, the [cowork-plugin-management](https://github.com/anthropics/knowledge-work-plugins/tree/main/cowork-plugin-management) plugin helps you build one, or see [the ba-skills plugin guide](../ba-skills-plugin.md).

## Update, turn off or remove

| I want to | Command |
| --- | --- |
| Get the latest list of plugins | `claude plugin marketplace update knowledge-work-plugins` |
| Update the plugin | `claude plugin update product-management@knowledge-work-plugins` |
| Turn it off for a while | `claude plugin disable product-management@knowledge-work-plugins` |
| Turn it on again | `claude plugin enable product-management@knowledge-work-plugins` |
| Remove it | `claude plugin uninstall product-management@knowledge-work-plugins` |

All five commands were tested on 18/12/2026 with Claude Code 2.1.352.

## More plugins for BAs in the same marketplace

The same marketplace has other plugins from Anthropic. Install them the same way, with `claude plugin install <name>@knowledge-work-plugins`.

| Plugin | Skills a BA may like |
| --- | --- |
| `operations` | `process-doc`, `change-request`, `risk-assessment`, `status-report`, `vendor-review`, `runbook` |
| `design` | `user-research`, `research-synthesis`, `ux-copy`, `design-handoff`, `accessibility-review` |
| `enterprise-search` | `search`, `digest`, `knowledge-synthesis`: one question across email, chat and documents |
| `productivity` | `task-management`, `memory-management`: daily tasks and remembering your work context |
| `data` | `write-query`, `analyze`, `build-dashboard`, `validate-data` |

*Skill lists checked in the repository on 18/12/2026.*

## Common problems

| Problem | Fix |
| --- | --- |
| `Plugin not found` | Add the marketplace first (Step 1). Check the spelling: `product-management@knowledge-work-plugins`. |
| The `/product-management:` commands do not appear | Close Claude Code and start it again. Then run `claude plugin list` and check that the plugin shows **enabled**. |
| I see Jira tools twice | You have Atlassian from two plugins. Sign out of one in `/mcp`, or see [I see the same tools twice](../troubleshooting.md#i-see-the-same-tools-twice). |
| A server shows **Needs authentication** | Normal until you sign in. Sign in only if you need that tool. |
| The spec does not use my Jira or Confluence content | Check in `/mcp` that a project tracker or knowledge base is **connected**. Or paste the page link and say "read this page first". |

More help: [Troubleshooting](../troubleshooting.md).

## Sources

- [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (Apache-2.0): install commands and plugin list
- [product-management plugin](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management): skills, commands and connectors
- [Claude Code plugins](https://code.claude.com/docs/en/plugins): official documentation

## Next step

[Prompts for BAs](prompts-for-ba.md)
