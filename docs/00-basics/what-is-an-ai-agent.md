# What is an AI Agent?

> **In one sentence:** an AI Agent is an AI assistant that can **do work for you** in your tools, not only **talk** about it.

## Chatbot vs AI Agent

| | Chatbot (normal AI chat) | AI Agent |
| --- | --- | --- |
| What it does | Answers questions with text | Plans steps and takes actions |
| Can it open your Jira ticket? | No. You copy and paste. | Yes, through a connector (MCP) |
| Can it create a Confluence page? | No. It gives you text to paste. | Yes, after you approve |
| Example | "Write a user story for login." | "Read the spec page in Confluence, write user stories, and create them in Jira project PROJ." |

## The 3 building blocks

![How it works: You, AI Agent, Skill, MCP, and tools](../../assets/images/how-it-works.svg)

1. **The AI Agent** is the "brain" (the AI model) plus a **harness** around it that gives it tools and asks you for permission. In this playbook we use [Claude Code](https://code.claude.com/docs/en/overview). It understands your request, makes a plan, and does the steps. Learn more in [Claude Code: the agent harness](claude-code-harness.md).
2. **MCP (Model Context Protocol)** is the "plug". It is an open standard that lets the agent connect to tools like Jira, Confluence, GitHub, Google Workspace, Microsoft 365 and Figma. Each tool has its own **MCP server** (think: an adapter for that tool). Learn more at [modelcontextprotocol.io](https://modelcontextprotocol.io).
3. **A Skill** is the "recipe". It is a small text file (`SKILL.md`) that tells the agent **how** to do one task well, for example "how our team writes user stories". The agent loads a skill only when it needs it.

A simple way to remember:

- **MCP = what the agent can reach** (access).
- **Skill = how the agent should work** (know-how).

When a tool has no MCP server, the agent can also use your web browser, like a person would. See [Claude in Chrome](../06-chrome-browser/README.md).

## A day with an AI Agent (example for a BA)

```mermaid
sequenceDiagram
    actor BA as You (BA)
    participant A as AI Agent
    participant C as Confluence
    participant J as Jira
    BA->>A: "Turn the Checkout spec into Jira stories"
    A->>C: Read the spec page (MCP)
    C-->>A: Page content
    A->>A: Use the "user story" skill to write stories
    A-->>BA: Here are 6 stories. Create them in PROJ?
    BA->>A: Yes
    A->>J: Create 6 stories (MCP)
    J-->>A: PROJ-101 ... PROJ-106
    A-->>BA: Done. Links: PROJ-101 ... PROJ-106
```

For the full picture, from discovery to release, see the [BA playbook](../ba-playbook.md).

## What an agent is good at

- Reading long pages and tickets, then summarizing them.
- Writing first drafts: user stories, acceptance criteria, release notes, status reports.
- Finding things: "Which open bugs mention payment?"
- Doing boring, repeated steps: create 10 tickets from meeting notes.

## What to be careful about

- **It can be wrong.** Always review the result, like you would review a new teammate's work.
- **It uses your permissions.** It can see and change only what your account can. That is also why you must read before you approve.
- **Protect secrets and data.** Never paste passwords or tokens into the chat. Follow your company's rules about which data you may share with AI tools.
- **Say no when unsure.** The agent asks before it creates, edits or deletes. "No" is always a safe answer.

## Next step

➡️ [Install Claude Code](install-claude-code.md)
