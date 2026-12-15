# Install Claude Code

**Time:** about 15 minutes. **Level:** beginner. **You need:** a computer and a Claude account.

In this guide you install [Claude Code](https://code.claude.com/docs/en/overview), the AI Agent we use in this playbook.

> [!NOTE]
> Commands can change over time. If a step does not work, check the official page: [Claude Code setup](https://code.claude.com/docs/en/setup).

## Before you start

- [ ] A computer with **Windows 10/11**, **macOS**, or **Linux**, and internet.
- [ ] A **Claude account** that includes Claude Code (for example a paid Pro, Max, Team or Enterprise plan), or an Anthropic Console account. Ask your manager or IT team if your company gives you one.
- [ ] On a company laptop: check that you are **allowed to install software**. If not, ask IT to install it for you.

## Step 1: Open the terminal

The terminal is a window where you type commands.

- **Windows:** press the **Start** key, type `PowerShell`, and open **Windows PowerShell**.
- **macOS:** press **Cmd + Space**, type `Terminal`, and press **Enter**.

You should see a window with a blinking cursor. That is normal.

## Step 2: Run the install command

Copy **one** command for your computer, paste it into the terminal, and press **Enter**.

**Windows (PowerShell):**

```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS / Linux:**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Wait until it finishes. You do not need administrator rights.

## Step 3: Check that it works

1. **Close the terminal and open it again.** (This loads the new program.)
2. Run:

```bash
claude --version
```

✅ You should see a version number, for example `2.x.x`.

❌ If you see `claude is not recognized` or `command not found`, see [Troubleshooting](../troubleshooting.md#claude-command-not-found).

## Step 4: Make a work folder and start Claude Code

Claude Code works inside a folder. Make one for your AI work:

```bash
mkdir ai-workspace
cd ai-workspace
claude
```

## Step 5: Sign in

The first time, Claude Code asks you to sign in.

1. Choose your account type (Claude account or Console).
2. Your browser opens. Sign in and click **Authorize**.
3. Go back to the terminal. You should see a welcome message and a text box.

## Step 6: Say hello

Type this and press **Enter**:

```text
Hello! In simple words, what can you help me with as a Business Analyst?
```

🎉 If you get an answer, Claude Code is ready.

## Good to know

### Useful slash commands

Type these **inside** Claude Code (not in the normal terminal):

| Command | What it does |
| --- | --- |
| `/help` | Shows help and all commands |
| `/mcp` | Shows your MCP connections and lets you sign in to them |
| `/plugin` | Browse, install and manage plugins (skills and MCP servers) |
| `/clear` | Starts a fresh conversation |
| `/exit` | Leaves Claude Code |

### Permission questions

Before Claude Code changes files or calls a tool that writes data, it **asks you**. You will see options like *Yes* / *No*. Read the request first. Choose **No** if you are not sure.

### Prefer a window instead of a terminal?

The Claude desktop app also includes Claude Code. See the [official docs](https://code.claude.com/docs/en/overview) for the options available on your computer. The setup steps in this playbook use the terminal because they are the same for everyone.

## Next step

- ➡️ [Connect Jira and Confluence](../01-jira-confluence/README.md)
- ➡️ [Connect GitHub](../02-github/README.md)
