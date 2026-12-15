# Set up the GitHub MCP

**Time:** about 15 minutes. **Level:** beginner.

- [Step 1: Create a fine-grained token](#step-1-create-a-fine-grained-token)
- [Step 2: Save the token as an environment variable](#step-2-save-the-token-as-an-environment-variable)
- [Step 3: Connect](#step-3-connect)
  - [Option A: Official GitHub plugin (recommended)](#option-a-official-github-plugin-recommended)
  - [Option B: Manual .mcp.json file](#option-b-manual-mcpjson-file)
- [Test your connection](#test-your-connection)

> [!CAUTION]
> A token works like a password. **Never** paste it into the AI chat, a Jira ticket, a Slack message, or a file that you commit to GitHub.

---

## Step 1: Create a fine-grained token

A *fine-grained* token lets you choose exactly which repositories and actions are allowed. This is the safest type.

1. Open **<https://github.com/settings/personal-access-tokens/new>**
   (or: your avatar → **Settings** → **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**).
2. **Token name:** `claude-code-mcp`
3. **Expiration:** 30 or 90 days. (Short is safer. You can make a new one later.)
4. **Resource owner:** you, or your company's organization. Some organizations need an admin to approve the token.
5. **Repository access:** choose **Only select repositories**, then pick the repositories you need.
6. **Permissions → Repository permissions.** Start small:

   | Permission | Level | Why |
   | --- | --- | --- |
   | Metadata | Read-only | Required (added automatically) |
   | Contents | Read-only | Read files and code |
   | Issues | Read and write | Read and create issues |
   | Pull requests | Read and write | Read PRs and add comments |

   If you only want to **read**, choose *Read-only* everywhere.

7. Click **Generate token**.
8. **Copy the token now.** GitHub shows it only once. Keep this page open and go to Step 2.

---

## Step 2: Save the token as an environment variable

We save the token on your computer with the name `GITHUB_PERSONAL_ACCESS_TOKEN`. Claude Code reads it from there, so the token never appears in a chat or a config file.

The commands below **ask you to paste the token** in a hidden prompt, so the token is not saved in your command history.

### Windows (PowerShell)

1. Run these two lines. When asked, paste the token and press **Enter** (you will not see it, that is normal):

   ```powershell
   $secure = Read-Host "Paste your GitHub token" -AsSecureString
   [Environment]::SetEnvironmentVariable("GITHUB_PERSONAL_ACCESS_TOKEN", [System.Net.NetworkCredential]::new("", $secure).Password, "User")
   ```

2. **Close PowerShell and open it again.**
3. Check it (this prints only SET or NOT SET, never the token):

   ```powershell
   if ($env:GITHUB_PERSONAL_ACCESS_TOKEN) { "SET" } else { "NOT SET" }
   ```

> [!TIP]
> No terminal? Press **Start**, search **"Edit environment variables for your account"**, click **New**, and enter the name `GITHUB_PERSONAL_ACCESS_TOKEN` and the token as the value.

### macOS (Terminal, zsh)

1. Run this line. When asked, paste the token and press **Enter**:

   ```bash
   read -s "GH_TOKEN?Paste your GitHub token: " && echo "export GITHUB_PERSONAL_ACCESS_TOKEN=\"$GH_TOKEN\"" >> ~/.zshrc && unset GH_TOKEN
   ```

2. **Close Terminal and open it again.**
3. Check it:

   ```bash
   [ -n "$GITHUB_PERSONAL_ACCESS_TOKEN" ] && echo SET || echo "NOT SET"
   ```

> [!NOTE]
> This saves the token in the file `~/.zshrc` on your Mac. Do not share that file. If your company uses a password manager or secret manager, ask IT for the recommended way.

---

## Step 3: Connect

Pick **one** option.

### Option A: Official GitHub plugin (recommended)

The official plugin (made with GitHub, listed in Anthropic's official plugin directory) connects Claude Code to GitHub's cloud MCP server using your `GITHUB_PERSONAL_ACCESS_TOKEN`.

1. Start Claude Code in your work folder:

   ```bash
   cd ai-workspace
   claude
   ```

2. Install the plugin:

   ```text
   /plugin install github@claude-plugins-official
   ```

   If Claude Code says the marketplace is not found, add it first, then run the install again:

   ```text
   /plugin marketplace add anthropics/claude-plugins-official
   ```

3. If asked, restart Claude Code (`/exit`, then `claude`).
4. Type `/mcp`. You should see **github** as **connected**.

### Option B: Manual .mcp.json file

Use this to share the same setup with your team. Each person still uses their **own** token.

1. In your work folder, create a file named `.mcp.json` with this content:

   ```json
   {
     "mcpServers": {
       "github": {
         "type": "http",
         "url": "https://api.githubcopilot.com/mcp/",
         "headers": {
           "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"
         }
       }
     }
   }
   ```

   `${GITHUB_PERSONAL_ACCESS_TOKEN}` is **not** your token. It is a placeholder. Claude Code replaces it with the value of your environment variable. **Do not** type your real token in this file.

2. Start Claude Code with `claude`. It asks if you trust the MCP servers in this folder. Choose **Yes** for `github`.
3. Type `/mcp`. You should see **github** as **connected**.

---

## Test your connection

Ask the agent:

```text
Who am I on GitHub? Show only my username.
```

```text
List the 5 repositories I can access that were updated most recently.
```

✅ You should see your username and a list of repositories.

❌ Not working? See [Troubleshooting](../troubleshooting.md#github-401-or-403-error).

---

*Sources: [GitHub MCP Server install guide for Claude](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-claude.md) (MIT) and the [GitHub plugin](https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/github) in Anthropic's official plugin directory.*

## Next step

➡️ [Set up Skills for GitHub](setup-skills.md)
