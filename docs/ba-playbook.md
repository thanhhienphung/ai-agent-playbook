# The BA playbook: AI Agents across the delivery lifecycle

**Time:** 10 minutes to read. **Level:** all BAs.

This page connects all the guides. For each phase of a project, it shows **what the agent can do for a Business Analyst**, which **tool** it needs, and which **skill** or **prompt** to start with.

![The BA lifecycle in seven phases, from Discovery to Reporting, with the tools and skills to start with in each phase](../assets/images/ba-lifecycle.svg)

## The lifecycle map

| Phase | What the agent does for you | Tools (MCP or browser) | Start with |
| --- | --- | --- | --- |
| **1. Discovery** | Summarize meetings and email threads, find existing docs and decisions, list stakeholders and open questions | Confluence, Jira, Gmail / Outlook, Teams, Drive | [`synthesize-research`](07-product-management/prompts-for-ba.md#discovery-synthesize-research), Atlassian skills `search-company-knowledge`, `decision-trace`, `capture-tasks-from-meeting-notes`, [Google prompts](03-google-workspace/prompts-for-ba.md), [Microsoft 365 prompts](04-microsoft-365/prompts-for-ba.md) |
| **2. Requirements** | Turn notes and specs into user stories with acceptance criteria, split Epics, find gaps and conflicts, build the backlog | Confluence, Jira | [`write-spec`](07-product-management/prompts-for-ba.md#requirements-write-a-spec-or-prd), [`user-story-writer`](../skills/user-story-writer/SKILL.md), Atlassian skill `spec-to-backlog`, [Jira prompts](01-jira-confluence/prompts-for-ba.md) |
| **3. Design** | Read screens, write screen specs, list missing states, check design vs stories, add notes in Figma | Figma (Talk to Figma or official) | [`figma-screen-spec`](../skills/figma-screen-spec/SKILL.md), [Figma prompts](05-figma/prompts-for-ba.md) |
| **4. Build follow-up** | Explain Pull Requests in plain English, check if a PR matches the story, answer "is it done?" | GitHub, Jira | [`sprint-planning`](07-product-management/prompts-for-ba.md#planning-sprint-and-roadmap), [`pr-explainer`](../skills/pr-explainer/SKILL.md), [GitHub prompts](02-github/prompts-for-ba.md) |
| **5. Testing / UAT** | Walk through the web app like a user, check each acceptance criterion, write bug reports with console errors and screenshots | Claude in Chrome, Jira | [Chrome prompts](06-chrome-browser/prompts-for-ba.md), Atlassian skill `triage-issue` |
| **6. Release** | Write release notes for each audience, check release readiness | GitHub, Jira | [`release-notes-writer`](../skills/release-notes-writer/SKILL.md), Atlassian skill `assess-release` |
| **7. Reporting** | Build status reports and sprint dashboards, update a tracking sheet, catch up after time away | Jira, Confluence, Sheets / Excel | [`stakeholder-update`](07-product-management/prompts-for-ba.md#reporting-stakeholder-updates), Atlassian skills `generate-status-report`, `jira-sprint-dashboard`, `catch-up` |

Atlassian skills come with the [Atlassian plugin](01-jira-confluence/setup-skills.md). `write-spec`, `synthesize-research`, `sprint-planning` and `stakeholder-update` come with Anthropic's [product-management plugin](07-product-management/README.md). Our skills come with the [ba-skills plugin](ba-skills-plugin.md).

## Your starter kit

You do not need everything on day one. Pick by what you do most:

| What you do most | Set up first | Time |
| --- | --- | --- |
| Write stories and specs | [Claude Code](00-basics/install-claude-code.md) + [Jira and Confluence](01-jira-confluence/README.md) + [ba-skills](ba-skills-plugin.md) | 30 min |
| Work with designers | + [Figma](05-figma/README.md) | +15 min |
| Follow developers' work | + [GitHub](02-github/README.md) | +15 min |
| Run UAT | + [Claude in Chrome](06-chrome-browser/README.md) | +10 min |
| Write PRDs, plan sprints and report to stakeholders | + [Product management plugin](07-product-management/README.md) | +10 min |
| Live in email, meetings and documents | + [Google Workspace](03-google-workspace/README.md) or [Microsoft 365](04-microsoft-365/README.md) | +10 min |

## An example day

| Time | Task | What you ask the agent |
| --- | --- | --- |
| 09:00 | Catch up | "What changed in project PROJ since Friday? Decisions, new bugs, comments that mention me." |
| 10:30 | After a workshop | "Here are my notes. List decisions, open questions and action items. Draft stories for the new feature. Show me first." |
| 13:30 | Design review | "Use figma-screen-spec on my selection. Compare it with PROJ-123." |
| 15:00 | Developer asks for review | "Explain PR #42 in plain English. Does it cover all acceptance criteria of PROJ-123?" |
| 16:00 | UAT | "Open the staging cart page and test the acceptance criteria of PROJ-123. Stop before payment." |
| 17:00 | Status | "Write a short status report for the sprint: done, in progress, blocked, risks." |

## Golden rules

1. **Show me first.** Ask for a preview before the agent creates, changes, sends or deletes anything. Keep the agent in a mode where it asks before acting (see [permission modes](00-basics/claude-code-harness.md)).
2. **You own the result.** The agent drafts; you review. Check facts, numbers and business rules before you share.
3. **No guessing business rules.** Ask the agent to mark guesses and list open questions. A good BA output has an "Open questions" section.
4. **Least access.** Connect only the tools you need, with the smallest permissions (read-only tokens when you only read).
5. **Protect data.** Do not paste customer personal data, passwords or secrets into prompts. Use test data in test systems. Follow your company's AI and data rules, and your local data protection law.
6. **Keep sources.** Ask for links to the Jira tickets, pages and PRs the agent used, so others can check.
7. **Save what works.** When a prompt works well, turn it into a [skill](../skills/README.md#make-your-own-skill) so your whole team gets the same quality.

## Measure the value

To show your manager that AI helps, track a few simple numbers for one month:

| Measure | Example |
| --- | --- |
| Time to first draft | Stories for a feature: from 3 hours to 45 minutes |
| Rework | Stories sent back by developers or QA for missing details |
| Coverage | Acceptance criteria with at least one error case |
| Defects found in UAT vs in production | More found early is better |

*These are suggestions, not results from a study. Measure your own team.*

## Next step

New here? Start with [What is an AI Agent?](00-basics/what-is-an-ai-agent.md), then [install Claude Code](00-basics/install-claude-code.md).
