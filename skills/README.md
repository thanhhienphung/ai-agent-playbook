# Example skills for BAs

A **skill** is a folder with a `SKILL.md` file. It teaches the AI Agent how to do one task, in the way your team likes. Think of it as a recipe card.

## Skills in this folder

| Skill | What it does | Works best with |
| --- | --- | --- |
| [`user-story-writer`](user-story-writer/SKILL.md) | Turns a requirement into user stories with Given / When / Then acceptance criteria. Can create them in Jira after you approve. | Atlassian MCP (optional) |
| [`pr-explainer`](pr-explainer/SKILL.md) | Explains a GitHub Pull Request in plain English for non-technical readers. | GitHub MCP |
| [`release-notes-writer`](release-notes-writer/SKILL.md) | Writes release notes from merged PRs and/or Jira tickets. | GitHub MCP, Atlassian MCP (optional) |

## Install

**As a plugin (recommended).** These skills are packaged as the `ba-skills` plugin ([plugin guide](../docs/ba-skills-plugin.md)). Inside Claude Code:

```text
/plugin marketplace add thanhhienphung/ai-agent-playbook
/plugin install ba-skills@ai-agent-playbook
```

**By hand.** Copy a skill folder to `~/.claude/skills/` (Windows: `C:\Users\<your-name>\.claude\skills\`), then restart Claude Code.

**Claude app.** Zip the skill folder and upload it in **Settings → Skills**. See [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

## Make your own skill

1. Copy one of the folders above and rename it, for example `brd-reviewer`.
2. Edit the top of `SKILL.md`:

   ```yaml
   ---
   name: brd-reviewer
   description: Review a BRD for missing sections, unclear requirements and conflicts. Use when the user asks to review or check a BRD or requirement document.
   ---
   ```

   - `name`: lowercase words joined with `-`. It must match the folder name.
   - `description`: **what** the skill does and **when** to use it. The agent reads this to decide when to load the skill, so be specific.

3. Below the `---` lines, write the steps in plain English, like you would explain the task to a new teammate. Add a good example.
4. Keep your team's real names, customer data and secrets **out** of the skill.

More help:

- [Agent Skills standard](https://agentskills.io)
- [Anthropic's skill examples and template](https://github.com/anthropics/skills) (Apache-2.0)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)
