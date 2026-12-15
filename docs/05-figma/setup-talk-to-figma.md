# Set up Talk to Figma

**Time:** about 15 minutes. **Level:** beginner (you will copy a few commands into a terminal).

[Talk to Figma](https://github.com/grab/cursor-talk-to-figma-mcp) is a free, open-source (MIT) project. It lets Claude Code read and change the Figma file you have open, without the monthly tool-call limits of Figma's official MCP server. See [the overview](README.md#two-ways-to-connect) for the comparison.

## How it works

```mermaid
flowchart LR
    A[Claude Code] <-->|MCP| B[Talk to Figma<br>MCP server]
    B <-->|WebSocket<br>port 3055| C[Local relay server<br>bun socket]
    C <-->|WebSocket| D[Figma plugin<br>in your open file]
```

Three small parts run **on your computer**:

| Part | Simple meaning |
| --- | --- |
| **MCP server** | The plug that gives Claude Code the Figma tools |
| **Relay server** | A small "post office" that passes messages between Claude Code and Figma (on `localhost`, port `3055`) |
| **Figma plugin** | Runs inside your Figma file and does the reading and changing |

They find each other with a **channel** name, a bit like a meeting room code.

## Before you start

- [Claude Code](../00-basics/install-claude-code.md) is installed.
- [Git](https://git-scm.com/downloads) is installed (or you can download the project as a ZIP).
- A Figma account. The free plan is fine.
- To **change** a design you need edit access to the file. Tip: practice on a copy in your Drafts.

## Step 1: Install Bun

[Bun](https://bun.sh) is a tool that runs JavaScript programs. Talk to Figma needs it.

**Windows (PowerShell):**

```powershell
powershell -c "irm bun.sh/install.ps1|iex"
```

**macOS / Linux:**

```bash
curl -fsSL https://bun.sh/install | bash
```

Close the terminal and open a new one. Check:

```bash
bun --version
```

You should see a version number.

## Step 2: Download Talk to Figma

Choose a folder for your tools, then:

```bash
git clone https://github.com/grab/cursor-talk-to-figma-mcp.git
cd cursor-talk-to-figma-mcp
bun install
```

No Git? On the [project page](https://github.com/grab/cursor-talk-to-figma-mcp) click **Code > Download ZIP**, unzip it, open a terminal in that folder, and run `bun install`.

## Step 3: Start the relay server

In the `cursor-talk-to-figma-mcp` folder:

```bash
bun socket
```

You should see `WebSocket server running on port 3055`.

> [!IMPORTANT]
> **Keep this terminal window open** while you work. If you close it, Claude Code cannot talk to Figma.

## Step 4: Add the MCP server to Claude Code

Open a **second** terminal and run:

```bash
claude mcp add --scope user TalkToFigma -- bunx cursor-talk-to-figma-mcp@latest
```

- `--scope user` makes it available in all your projects.
- `@latest` always downloads the newest version. To stay on one version, use a version number instead, for example `cursor-talk-to-figma-mcp@0.3.5`.

Check it:

```bash
claude mcp list
```

You should see `TalkToFigma` in the list.

## Step 5: Install the Figma plugin

1. Open the [Talk to Figma plugin page](https://www.figma.com/community/plugin/1485687494525374295/cursor-talk-to-figma-mcp-plugin) in Figma Community and save or try the plugin.
2. Open your design file in Figma.
3. Run the plugin from the plugins menu (search for **Cursor MCP Plugin** or **Talk to Figma**).
4. In the plugin window, keep the port `3055` and click **Connect**.
5. The plugin shows **Connected to server in channel: `<channel name>`**. Copy the channel name.

> [!NOTE]
> The plugin says "Cursor" in some places because the project started with the Cursor editor. It works the same with Claude Code.

## Step 6: Connect Claude Code to your file

Start Claude Code (`claude`) and say:

```text
Use Talk to Figma. Join channel <paste the channel name>.
```

Claude uses the `join_channel` tool. Approve it when asked.

## Step 7: Test it

In Figma, select one frame (screen). Then ask:

```text
Read my current selection in Figma and describe this screen:
its purpose, every field and button, and the texts shown.
```

If Claude describes your screen, you are ready.

## Every day after setup

1. Run `bun socket` in the project folder (keep it open).
2. Open your Figma file and run the plugin, click **Connect**, and copy the channel name.
3. In Claude Code: "Join channel `<name>`".

The channel name changes each time the plugin connects.

## Skills and recipes

Talk to Figma does not include Claude Code skill files. Instead it has built-in **MCP prompts**: ready-made recipes for common design jobs.

| MCP prompt | What it helps with |
| --- | --- |
| `read_design_strategy` | How to read a design well |
| `design_strategy` | How to create or change designs well |
| `text_replacement_strategy` | Replace text across many screens safely |
| `annotation_conversion_strategy` | Turn manual notes into real Figma annotations |
| `swap_overrides_instances` | Copy changes from one component instance to others |
| `reaction_to_connector_strategy` | Turn prototype links into flow lines in FigJam |

In Claude Code, MCP prompts appear as commands. Type `/mcp__` and pick one from the list. Or just ask in plain English: "Use the text replacement strategy".

For BA work, install the **[`figma-screen-spec`](../../skills/figma-screen-spec/SKILL.md)** skill from this repository (it is in the [ba-skills plugin](../ba-skills-plugin.md)). It turns a selected screen into a screen spec with fields, rules, states and open questions.

## Safety

- **Community project.** Talk to Figma is not made or supported by Figma or Anthropic. Read the [project page](https://github.com/grab/cursor-talk-to-figma-mcp) before you use it at work, and follow your company's rules.
- **Changes are real.** Claude can change, move and delete layers. Work on a copy, keep Claude asking before each change (do not turn on auto-approve), and use **File > Show version history** in Figma to go back if needed.
- **Keep it local.** The relay server runs on `localhost`. Do not change it to accept connections from other computers.
- **Analytics.** The plugin sends anonymous usage data (plugin opens, command names, success or error) to Google Analytics. Its page says no file content or personal data is collected.
- **Stop when done.** Press `Ctrl + C` in the `bun socket` window and close the plugin.

## Common problems

| Problem | Fix |
| --- | --- |
| `bun` or `bunx` is not found | Close and reopen the terminal after installing Bun. |
| Plugin says **Not connected** | Is `bun socket` running? Check the port is `3055`, then click **Connect** again. |
| Port 3055 is already in use | Another `bun socket` is running. Close the other window, or restart your computer. |
| Claude says it is not in a channel | Copy the channel name from the plugin again and say "Join channel `<name>`". |
| `TalkToFigma` is not in `/mcp` | Run Step 4 again, then restart Claude Code. |
| Windows with WSL | Follow the [Windows + WSL guide](https://github.com/grab/cursor-talk-to-figma-mcp#windows--wsl-guide) in the project README. |

## Option: the official Figma MCP server

If you have a Dev or Full seat on a paid Figma plan, the official server is simpler. Inside Claude Code:

```text
/plugin install figma@claude-plugins-official
```

This installs Figma's MCP server **and** Figma's skills. Or add only the server:

```bash
claude mcp add --scope user --transport http figma https://mcp.figma.com/mcp
```

Then type `/mcp`, select **figma**, choose **Authenticate**, and click **Allow access** in the browser.

Remember the limits: Starter plans and View or Collab seats get **up to 20 tool calls per month**. Details: [Rate limits & access](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/) and [Set up the remote server](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/).

## Next step

[Prompts for BAs](prompts-for-ba.md)
