# Glossary

Simple meanings of the words used in this playbook. Sorted A to Z.

| Word | Simple meaning |
| --- | --- |
| **Agent loop** | The cycle an AI Agent repeats until a task is done: gather context, take action, verify results. |
| **AI Agent** | An AI assistant that can plan and take actions in your tools, not only chat. |
| **API** | A way for one program to talk to another program. You do not need to use it directly. |
| **Branch** (GitHub) | A separate copy of the files where people make changes safely before adding them to the main version. |
| **Browser extension** | A small add-on for your web browser, for example *Claude in Chrome*. |
| **Claude Code** | Anthropic's AI Agent. It runs in a terminal (and in the Claude desktop app). |
| **CLAUDE.md** | A text file with project rules (for example your Jira project key). Claude Code reads it at the start of every session. |
| **CLI** | Command-Line Interface. A program you use by typing commands in a terminal. |
| **Command** | A line of text you type in the terminal and press Enter to run. |
| **Commit** (GitHub) | A saved change to files, with a short message that explains it. |
| **Confluence** | Atlassian's tool for team documents (pages and spaces). |
| **Connector** | Another name for an MCP connection in the Claude apps. |
| **Console** (browser) | A hidden panel in the browser that shows technical messages and errors from a web page. Developers use it to find bugs. |
| **Context window** | The agent's short-term memory: how much text it can keep in mind at once. More tools and long files use more of it. |
| **Environment variable** | A named value saved on your computer, for example `GITHUB_PERSONAL_ACCESS_TOKEN`. Programs can read it, so you do not need to type secrets into files or chats. |
| **Epic / Story / Task / Bug** (Jira) | Types of Jira work items. An Epic is a big piece of work that groups many Stories. |
| **Harness** (agent harness) | Everything around the AI model that turns it into an agent: tools, context, permissions, memory. Claude Code is a harness. See [Claude Code: the agent harness](claude-code-harness.md). |
| **Hook** | An automatic rule in Claude Code, for example "run a check after every file edit". |
| **Issue** (GitHub or Jira) | A ticket that tracks a task, bug or idea. Jira now also calls them *work items*. |
| **JQL** | Jira Query Language. A way to search Jira, for example `project = PROJ AND status = "In Progress"`. The agent can write it for you. |
| **Jira** | Atlassian's tool for tracking work (tickets, sprints, boards). |
| **localhost** | Your own computer, seen as a network address. A server on `localhost` can only be reached from your computer. |
| **Marketplace** (plugins) | A list of plugins you can install. A GitHub repository can be a marketplace. |
| **MCP** | Model Context Protocol. An open standard that lets AI Agents connect to tools. Think of it as a universal plug. |
| **MCP server** | The adapter for one tool, for example the Atlassian MCP server or the GitHub MCP server. It can run in the cloud (remote) or on your computer (local). |
| **OAuth** | A safe way to sign in through your browser. You never give your password to the agent. |
| **PAT** (Personal Access Token) | A long secret string that works like a password for programs. Treat it like a password. |
| **Permission mode** | How much Claude Code can do without asking you, for example *Manual* (asks first) or *Plan* (only plans). Press Shift + Tab to switch. |
| **Plugin** | A package that can contain skills, MCP servers and commands. Installing one plugin can set up many things at once. |
| **PRD** | Product Requirements Document. Describes the problem, goals, scope, user stories and requirements of a feature. |
| **Prompt** | The message you type to the AI. |
| **Prompt injection** | Hidden text in a web page, email or file that tries to give the AI its own instructions. Only the person using the agent should give instructions. |
| **Pull Request (PR)** | A request to add changes from a branch into the main version. Others review it first. GitLab calls it a *Merge Request (MR)*. |
| **Repository (repo)** | A project folder on GitHub with all its files and history. |
| **Scope** (MCP) | Where a connection is saved: `local` (only you, this folder), `project` (shared with the team in this folder), or `user` (only you, all folders). |
| **Skill** | A folder with a `SKILL.md` file that teaches the agent how to do one task. Like a recipe card. |
| **Slash command** | A command you type inside Claude Code that starts with `/`, for example `/mcp` or `/plugin`. |
| **Subagent** | A helper agent that Claude Code starts for one focused job, then reports back. |
| **Terminal** | The text window where you type commands. On Windows it is *PowerShell*. On macOS it is *Terminal*. |
| **Token** (two meanings) | 1) An **access token**: a secret like a password (see PAT). 2) An **AI token**: a small piece of text the AI reads or writes; it is used to measure usage. |
| **UAT** | User Acceptance Testing. Business users check that the software does what the requirement says before it goes live. |
| **WebSocket** | A way for two programs to keep a live connection and send messages both ways. Talk to Figma uses it. |
