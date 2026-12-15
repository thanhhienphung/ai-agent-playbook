# Set up Claude in Chrome

**Time:** about 10 minutes. **Level:** beginner.

Check the [requirements](README.md#requirements) first: a paid Claude plan, Google Chrome, and Claude Code signed in with your Claude account.

## Step 1: Install the extension

1. Open **Google Chrome**.
2. Go to the [Claude in Chrome page in the Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn).
3. Click **Add to Chrome**.
4. Sign in with your **Claude account**. Use the **same account and organization** as in Claude Code.
5. Pin it: click the puzzle icon in the Chrome toolbar, then the pin next to **Claude**.

## Step 2: Check your Claude Code sign-in

In Claude Code, type:

```text
/status
```

You should see your Claude account and **Organization**. If you use an API key, sign in with your Claude account instead:

```text
/login
```

## Step 3: Turn on the browser in Claude Code

Start Claude Code with the browser turned on:

```bash
claude --chrome
```

The first time, a short message explains site permissions. Press **Enter** to continue.

Or, inside Claude Code, type:

```text
/chrome
```

When Claude Code finds the extension, it may also ask **"Claude in Chrome extension detected"**. Choose **Yes, use my browser**.

## Step 4: Test it

Ask:

```text
Go to code.claude.com/docs, click on the search box, type "hooks",
and tell me what results appear.
```

A new Chrome tab opens and you can watch Claude work. When Claude asks to act on a website, approve it.

## The `/chrome` menu

Type `/chrome` at any time to:

| What | When |
| --- | --- |
| See the **Status** | Check that the extension is connected |
| **Reconnect extension** | Status says "Not connected", or it stopped working |
| Manage **permissions** | Change which websites Claude may act on |
| Choose a **browser** | You have more than one connected browser |
| Turn it on **by default** | So you do not need `--chrome` every time |

> [!NOTE]
> Turning it on by default makes Claude Code load the browser tools in every session. This uses more of the context window (the agent's short-term memory). Turn it on only if you use the browser often.

To start one session **without** the browser: `claude --no-chrome`.

To see the browser tools: type `/mcp`, select `claude-in-chrome`, then **View tools**.

## Website permissions

- Before Claude acts on a new website, Claude Code asks you. The message starts with **"Claude in Chrome wants to"**.
- You can allow one action, or allow all actions on that site for the current session.
- Your company admin may block some websites or turn the feature off.

## What Claude can and cannot do

| Claude can | Claude cannot / will not |
| --- | --- |
| Open new tabs (grouped in a Chrome tab group for your session) | Solve CAPTCHAs or type your passwords. It asks you to do it. |
| Use websites where you are already logged in | Click through JavaScript pop-ups (alert, confirm). Close them yourself. |
| Click, type, fill forms, scroll | Upload secret files such as `.env`, `.pem`, `.key` or files under `.ssh` |
| Read page text, console errors, network requests | Upload more than 10 MB of files at once |
| Take screenshots and record GIFs | Work in WSL |

When you run `/clear`, the Chrome tab group of that session is closed.

## Safety

> [!WARNING]
> Claude can use **every website you are logged in to** in that Chrome profile: email, banking, admin tools. Be careful what you ask.

- **Use a separate Chrome profile** for AI work, logged in only to the sites you need. *(Our tip, not an official rule.)*
- **Never ask Claude to buy, pay, delete, or send** anything without checking each step yourself.
- **Web pages can contain hidden instructions** for AI (this is called *prompt injection*). Use trusted sites, and stop Claude (press `Esc`) if it does something you did not ask for.
- **GIFs and screenshots show everything** on the screen, including account details. Check them before you share.
- **Use test data** in staging and test systems. Do not enter real customer data.
- Follow your company's rules. Read Anthropic's article [Use Claude in Chrome safely](https://support.claude.com/en/articles/12902428).

## Common problems

| Problem or message | Fix |
| --- | --- |
| "Browser extension is not connected" | Check Chrome is open and the extension is signed in. Run `/chrome` and choose **Reconnect extension**. If your company uses an IP allowlist, ask IT to allow `bridge.claudeusercontent.com`. |
| `/chrome` shows the extension as "Not detected" | Install or turn on the extension at `chrome://extensions`, then restart Chrome and Claude Code. |
| It worked, then stopped | The extension went idle. Run `/chrome` and choose **Reconnect extension**. |
| "No tab available" | Ask Claude to open a new tab and try again. |
| "Receiving end does not exist" | Run `/chrome` and choose **Reconnect extension**. |
| "No browsers are connected" | Check Chrome is running and signed in, and your network allows `bridge.claudeusercontent.com`. |
| Wrong account or organization | The extension and Claude Code must use the same organization. Check `/status`. |
| Claude is stuck on a page | A pop-up may block it. Close the pop-up yourself, or ask for a new tab. |
| `--chrome` does nothing | You may be signed in with an API key. Run `/login` with your Claude account. |

More: [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome) (official docs, includes Windows-specific fixes) and [Getting started with Claude in Chrome](https://support.claude.com/en/articles/12012173-getting-started-with-chrome).

## Next step

[Prompts for BAs](prompts-for-ba.md)
