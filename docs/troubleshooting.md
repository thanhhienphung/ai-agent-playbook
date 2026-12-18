# Troubleshooting

Find your problem below. When you copy an error message to ask for help, **remove any token, password or private data first**.

- [claude command not found](#claude-command-not-found)
- [MCP server shows failed or disconnected](#mcp-server-shows-failed-or-disconnected)
- [Browser does not open for sign-in](#browser-does-not-open-for-sign-in)
- [Atlassian permission or IP error](#atlassian-permission-or-ip-error)
- [GitHub 401 or 403 error](#github-401-or-403-error)
- [Google or Microsoft 365 connector does not work](#google-or-microsoft-365-connector-does-not-work)
- [Talk to Figma does not connect](#talk-to-figma-does-not-connect)
- [Claude in Chrome is not connected](#claude-in-chrome-is-not-connected)
- [Plugin or marketplace not found](#plugin-or-marketplace-not-found)
- [The agent does not use my skill](#the-agent-does-not-use-my-skill)
- [I see the same tools twice](#i-see-the-same-tools-twice)
- [My token leaked](#my-token-leaked)

---

## claude command not found

You see `claude is not recognized...` (Windows) or `command not found: claude` (macOS).

1. **Close the terminal and open a new one.** The install adds Claude Code to your PATH (the list of places your computer looks for programs), but only new windows see it.
2. Run `claude --version` again.
3. Still failing? Run the install command again and read the last lines. They often show where Claude Code was installed and what to add to your PATH.
4. On a company laptop, security software may block the install. Ask your IT team.

Official help: [Claude Code setup](https://code.claude.com/docs/en/setup).

## MCP server shows failed or disconnected

1. Inside Claude Code, type `/mcp`. Select the server to see its status.
2. If it says it needs **authentication**, choose **Authenticate** and sign in again.
3. In the normal terminal, run `claude mcp list` to check the server is there and the address is correct:
   - Atlassian: `https://mcp.atlassian.com/v2/mcp`
   - GitHub: `https://api.githubcopilot.com/mcp/`
   - Figma (official): `https://mcp.figma.com/mcp`
4. Restart Claude Code (`/exit`, then `claude`).
5. Last option: remove it and add it again, for example `claude mcp remove atlassian`, then follow the setup guide again.

## Browser does not open for sign-in

- Look in the terminal for a **link**. Copy it and open it in your browser by hand.
- Make sure you sign in with the **work account** that has access to Jira, Confluence or GitHub.
- Pop-up blockers can stop the sign-in window. Allow pop-ups for the site and try again.

## Atlassian permission or IP error

Examples: *"You don't have permission to connect from this IP address"*, or sign-in works but every action returns **403**.

- Your company may use an **IP allowlist** (only some networks are allowed). Being on the company VPN may not be enough.
- Your Atlassian admin may need to **allow** the Atlassian MCP Server or the AI app.
- **What to do:** send this to your Atlassian admin: *"I want to use the Atlassian Rovo MCP Server with Claude. Can you check the IP allowlist and app access for MCP?"* and link them to [Atlassian's troubleshooting notes](https://github.com/atlassian/atlassian-mcp-server#troubleshooting-common-issues).

## GitHub 401 or 403 error

- **401 (not signed in):** the token is missing, wrong, or expired.
  1. Check the variable (this does not print the token):
     - Windows: `if ($env:GITHUB_PERSONAL_ACCESS_TOKEN) { "SET" } else { "NOT SET" }`
     - macOS: `[ -n "$GITHUB_PERSONAL_ACCESS_TOKEN" ] && echo SET || echo "NOT SET"`
  2. If `NOT SET`: do [Step 2 of the GitHub guide](02-github/setup-mcp.md#step-2-save-the-token-as-an-environment-variable) again, then **open a new terminal**.
  3. If the token expired: create a new one (Step 1) and save it again.
- **403 (not allowed):** the token works but cannot do this action.
  - Edit the token on GitHub and add the repository or the permission you need (for example *Issues: Read and write*).
  - Your organization may need to approve the token. Ask an organization admin.

## Google or Microsoft 365 connector does not work

- **You do not see the connector in Claude Code:** connectors you add on claude.ai appear in Claude Code only when Claude Code is signed in with the **same Claude account**. Type `/mcp` to check, and `/status` to see the account.
- **"Needs admin approval" or access blocked:** on a work account, your IT admin must allow Claude first. Send them the admin section of the guide:
  - Google: [For Team and Enterprise plans (admins)](03-google-workspace/setup.md#for-team-and-enterprise-plans-admins)
  - Microsoft 365: [For IT admins: one-time setup](04-microsoft-365/setup.md#for-it-admins-one-time-setup)
- More fixes: [Google common problems](03-google-workspace/setup.md#common-problems) and [Microsoft 365 common problems](04-microsoft-365/setup.md#common-problems).

## Talk to Figma does not connect

1. Is `bun socket` still running in a terminal? It must stay open.
2. In the Figma plugin, check the port is `3055` and click **Connect**.
3. Copy the **new** channel name and tell Claude: "Join channel `<name>`". The name changes each time.
4. Check `TalkToFigma` is listed in `/mcp`.

More: [Talk to Figma common problems](05-figma/setup-talk-to-figma.md#common-problems).

## Claude in Chrome is not connected

1. Chrome is open and the **Claude in Chrome** extension is signed in with the same organization as Claude Code (`/status`).
2. Run `/chrome` and choose **Reconnect extension**.
3. Claude Code must be signed in with your Claude account (`/login`), not an API key.
4. It does not work in WSL.

More: [Claude in Chrome common problems](06-chrome-browser/setup.md#common-problems).

## Plugin or marketplace not found

- Check the spelling. The format is `/plugin install <plugin>@<marketplace>`.
- Add the marketplace first, then install:
  - `/plugin marketplace add atlassian/atlassian-mcp-server`, then `/plugin install atlassian@atlassian`
  - `/plugin marketplace add anthropics/claude-plugins-official`, then `/plugin install github@claude-plugins-official`
  - `/plugin marketplace add thanhhienphung/ai-agent-playbook`, then `/plugin install ba-skills@ai-agent-playbook`
  - Figma (official): `/plugin install figma@claude-plugins-official`
  - `/plugin marketplace add anthropics/knowledge-work-plugins`, then `/plugin install product-management@knowledge-work-plugins`
- If the short name fails, try the full link, for example `/plugin marketplace add https://github.com/anthropics/claude-plugins-official`.
- Make sure Claude Code is up to date (`claude --version`, then see the [official docs](https://code.claude.com/docs/en/setup) to update).

## The agent does not use my skill

1. Check the folder structure: `.claude/skills/<skill-name>/SKILL.md`. The file name must be exactly `SKILL.md`.
2. The `name:` at the top of `SKILL.md` should match the folder name.
3. Restart Claude Code after you add a skill.
4. Ask: *"Which skills do you have?"* to see if it is loaded.
5. Make the `description:` more specific about **when** to use the skill. Or name the skill in your prompt: *"Use the user-story-writer skill on these notes."*

## I see the same tools twice

You probably added the same server in two ways (for example the Atlassian plugin **and** `claude mcp add atlassian`). Keep one:

- Remove the manual one: `claude mcp remove atlassian`, or
- Remove the plugin: type `/plugin`, open **Installed**, and uninstall it.

## My token leaked

For example, you pasted it into a chat or pushed it to GitHub.

1. **Revoke it now:** GitHub > **Settings** > **Developer settings** > **Personal access tokens** > delete the token.
2. Create a new token and save it again (see the [GitHub guide](02-github/setup-mcp.md)).
3. **Tell your security team.** Deleting the message or commit is not enough, because copies may exist.
