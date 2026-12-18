<p align="center">
  <img src="assets/images/banner.svg" alt="AI Agent Playbook: use AI Agents in your daily BA work, in simple steps" width="100%">
</p>

<p align="center">
  <b>Step-by-step guides to use AI Agents in your daily Business Analyst work.<br>
  For IT Business Analysts and non-technical teammates.</b>
</p>

<p align="center">
  <b>Read online:</b> <a href="https://thanhhienphung.github.io/ai-agent-playbook/">thanhhienphung.github.io/ai-agent-playbook</a>
</p>

<p align="center">
  <a href="https://github.com/thanhhienphung/ai-agent-playbook/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="https://thanhhienphung.github.io/ai-agent-playbook/"><img src="https://img.shields.io/badge/Read%20online-GitHub%20Pages-2ea44f?logo=github" alt="Read online on GitHub Pages"></a>
  <a href="https://github.com/thanhhienphung/ai-agent-playbook/blob/main/CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs welcome"></a>
  <img src="https://img.shields.io/badge/Level-Beginner%20friendly-blue" alt="Beginner friendly">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude%20Code-D97757?logo=claude&logoColor=white" alt="Claude Code">
  <img src="https://img.shields.io/badge/MCP-000000?logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol">
  <img src="https://img.shields.io/badge/Jira-0052CC?logo=jira&logoColor=white" alt="Jira">
  <img src="https://img.shields.io/badge/Confluence-172B4D?logo=confluence&logoColor=white" alt="Confluence">
  <img src="https://img.shields.io/badge/Google%20Workspace-4285F4?logo=google&logoColor=white" alt="Google Workspace">
  <img src="https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white" alt="GitHub">
  <img src="https://img.shields.io/badge/Outlook%20%2F%20Microsoft%20365-0078D4" alt="Outlook and Microsoft 365">
  <img src="https://img.shields.io/badge/Figma-F24E1E?logo=figma&logoColor=white" alt="Figma">
  <img src="https://img.shields.io/badge/Claude%20in%20Chrome-4285F4?logo=googlechrome&logoColor=white" alt="Claude in Chrome">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> |
  <a href="docs/ba-playbook.md">BA playbook</a> |
  <a href="#guides">Guides</a> |
  <a href="#example-skills">Example skills</a> |
  <a href="#contributing">Contributing</a> |
  <a href="#license">License</a>
</p>

---

## Table of contents

