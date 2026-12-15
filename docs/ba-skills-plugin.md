# The ba-skills plugin

**Time:** about 10 minutes. **Level:** beginner (the last section is for people who want to build their own plugin).

This repository includes a ready-to-install **Claude Code plugin** called **`ba-skills`**. A plugin is a package: you install it once, and Claude Code gets all the skills inside it.

| | |
| --- | --- |
| **Plugin name** | `ba-skills` |
| **Marketplace name** | `ai-agent-playbook` (this repository) |
| **Marketplace address** | `thanhhienphung/ai-agent-playbook` |
| **Works in** | Claude Code |
| **License** | MIT |

## What is inside

| Skill | What it does | Works best with | Run it directly |
| --- | --- | --- | --- |
| [`user-story-writer`](../skills/user-story-writer/SKILL.md) | Turns a requirement into user stories with Given / When / Then acceptance criteria. Can create them in Jira after you approve. | Atlassian MCP (optional) | `/ba-skills:user-story-writer` |
| [`pr-explainer`](../skills/pr-explainer/SKILL.md) | Explains a GitHub Pull Request in plain English. | GitHub MCP | `/ba-skills:pr-explainer` |
| [`release-notes-writer`](../skills/release-notes-writer/SKILL.md) | Turns merged PRs and Jira tickets into release notes for customers or managers. | GitHub MCP, Atlassian MCP (optional) | `/ba-skills:release-notes-writer` |
| [`figma-screen-spec`](../skills/figma-screen-spec/SKILL.md) | Turns Figma screens into a screen spec with fields, rules, states and open questions. | [Talk to Figma](05-figma/setup-talk-to-figma.md) or the official Figma MCP | `/ba-skills:figma-screen-spec` |

Plugin skills get the plugin name in front (`ba-skills:`), so they never clash with skills from other plugins.

## Install

Inside Claude Code:

```text
/plugin marketplace add thanhhienphung/ai-agent-playbook
```

```text
/plugin install ba-skills@ai-agent-playbook
```

Restart Claude Code if it asks you to.

**From the normal terminal** (outside Claude Code), the same two steps are:

```bash
claude plugin marketplace add thanhhienphung/ai-agent-playbook
claude plugin install ba-skills@ai-agent-playbook
```

### Check that it is installed

- Inside Claude Code: type `/plugin` and open the **Installed** tab.
- In the terminal: run `claude plugin list`.

## Use it

Ask in plain English. Claude picks the right skill:

```text
Write user stories for this requirement: shoppers can save items for later.
```

Or run a skill directly:

```text
/ba-skills:pr-explainer https://github.com/<owner>/<repo>/pull/42
```

## Update

When this repository gets new or better skills:

1. Refresh the marketplace: `/plugin marketplace update ai-agent-playbook`
2. Type `/plugin`, open the **Installed** tab, select `ba-skills`, and choose **Update now**.

Or in the terminal: `claude plugin update ba-skills@ai-agent-playbook`.

## Turn off or remove

| Goal | Inside Claude Code | In the terminal |
| --- | --- | --- |
| Turn it off for a while | `/plugin disable` (choose `ba-skills`) | `claude plugin disable ba-skills@ai-agent-playbook` |
| Turn it back on | `/plugin enable` | `claude plugin enable ba-skills@ai-agent-playbook` |
| Remove it | `/plugin uninstall` (choose `ba-skills`) | `claude plugin uninstall ba-skills@ai-agent-playbook` |
| Remove the marketplace too | `/plugin marketplace remove ai-agent-playbook` | `claude plugin marketplace remove ai-agent-playbook` |

## Share it with your team

In your team's project folder, install it with **project** scope:

```bash
claude plugin install ba-skills@ai-agent-playbook --scope project
```

This turns the plugin on in `.claude/settings.json` (under `enabledPlugins`). Commit that file. Each teammate still runs the same install command **once** on their own computer (after adding the marketplace).

## How this plugin is built

No coding is needed. A plugin is a few folders and two small JSON files:

```text
ai-agent-playbook/
├── .claude-plugin/
│   ├── marketplace.json   # "This repo is a marketplace. It lists the plugin ba-skills."
│   └── plugin.json        # "This is the plugin ba-skills: name, description, author."
└── skills/
    ├── user-story-writer/SKILL.md
    ├── pr-explainer/SKILL.md
    ├── release-notes-writer/SKILL.md
    └── figma-screen-spec/SKILL.md
```

- [`marketplace.json`](https://github.com/thanhhienphung/ai-agent-playbook/blob/main/.claude-plugin/marketplace.json) needs a marketplace `name`, an `owner`, and a list of `plugins`. Each plugin has a `name` and a `source`. Here the source is `"./"`, which means "the plugin is the repository itself".
- [`plugin.json`](https://github.com/thanhhienphung/ai-agent-playbook/blob/main/.claude-plugin/plugin.json) describes the plugin. Only `name` is required. We also add a description, author, homepage, repository and license.
- Claude Code finds skills in the `skills/` folder by itself.

We used the same layout as Atlassian's official plugin in [atlassian/atlassian-mcp-server](https://github.com/atlassian/atlassian-mcp-server), where the plugin also lives at the root of the repository.

## Build your own plugin

1. Create a GitHub repository.
2. Add your skills: `skills/<skill-name>/SKILL.md` (see [Make your own skill](../skills/README.md#make-your-own-skill)).
3. Add `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` (copy ours and change the names).
4. Check it with `claude plugin validate` (run `claude plugin validate --help` to see the options).
5. Push to GitHub and share two lines with your team: `/plugin marketplace add <owner>/<repo>` and `/plugin install <plugin>@<marketplace>`.

Official docs: [Install and manage plugins](https://code.claude.com/docs/en/discover-plugins) and [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces).
