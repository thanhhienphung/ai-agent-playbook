# Claude in Chrome: use your browser from Claude Code

With **Claude in Chrome**, Claude Code can open web pages in **your own Chrome browser**, click, type, read what is on the screen, read error messages, take screenshots and record short videos (GIFs). You type `/chrome` in Claude Code to manage it.

It is useful when a tool has **no MCP connector**, or when you want to **test a web app like a real user**.

## What a BA can do

| Task | Example |
| --- | --- |
| UAT / acceptance testing | "Open the staging site, try the checkout flow, and check each acceptance criterion of PROJ-123." |
| Better bug reports | Steps to reproduce, console errors, a screenshot or GIF, ready for Jira |
| Check a design | Compare the built page with the Figma design |
| Use web tools with no connector | Read an internal dashboard or admin page you can already open |
| Collect data | Copy a table from a web page into a CSV file |
| Repeat boring steps | Fill the same form many times from a CSV file (test data only) |

## How it works

![How Claude in Chrome works: you ask Claude Code, it uses the Chrome extension, you allow each new site, and it works in your Chrome tabs with your logins](../../assets/images/claude-in-chrome.svg)

- Claude opens **new tabs** and works in a **visible** Chrome window. You can watch every step.
- It uses the **logins you already have** in Chrome. No extra passwords or API keys.
- If it meets a **login page or a CAPTCHA**, it stops and asks you to do it.
- It asks for your **permission per website** before it acts there.

## Requirements

| You need | Details |
| --- | --- |
| Browser | Google Chrome (recommended). The Claude Code docs also list Microsoft Edge and other Chromium browsers. |
| Extension | **Claude in Chrome**, version 1.0.36 or later, from the [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) |
| Claude plan | A paid Claude plan: Pro, Max, Ultra, Team or Enterprise |
| Sign-in | Claude Code signed in with your Claude account (`/login`). It does **not** work with an API key. |
| Claude Code | A recent version. Check with `claude --version` and update if it is old. |

Not available:

- In **WSL** (Windows Subsystem for Linux). Use Claude Code on normal Windows instead.
- Through Amazon Bedrock, Google Cloud or Microsoft Foundry.
- In some company accounts. An admin may turn it off (for example, Zero Data Retention or HIPAA settings).

*Checked against the official docs on 15/12/2026.*

## Guides

1. [Set up Claude in Chrome](setup.md)
2. [Prompts for BAs](prompts-for-ba.md)

## MCP connector or browser?

| Use an MCP connector when | Use the browser when |
| --- | --- |
| A connector exists (Jira, GitHub, Google, Microsoft 365) | There is no connector for the tool |
| You need data fast and reliably | You need to **see** the page like a user (layout, flow, errors) |
| You run the same task often | You test a web app or check a design |

Connectors are faster and more stable. The browser is slower, because it clicks and reads pages step by step.