- [What is this?](#what-is-this)
- [Who is this for?](#who-is-this-for)
- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [Guides](#guides)
- [Example skills](#example-skills)
- [Repository structure](#repository-structure)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Credits](#credits)
- [Disclaimer](#disclaimer)
- [License](#license)

## What is this?

An **AI Agent** is an AI assistant that can **do work in your tools**, not only chat. For example, it can read a Confluence page, write user stories, and create them in Jira, after you say yes.

This playbook shows you, step by step, how to:

1. **Install** an AI Agent ([Claude Code](https://code.claude.com/docs/en/overview)).
2. **Connect** it to your tools with **MCP** (Jira, Confluence, GitHub, Google Workspace, Microsoft 365, Figma) or let it use your **browser**.
3. **Add Skills** so it works the way a good BA works.
4. **Use it** every day with copy-paste prompts.

No coding needed. Every new word is explained in the [Glossary](docs/00-basics/glossary.md).

Not sure where to start? The **[BA playbook](docs/ba-playbook.md)** maps each project phase (discovery, requirements, design, testing, release, reporting) to the right tool, skill and prompt.

## Who is this for?

| Role | How this playbook helps |
| --- | --- |
| An **IT Business Analyst** (fresher or senior) | Write stories, read specs, designs and PRs, test web apps, and make reports faster |
| A **non-technical** teammate (PO, PM, QA, ops) | Get answers from Jira, Confluence, GitHub, email and documents in plain English |
| **New to IT** (onboarding) | Learn the key words and tools with simple, safe steps |

## How it works

<p align="center">
  <img src="assets/images/how-it-works.svg" alt="You ask Claude Code in plain English. It uses Skills for know-how, MCP to read and update your tools, and Claude in Chrome for web apps without a connector. It asks you before it changes anything." width="100%">
</p>

| Part | Simple meaning | Example |
| --- | --- | --- |
| **AI Agent** | The AI model (the "brain") plus a **harness** that gives it tools, context and permission checks ([learn more](docs/00-basics/claude-code-harness.md)) | Claude Code |
| **MCP** | The "plug" that connects the agent to a tool | Atlassian MCP, GitHub MCP, Talk to Figma |
| **Skill** | The "recipe" that tells the agent how to do one task well | `user-story-writer` |

The agent can only see and do what **your account** is allowed to do, and it **asks you before it changes anything**.

### Where it helps in your BA work

<p align="center">
  <img src="assets/images/ba-lifecycle.svg" alt="The BA lifecycle in seven phases, from Discovery to Reporting, with the tools and skills to start with in each phase. Requirements is the core phase." width="100%">
</p>

The [BA playbook](docs/ba-playbook.md) explains what the agent does for you in each phase.

## Quick start

> [!TIP]
> New to all of this? Read [What is an AI Agent?](docs/00-basics/what-is-an-ai-agent.md) first (10 minutes).

**1. Install Claude Code** ([full guide](docs/00-basics/install-claude-code.md))

```powershell
# Windows (PowerShell)
irm https://claude.ai/install.ps1 | iex
```

```bash
# macOS / Linux
curl -fsSL https://claude.ai/install.sh | bash
```

**2. Connect Jira and Confluence** ([full guide](docs/01-jira-confluence/setup-mcp.md)). Inside Claude Code:

```text
/plugin marketplace add atlassian/atlassian-mcp-server
/plugin install atlassian@atlassian
/mcp
```

**3. Ask in plain English**

```text
Summarize this Confluence page and write user stories with acceptance criteria.
Show me first. Do not create anything yet.
<page link>
```

Want GitHub too? Follow the [GitHub guide](docs/02-github/README.md). It shows how to create a safe token.

## Guides

| # | Topic | Guides | Status |
| --- | --- | --- | --- |
| Start | **BA playbook** | [AI Agents across the delivery lifecycle](docs/ba-playbook.md) | Ready |
| 0 | **Basics** | [What is an AI Agent?](docs/00-basics/what-is-an-ai-agent.md), [Claude Code harness](docs/00-basics/claude-code-harness.md), [Glossary](docs/00-basics/glossary.md), [Install Claude Code](docs/00-basics/install-claude-code.md) | Ready |
| 1 | **Jira and Confluence** | [Overview](docs/01-jira-confluence/README.md), [Set up MCP](docs/01-jira-confluence/setup-mcp.md), [Set up Skills](docs/01-jira-confluence/setup-skills.md), [Prompts for BAs](docs/01-jira-confluence/prompts-for-ba.md) | Ready |
| 2 | **GitHub** | [Overview](docs/02-github/README.md), [Set up MCP](docs/02-github/setup-mcp.md), [Set up Skills](docs/02-github/setup-skills.md), [Prompts for BAs](docs/02-github/prompts-for-ba.md) | Ready |
| 3 | **Google Workspace** (Gmail, Drive, Docs, Sheets, Calendar) | [Overview](docs/03-google-workspace/README.md), [Set up](docs/03-google-workspace/setup.md), [Prompts for BAs](docs/03-google-workspace/prompts-for-ba.md) | Ready |
| 4 | **Outlook and Microsoft 365** (Outlook, OneDrive, SharePoint, Teams) | [Overview](docs/04-microsoft-365/README.md), [Set up](docs/04-microsoft-365/setup.md), [Prompts for BAs](docs/04-microsoft-365/prompts-for-ba.md) | Ready |
| 5 | **Figma** (read screens, screen specs, design vs story) | [Overview](docs/05-figma/README.md), [Set up Talk to Figma](docs/05-figma/setup-talk-to-figma.md), [Prompts for BAs](docs/05-figma/prompts-for-ba.md) | Ready |
| 6 | **Claude in Chrome** (`/chrome`: test web apps, bug reports, web tools with no connector) | [Overview](docs/06-chrome-browser/README.md), [Set up](docs/06-chrome-browser/setup.md), [Prompts for BAs](docs/06-chrome-browser/prompts-for-ba.md) | Ready |
| 7 | **Product management plugin** (Anthropic: PRDs, research, sprint, roadmap, stakeholder updates) | [Overview](docs/07-product-management/README.md), [Set up](docs/07-product-management/setup.md), [Prompts for BAs](docs/07-product-management/prompts-for-ba.md) | Ready |
| Help | **Troubleshooting** | [Common problems and fixes](docs/troubleshooting.md) | Ready |
| Next | **More topics** | Coming soon | Planned |

All guides in one place: [docs/](docs/README.md).

## Example skills

Ready-to-use skills for BAs, in the [`skills/`](skills/README.md) folder:

| Skill | What it does |
| --- | --- |
| [`user-story-writer`](skills/user-story-writer/SKILL.md) | Turns a requirement into user stories with Given / When / Then acceptance criteria, and can create them in Jira |
| [`pr-explainer`](skills/pr-explainer/SKILL.md) | Explains a GitHub Pull Request in plain English for non-technical readers |
| [`release-notes-writer`](skills/release-notes-writer/SKILL.md) | Turns merged PRs and Jira tickets into release notes for customers or managers |
| [`figma-screen-spec`](skills/figma-screen-spec/SKILL.md) | Turns Figma screens into a screen spec with fields, rules, states and open questions |

Install them all in Claude Code:

```text
/plugin marketplace add thanhhienphung/ai-agent-playbook
/plugin install ba-skills@ai-agent-playbook
```

These skills are packaged as a Claude Code plugin named **`ba-skills`**, built in this repository. Read the [ba-skills plugin guide](docs/ba-skills-plugin.md) to learn how to update, turn off or remove it, share it with your team, or build your own plugin the same way.

## Repository structure

```text
ai-agent-playbook/
├── README.md                  # You are here
├── docs/                      # All guides
│   ├── ba-playbook.md         # Start here: which tool and skill for each BA phase
│   ├── 00-basics/             # AI Agent basics, glossary, install Claude Code
│   ├── 01-jira-confluence/    # Atlassian MCP + Skills + prompts
│   ├── 02-github/             # GitHub MCP + Skills + prompts
│   ├── 03-google-workspace/   # Gmail, Drive, Docs, Sheets, Calendar
│   ├── 04-microsoft-365/      # Outlook, OneDrive, SharePoint, Teams
│   ├── 05-figma/              # Talk to Figma MCP + screen specs
│   ├── 06-chrome-browser/     # Claude in Chrome (/chrome)
│   ├── 07-product-management/ # Anthropic's product-management plugin
│   ├── ba-skills-plugin.md    # The plugin built in this repo
│   └── troubleshooting.md
├── skills/                    # Example skills (SKILL.md files)
├── templates/                 # Template for writing a new guide
├── assets/images/             # Diagrams and images
├── tools/diagrams/            # Script that builds the diagrams
├── .claude-plugin/            # Marketplace + ba-skills plugin manifest
├── .github/                   # Issue and Pull Request templates
├── _config.yml                # GitHub Pages settings
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE                    # MIT
```

## Roadmap

- [x] Basics: AI Agent, MCP, Skills, install Claude Code
- [x] Jira and Confluence: MCP and Skills
- [x] GitHub: MCP and Skills
- [x] Google Workspace: Gmail, Drive, Docs, Sheets, Calendar
- [x] Example BA skills
- [x] Outlook and Microsoft 365: Outlook, OneDrive, SharePoint, Teams
- [x] Figma: Talk to Figma MCP and the figma-screen-spec skill
- [x] Claude in Chrome: browser testing and web tools from Claude Code
- [x] BA playbook: the delivery lifecycle map
- [x] Product management plugin from Anthropic: specs, research, planning and updates
- [ ] More tools and topics (coming soon)

Have an idea? [Open a guide request](https://github.com/thanhhienphung/ai-agent-playbook/issues/new/choose).

## Contributing

Contributions are welcome, especially from beginners. Fixing a typo or telling us that a step did not work is very helpful.

1. Read the [contributing guide](https://github.com/thanhhienphung/ai-agent-playbook/blob/main/CONTRIBUTING.md).
2. Create a branch, make small commits, and open a Pull Request to `main`.
3. For a new guide, start from [templates/guide-template.md](templates/guide-template.md).

Please follow our [Code of Conduct](https://github.com/thanhhienphung/ai-agent-playbook/blob/main/CODE_OF_CONDUCT.md) and [Security Policy](SECURITY.md).

## Credits

This playbook **links to and builds on** these open-source projects instead of copying or forking them. Thank you to their authors.

| Project | License | Used for |
| --- | --- | --- |
| [atlassian/atlassian-mcp-server](https://github.com/atlassian/atlassian-mcp-server) | Apache-2.0 | Official Atlassian MCP server, plugin and skills. Some tips and example prompts are adapted from its README. |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | MIT | Official GitHub MCP server and install steps |
| [Google Workspace MCP servers](https://developers.google.com/workspace/guides/configure-mcp-servers) | Google documentation | Official Google Workspace MCP server URLs and setup steps |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | See repository | Official GitHub and Figma plugins for Claude Code |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 | Skill format, template and document skills |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Apache-2.0 | product-management plugin and other role plugins, installed from the source |
| [sooperset/mcp-atlassian](https://github.com/sooperset/mcp-atlassian) | MIT | Community option for Jira / Confluence Server and Data Center |
| [Softeria/ms-365-mcp-server](https://github.com/Softeria/ms-365-mcp-server) | MIT | Community option for Microsoft 365 (mentioned, not required) |
| [grab/cursor-talk-to-figma-mcp](https://github.com/grab/cursor-talk-to-figma-mcp) | MIT | Talk to Figma: MCP server and Figma plugin used in the Figma guide |
| [Model Context Protocol](https://modelcontextprotocol.io) | Open standard | The open standard behind MCP |
| [Contributor Covenant](https://www.contributor-covenant.org/) | CC BY 4.0 | Base of our Code of Conduct |
| [Shields.io](https://shields.io) | Service | Badges |

## Disclaimer

- This is an **independent, non-commercial, educational** project. It is **not affiliated with** or endorsed by Anthropic, Atlassian, Figma, GitHub, Google, Grab or Microsoft. Product names and logos belong to their owners.
- AI tools change fast. If a step is out of date, the **official documentation** is the source of truth. Please [tell us](https://github.com/thanhhienphung/ai-agent-playbook/issues/new/choose) so we can fix it.
- Always follow your company's rules about AI tools, data and security.

## License

This project is licensed under the [MIT License](https://github.com/thanhhienphung/ai-agent-playbook/blob/main/LICENSE). You are free to use, copy, change and share it. Please keep the license notice.

Third-party projects linked above keep their own licenses.

---

<p align="center">
  If this playbook helps you, please give it a star on GitHub so more people can find it.<br>
  <a href="https://thanhhienphung.github.io/ai-agent-playbook/">Website</a> | <a href="https://github.com/thanhhienphung/ai-agent-playbook">GitHub repository</a>
</p>
