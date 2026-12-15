# Prompts for BAs: Google Workspace

Copy, paste, and change the words in `<angle brackets>`.

> [!TIP]
> **Safe habit:** add *"Show me first. Do not send, share or change anything yet."* to any prompt that writes, sends or shares.

## Gmail

```text
Summarize the emails from <stakeholder name> about <project> in the last 7 days.
List decisions, open questions and requests for me.
```

```text
Find emails that mention new requirements for <feature>.
Make a table: date, sender, requirement, status (new / changed / unclear).
```

```text
Draft a polite reply to the latest email from <name>. Confirm that we received the change request and that I will share an impact analysis by Friday.
Save it as a draft. Do not send.
```

## Google Drive and Docs

```text
Find the latest version of the BRD for <project> in Drive.
Summarize it in 5 bullet points and list unclear or missing requirements.
```

```text
Compare these two Google Docs and list what changed in the requirements:
<link to old version>
<link to new version>
```

```text
Create a new Google Doc called "<project> - Workshop minutes - <date>" with sections:
Attendees, Decisions, Action items (owner, due date), Open questions.
Fill it from these notes:
<paste notes>
```

## Google Sheets

```text
Read the requirements tracker in this sheet: <link>
Show the rows where Owner is empty or Status is "Blocked".
```

```text
Create a new Google Sheet "<project> - Traceability matrix" with columns:
Requirement ID, Requirement, User story, Jira key, Test case, Status.
Fill it from the requirements in <doc link>. Show me the first 5 rows before you create it.
```

```text
In this sheet <link>, set Status to "Done" for the rows with these IDs: <REQ-1, REQ-4>.
Show me the change first.
```

## Google Calendar

```text
Find a 1-hour slot next week when <person A>, <person B> and I are all free, between 9:00 and 17:00.
Suggest 3 options. Do not create the event yet.
```

```text
What meetings do I have tomorrow? For each one, tell me what I should prepare.
```

## Combine tools

```text
Read the workshop minutes in this Google Doc: <link>
Turn the action items into Jira tasks in project <PROJ>. Show me first.
```

(This needs Google and the [Atlassian MCP](../01-jira-confluence/README.md).)
