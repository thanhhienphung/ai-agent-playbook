# Set up Skills for GitHub

**Time:** about 10 minutes. **Level:** beginner.

The official GitHub plugin gives the agent **access** to GitHub (MCP). It does not include skills. Skills add the **know-how**, for example "how to explain a PR to a non-technical reader".

This repository includes example skills for BAs. You can install them in two ways.

## Option A: Install from this repository as a plugin (recommended)

This repository is also a **Claude Code plugin marketplace**. Inside Claude Code, run:

```text
/plugin marketplace add thanhhienphung/ai-agent-playbook
```

```text
/plugin install ba-skills@ai-agent-playbook
```

Restart Claude Code if asked. You now have these skills:

| Skill | What it does | Needs |
| --- | --- | --- |
| `pr-explainer` | Explains a Pull Request in plain English: what changed, who is affected, risks, questions to ask. | GitHub MCP |
| `release-notes-writer` | Turns merged PRs (and Jira tickets) into release notes for customers or managers. | GitHub MCP (Jira optional) |
| `user-story-writer` | Turns a requirement into user stories with acceptance criteria. Can create them in Jira after you approve. | Nothing (Jira optional) |

See all details in [Example skills](../../skills/README.md). To update, turn off or remove the plugin, see [The ba-skills plugin](../ba-skills-plugin.md).

## Option B: Copy a skill by hand

1. On this repository's GitHub page, click **Code → Download ZIP**, and unzip it.
2. Open the `skills` folder and copy a skill folder (for example `pr-explainer`) to:
   - **Windows:** `C:\Users\<your-name>\.claude\skills\`
   - **macOS / Linux:** `~/.claude/skills/`
3. Restart Claude Code.

The result should look like:

```text
.claude/
└── skills/
    └── pr-explainer/
        └── SKILL.md
```

## Bonus: document skills from Anthropic

BAs often need Word, Excel, PowerPoint and PDF files. Anthropic shares open-source skills for these in [anthropics/skills](https://github.com/anthropics/skills):

```text
/plugin marketplace add anthropics/skills
```

```text
/plugin install document-skills@anthropic-agent-skills
```

Then you can ask, for example: *"Read the PRs merged this week and make a 5-slide PowerPoint summary."*

## How to use a skill

Just ask in plain English. The agent picks the right skill:

```text
Explain PR #42 in owner/repo for our product owner.
```

Or name it:

```text
Use the release-notes-writer skill for PRs merged in owner/repo since 1 December.
```

## Next step

➡️ [Prompts for BAs](prompts-for-ba.md)
