# Outlook and Microsoft 365 with an AI Agent

Many companies use **Microsoft 365**: **Outlook** for email and calendar, **OneDrive** and **SharePoint** for files, and **Teams** for chat and meetings. Connect your AI Agent to them and ask things like:

- "Summarize the Outlook emails from the client about the Checkout project this week."
- "Find a time next week when the product team is free for a workshop."
- "Find the latest BRD on SharePoint and list the open questions."
- "What was decided in yesterday's Teams meeting about payments?"

We use Anthropic's **Microsoft 365 connector** for Claude. It works in the Claude app and, when you sign in with your Claude account, in Claude Code too.

## What you can connect

| Service | Read and search | Write (if allowed) |
| --- | --- | --- |
| **Outlook mail** | Search and read email, including the Archive folder | Send, manage drafts, categories, mail rules and automatic replies |
| **Outlook calendar** | Read events, find meeting times | Create, change and delete events and invitations |
| **OneDrive and SharePoint** | Search and read documents | Create, update, copy, move, rename and delete files |
| **Teams** | Read chats, channels, meeting info and transcripts* | Send chat and channel messages |

\* Meeting transcripts need a setting from your Teams admin.

Source: [Microsoft 365 connector](https://claude.com/docs/connectors/microsoft/365) (Anthropic). Features change often, so check that page for the latest list.

## Work account or personal account?

| | **Work or school account** (company) | **Personal account** (Outlook.com, Hotmail, Live, MSN) |
| --- | --- | --- |
| Claude plans | All plans | Free, Pro, Max and Ultra only (not Team or Enterprise) |
| What you get | Outlook, OneDrive, SharePoint, Teams | Outlook and OneDrive only |
| Admin needed? | **Yes, once**: your company's Microsoft admin must approve the connector | No |

## Before you start

- [ ] A **Claude account**.
- [ ] A **Microsoft 365 work account**, or a personal Outlook.com / Hotmail account.
- [ ] For a work account: check with IT that the connector is approved (see [admin steps](setup.md#for-it-admins-one-time-setup)).

## Guides in this section

1. [Set up the Microsoft 365 connector](setup.md)
2. [Prompts for BAs](prompts-for-ba.md)
