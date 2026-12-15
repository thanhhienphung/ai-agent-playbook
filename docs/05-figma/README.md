# Figma

Connect your AI Agent to **Figma**, so it can read screens, list fields and states, check a design against a user story, and even add notes or update text in the design (after you approve).

## What a BA can do

| Task | Example |
| --- | --- |
| Read a screen | "Describe the selected screen. List every field, button and message." |
| Write a screen spec | Fields, rules, states (empty, loading, error) and open questions, ready for Confluence |
| Check design vs story | "Does this screen cover all acceptance criteria of PROJ-123?" |
| Add notes to the design | Add Figma annotations with business rules, after you approve the text |
| Update text | Replace placeholder text, or fix the same wording on many screens |
| Map the user flow | Turn prototype links into a clear flow diagram |

## Two ways to connect

| | **Official Figma MCP server** | **Talk to Figma** (community) |
| --- | --- | --- |
| Made by | Figma | Community project [grab/cursor-talk-to-figma-mcp](https://github.com/grab/cursor-talk-to-figma-mcp) (MIT) |
| How it works | Figma hosts the server (`https://mcp.figma.com/mcp`) | Runs on **your computer**: an MCP server + a small local server + a Figma plugin |
| Limits | **Starter plan, or View / Collab seat: up to 20 tool calls per month.** Full / Dev seat on a paid plan: 200 per day (Professional) up to 600 per day (Enterprise) | No Figma MCP limits, because it does **not** use Figma's MCP server (it talks to your open file through a plugin) |
| Can change designs | Yes, on paid plans (beta) | Yes: text, notes, frames, colors, layout and more |
| Skills | The official Claude Code plugin installs Figma's skills | No skill files. It has built-in **MCP prompts** (design recipes). Use our [`figma-screen-spec`](../../skills/figma-screen-spec/SKILL.md) skill with it. |
| Setup | 2 minutes | About 15 minutes (needs a terminal) |
| Best for | Teams with paid Figma Dev or Full seats | Free Figma plans, View seats, or heavy daily use |

*Limits from Figma's [Rate limits & access](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/) page, checked on 15/12/2026. Figma may change them.*

> [!NOTE]
> **Why is Talk to Figma not limited?** The 20 calls per month limit is for Figma's own MCP server. Talk to Figma uses a different path: a Figma **plugin** reads and changes the file you have open, and passes the data to the agent on your computer. Normal Figma rules still apply: you can only change files you are allowed to edit.

## Which one should I use?

```mermaid
flowchart TD
    A[Do you have a Dev or Full seat<br>on a paid Figma plan?] -->|Yes| B[Official Figma MCP<br>simple setup]
    A -->|No, or not sure| C[Talk to Figma<br>no monthly limit]
    B --> D{Hit the daily limit<br>or need more edit tools?}
    D -->|Yes| C
```

## Guides

1. [Set up Talk to Figma](setup-talk-to-figma.md) (also shows the official option)
2. [Prompts for BAs](prompts-for-ba.md)

## Before you start

- [Claude Code is installed](../00-basics/install-claude-code.md).
- A Figma account. The free plan works with Talk to Figma.
- Your company allows AI tools on its designs. Ask your manager if you are not sure.
