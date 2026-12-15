# Set up Atlassian Skills

**Time:** about 10 minutes. **Level:** beginner.

A **skill** is a recipe that teaches the agent how to do one task well. MCP gives the agent *access* to Jira and Confluence. Skills give it *know-how*, for example "how to turn a spec into a Jira backlog".

## If you used Option B (the Atlassian plugin)

Good news: **the skills are already installed.** The official plugin includes the skills from the [`skills/` folder](https://github.com/atlassian/atlassian-mcp-server/tree/main/skills) of Atlassian's repository.

### Skills that help BAs the most

| Skill | What it does (simple words) |
| --- | --- |
| `spec-to-backlog` | Reads a Confluence spec and creates a Jira Epic with linked tickets. |
| `capture-tasks-from-meeting-notes` | Finds action items in meeting notes and creates Jira tasks for the right people. |
| `generate-status-report` | Builds a project status report from Jira and can publish it to Confluence. |
| `triage-issue` | Checks if a bug is a duplicate, then helps you create a clear bug ticket or add a comment. |
| `search-company-knowledge` | Searches Confluence and Jira to explain internal terms and processes, with sources. |
| `jira-sprint-dashboard` | Creates a visual dashboard for a sprint, board or filter. |
| `catch-up` | Tells you what you missed (decisions, changes, work that needs you) after time away. |
| `decision-trace` | Finds when and why a decision was made, and who made it. |
| `dependency-map` | Shows what a project depends on, and what is blocked. |
| `before-you-start` | Checks if someone in your company already works on a similar idea. |
| `assess-release` | Gives a go / no-go view of whether a release is ready. |

Some skills (for example `catch-up`, `decision-trace`, `dependency-map`) use more Atlassian data. Results depend on your permissions and the Atlassian apps your company uses.

### Helper skills

The plugin also installs 4 skills that you rarely call yourself:

| Skill | What it does |
| --- | --- |
| `teamwork-graph-context` | Gathers context for the other skills from Atlassian and connected tools. |
| `atlassian-design` | Styles reports and pages with the Atlassian Design System. |
| `atlassian-mcp-code-search` | Finds code in repositories connected to Atlassian. |
| `how-it-works` | Explains how a product feature works, from the code and documents. |

*Skill list checked against [atlassian/atlassian-mcp-server](https://github.com/atlassian/atlassian-mcp-server/tree/main/skills) on 15/12/2026. Atlassian may add or rename skills later.*

### How to use a skill

You do not need special commands. **Just ask in plain English.** The agent picks the right skill.

```text
Read this Confluence page and turn it into a Jira backlog in project PROJ:
https://your-company.atlassian.net/wiki/spaces/SPACE/pages/123456
Show me the Epic and tickets first. Do not create them yet.
```

You can also name the skill if you want to be sure:

```text
Use the capture-tasks-from-meeting-notes skill on the notes below. Project: PROJ.
<paste your notes here>
```

### Check which skills you have

Inside Claude Code, ask:

```text
Which skills do you have for Jira and Confluence?
```

Or type `/plugin` to see your installed plugins.

---

## If you used Option C (manual MCP) and want only some skills

You can copy single skills by hand.

1. Open the [Atlassian repository](https://github.com/atlassian/atlassian-mcp-server), click **Code → Download ZIP**, and unzip it.
2. Open the `skills` folder. Pick a skill folder, for example `spec-to-backlog`.
3. Copy the **whole folder** to your personal skills folder:
   - **Windows:** `C:\Users\<your-name>\.claude\skills\`
   - **macOS / Linux:** `~/.claude/skills/`

   Create the `skills` folder if it does not exist. The result should look like:

   ```text
   .claude/
   └── skills/
       └── spec-to-backlog/
           └── SKILL.md
   ```

4. Restart Claude Code (`/exit`, then `claude`).

> [!TIP]
> To share a skill with your whole team, put it in the project folder instead: `<your-project>/.claude/skills/<skill-name>/`. Everyone who opens that folder gets the skill.

> [!WARNING]
> The skills in `skills/` work with the **v2** server (`/v2/mcp`). Older skills are kept in `skills/v1/` for people still on the v1 server. Do not mix them.

---

## If you use the Claude app (Option A)

The Claude app also supports skills. You upload a skill as a **.zip file** in **Settings** (look for **Skills**, usually under *Capabilities*). Follow the official guide: [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

---

## Want a BA skill made for you?

This repository has example skills for BAs, like **user-story-writer**. See [Example skills](../../skills/README.md).

## Next step

➡️ [Prompts for BAs](prompts-for-ba.md)
