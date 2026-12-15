# Set up the Atlassian MCP (Jira + Confluence)

**Time:** about 10 minutes. **Level:** beginner.

Pick **one** option. Do not set up both B and C, or you will have the same connection twice.

- [Option A: Claude app (no terminal)](#option-a-claude-app-no-terminal)
- [Option B: Claude Code with the Atlassian plugin (recommended)](#option-b-claude-code-with-the-atlassian-plugin-recommended)
- [Option C: Claude Code, manual MCP only](#option-c-claude-code-manual-mcp-only)
- [Test your connection](#test-your-connection)
- [Tip: save your default project and space](#tip-save-your-default-project-and-space)

> [!NOTE]
> Server address used in this guide: `https://mcp.atlassian.com/v2/mcp` (v2 is the version Atlassian recommends for new setups). Source: [official README](https://github.com/atlassian/atlassian-mcp-server) and [Atlassian support](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/).

---

## Option A: Claude app (no terminal)

Use this if you chat with Claude on the web (claude.ai) or in the Claude desktop app.

1. Open the official Atlassian connector page: **<https://claude.ai/directory/connectors/atlassian>**
2. Click **Connect** (or **Add**).
3. A new window opens. **Sign in** with your Atlassian account.
4. **Choose your Atlassian site** (for example `your-company.atlassian.net`).
5. Read the permissions and click **Accept**.
6. Back in Claude, start a new chat. You should see Atlassian in the list of connectors (tools) for the chat.

> [!TIP]
> In the Claude desktop app you can also find it in **Settings**: look for **Connectors** (or **Extensions**) and search for **Atlassian**. Menu names change sometimes, so the direct link above is the easiest way.

Now go to [Test your connection](#test-your-connection).

---

## Option B: Claude Code with the Atlassian plugin (recommended)

The official Atlassian plugin installs **the MCP connection and a set of Skills** in one go.

**Step 1.** Open the terminal, go to your work folder, and start Claude Code:

```bash
cd ai-workspace
claude
```

**Step 2.** Inside Claude Code, add Atlassian's plugin marketplace:

```text
/plugin marketplace add atlassian/atlassian-mcp-server
```

**Step 3.** Install the plugin:

```text
/plugin install atlassian@atlassian
```

(It means: install the plugin named `atlassian` from the marketplace named `atlassian`.)

**Step 4.** If Claude Code asks you to restart, type `/exit` and then run `claude` again.

**Step 5.** Sign in to Atlassian:

1. Type `/mcp` and press **Enter**.
2. Use the arrow keys to select the **Atlassian** server, then choose **Authenticate**.
3. Your browser opens. Sign in, **choose your site**, and click **Accept**.
4. Go back to the terminal. The server should now show as **connected**.

Now go to [Test your connection](#test-your-connection).

---

## Option C: Claude Code, manual MCP only

Use this if you want only the connection, without the bundled skills.

**Step 1.** In the normal terminal (not inside Claude Code), run:

```bash
claude mcp add --transport http --scope user atlassian https://mcp.atlassian.com/v2/mcp
```

- `--transport http`: the server is in the cloud.
- `--scope user`: save it for you, in all folders. (Leave it out to save it only for the current folder.)
- `atlassian`: the name you give this connection.

**Step 2.** Check that it was added:

```bash
claude mcp list
```

**Step 3.** Start Claude Code with `claude`, type `/mcp`, select **atlassian**, choose **Authenticate**, and sign in with your browser (same as Option B, Step 5).

---

## Test your connection

Ask the agent:

```text
Which Atlassian sites and Jira projects can I access? Show only names and keys.
```

✅ You should see your site and a list of projects.

Then try Confluence:

```text
List 5 Confluence spaces I can access.
```

The agent may ask permission to use an Atlassian tool. Reading is safe, so you can choose **Yes**.

❌ Not working? See [Troubleshooting](../troubleshooting.md#mcp-server-shows-failed-or-disconnected).

---

## Tip: save your default project and space

You can tell the agent your usual Jira project and Confluence space once, so it does not search every time. This saves time and AI tokens.

In your work folder, create a file named `CLAUDE.md` (Claude Code reads it at the start of every session) and add:

```md
## Atlassian MCP

When you use the Atlassian MCP:
- Use Jira project key = YOURPROJ
- Use Confluence space key = YOURSPACE
- Use site = https://your-company.atlassian.net
- Return at most 10 results for Jira (JQL) and Confluence (CQL) searches.
- Always show me a preview and ask before you create or change anything.
```

Replace `YOURPROJ`, `YOURSPACE` and the site with your own values.

*This tip is adapted from the "Tips and tricks" section of the [official Atlassian MCP README](https://github.com/atlassian/atlassian-mcp-server) (Apache-2.0).*

## Next step

➡️ [Set up Atlassian Skills](setup-skills.md)
