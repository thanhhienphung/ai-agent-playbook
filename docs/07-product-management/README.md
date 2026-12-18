# Product management plugin for BAs

Anthropic publishes a free **product-management** plugin in its [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) repository (Apache-2.0). It turns Claude into a product partner that can **write a spec or PRD, synthesize research, write stakeholder updates, plan a sprint, update a roadmap, compare competitors and review metrics**.

Most of this is daily BA work. This section shows how to install the plugin in Claude Code, which parts to connect, and how to use each skill in BA work.

## What is inside

![Inside the product-management plugin: eight skills such as write-spec and stakeholder-update, and MCP connectors grouped by category, such as project tracker, knowledge base and design](../../assets/images/pm-plugin.svg)

| Part | What you get |
| --- | --- |
| **8 skills** | `write-spec`, `synthesize-research`, `stakeholder-update`, `sprint-planning`, `roadmap-update`, `competitive-brief`, `metrics-review`, `product-brainstorming` |
| **1 command** | `/brainstorm`: a thinking partner that challenges your idea before you write it down |
| **16 MCP connectors** | Slack, Linear, Asana, monday.com, ClickUp, Atlassian (Jira and Confluence), Notion, Figma, Amplitude (two regions), Pendo, Intercom, Fireflies, Similarweb, and empty slots for Google Calendar and Gmail |

*Checked on 18/12/2026 with Claude Code 2.1.352 and plugin version 1.2.0, using `claude plugin details product-management@knowledge-work-plugins`. Anthropic may add or rename skills later.*

The connectors are **optional**. You sign in only to the tools you use. With no tool connected, the skills ask you to paste or describe the information instead, so they still work. The plugin README says it simply: "Without them, provide context manually."

## Which skill for which BA task

| BA task | Skill | You give it | You get |
| --- | --- | --- | --- |
| Turn an idea or a request into a requirements document | `write-spec` | A problem statement, notes, or a Confluence page | A PRD: problem, goals, non-goals, user stories, requirements (P0, P1, P2) with acceptance criteria, success metrics, open questions |
| Make sense of interviews, surveys and tickets | `synthesize-research` | Interview notes, survey results, support tickets | Themes ranked by how often and how strongly they appear, with evidence, personas and opportunities |
| Report status to managers, the team or customers | `stakeholder-update` | Type and audience, for example "weekly, for leadership" | A status update with Green, Yellow or Red status, progress, decisions, risks and next steps |
| Prepare a sprint with the team | `sprint-planning` | Backlog, team members, days off | A sprint plan: capacity, sprint backlog, risks, definition of done, key dates |
| Change priorities or dates | `roadmap-update` | The change, for example "the payment API is 3 weeks late" | An updated Now, Next, Later roadmap with priorities (RICE or MoSCoW) and dependencies |
| Compare with other products | `competitive-brief` | Competitors or a feature area | A feature comparison table, strengths, gaps and what it means for your product |
| Explain the numbers | `metrics-review` | A period and the metrics, or a dashboard export | Trends, comparison with targets, and recommended actions |
| Explore a problem before writing a spec | `/brainstorm` and `product-brainstorming` | A topic or an idea | Questions, options, assumptions to test, and the cheapest test to run first |

## How it fits with the other guides

| You already use | How it works together |
| --- | --- |
| [Atlassian plugin](../01-jira-confluence/README.md) | `write-spec` writes the PRD. Then Atlassian's `spec-to-backlog` creates the Epic and tickets in Jira. |
| [ba-skills plugin](../ba-skills-plugin.md) | `write-spec` gives the full document. `user-story-writer` gives detailed stories with Given, When, Then criteria for each P0 requirement. |
| [Figma](../05-figma/README.md) | `write-spec` looks for related designs when a design tool is connected. If you use Talk to Figma, leave the plugin's `figma` connector off and ask the agent to read the screen with Talk to Figma. |
| [Google Workspace](../03-google-workspace/README.md) or [Microsoft 365](../04-microsoft-365/README.md) | Use those connectors for email and calendar. The plugin's Gmail and Google Calendar slots are empty. |

## Before you start

- [ ] [Claude Code installed](../00-basics/install-claude-code.md), and you know how to open a terminal.
- [ ] A Claude account that includes Claude Code, signed in (see the [install guide](../00-basics/install-claude-code.md)).
- [ ] Optional: an account for each tool you want to connect, for example Jira or Notion.

> [!IMPORTANT]
> The plugin reads and writes in your tools **with your permissions**. Check your company's rules before you connect work tools or paste customer data. Start with read-only prompts, and always ask the agent to show you the result before it changes anything.

## Guides in this section

1. [Set up the plugin](setup.md): install, connect tools, check, update and remove.
2. [Prompts for BAs](prompts-for-ba.md): copy-paste prompts for each skill and full workflows.

## Sources

- [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (Apache-2.0): the marketplace and the 11 plugins built by Anthropic
- [product-management plugin README](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management)
- [CONNECTORS.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/CONNECTORS.md): tool categories and other tools that work
