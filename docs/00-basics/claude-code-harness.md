# Claude Code: the agent harness

**Time:** about 10 minutes. **Level:** beginner.

> **In one sentence:** the AI **model** is the brain, and the **harness** is everything around the brain that lets it see your work, use tools, and act safely. **Model + harness = AI Agent.**

## Model vs harness

Anthropic's documentation describes Claude Code like this:

> "Claude Code is the layer around the model that provides the tools and manages the context the model sees. This surrounding layer is what the term **agentic harness** refers to."
> Source: [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)

A simple way to picture it:

| | The model (Claude) | The harness (Claude Code) |
| --- | --- | --- |
| Think of it as | A car engine | The rest of the car: steering, brakes, dashboard, seat belts |
| What it does | Reads text and decides what to do next | Gives the model tools, files and context, runs the tools, asks you for permission |
| On its own | Can only write text | Has nothing to think with |
| Together | **An AI Agent that can do real work** | |

This is why the **same model** feels very different in a normal chat and in Claude Code. The difference comes from the harness.

## The agent loop

The harness runs the model in a loop. The official docs name three phases: **gather context**, **take action**, and **verify results**. Claude repeats them until the task is done. You can stop it at any time.

```mermaid
flowchart LR
    You([You ask a question]) --> G["1. Gather context<br/>read files, pages, tickets"]
    G --> A["2. Take action<br/>use a tool: edit, search,<br/>call Jira or GitHub"]
    A --> P{"Permission<br/>needed?"}
    P -- "Yes" --> Y["You approve<br/>or say no"]
    Y --> V
    P -- "No" --> V["3. Verify results<br/>check the output"]
    V -- "Not done yet" --> G
    V -- "Done" --> R([Answer and summary])
```

## The main parts of the harness

| Part | What it is (simple words) | Where to learn more |
| --- | --- | --- |
| **Tools** | Built-in actions: work with files, search, run commands, use the web. | [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) |
| **Permission modes** | How much Claude can do without asking you. Press **Shift + Tab** to switch between modes such as *Manual* (asks first), *Accept edits*, *Plan* (only plans, no changes) and *Auto*. | [Permissions](https://code.claude.com/docs/en/permissions) |
| **CLAUDE.md** | A text file with your project rules. Claude reads it at the start of every session. | [Memory](https://code.claude.com/docs/en/memory) |
| **Context window** | Everything Claude can "see" right now: the chat, files, CLAUDE.md, loaded skills. When it gets full, Claude summarizes (compacts) it. Use `/context` to check and `/compact` to summarize. | [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) |
| **Checkpoints** | Claude saves a copy of files before it edits them. Press **Esc** twice to go back. (This does not undo changes in other systems, like a Jira ticket.) | [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) |
| **MCP** | Plugs that connect the harness to other tools: Jira, Confluence, GitHub, Google, Outlook. | [MCP](https://code.claude.com/docs/en/mcp) |
| **Skills** | Recipes the harness loads only when they are needed. | [Skills](https://code.claude.com/docs/en/skills) |
| **Plugins** | Packages of skills, MCP servers and commands that you install in one step. | [Plugins](https://code.claude.com/docs/en/discover-plugins) |
| **Hooks** | Small automatic rules, for example "run a check after every file edit". Mostly for technical users. | [Hooks](https://code.claude.com/docs/en/hooks) |
| **Subagents** | Helper agents that Claude can start for one focused job, so the main chat stays clean. | [Subagents](https://code.claude.com/docs/en/sub-agents) |

## Why this matters for a BA

- **You control safety through the harness.** The model suggests actions. The harness decides whether to ask you first. Stay in *Manual* mode until you trust a workflow.
- **Your team rules live in the harness.** Put your Jira project key, writing style and "always show a preview first" in `CLAUDE.md`.
- **MCP and Skills plug into the harness.** That is why one setup (see the next guides) gives the agent new powers without any coding.
- **Your knowledge transfers.** Other tools also have harnesses. MCP and Agent Skills are open standards, so the ideas in this playbook work in many AI tools, even if menus and commands differ.

## Try it

Start Claude Code and ask:

```text
Explain in simple words which tools you can use right now, which permission mode you are in, and what is loaded in your context.
```

Then press **Shift + Tab** and watch the mode name change at the bottom of the screen.

## Next step

[Glossary](glossary.md), [Connect Jira and Confluence](../01-jira-confluence/README.md), [Connect GitHub](../02-github/README.md)
