# Prompts for BAs: Jira and Confluence

Copy, paste, and change the words in `<angle brackets>`.

> [!TIP]
> **Safe habit:** add *"Show me first. Do not create or change anything yet."* to any prompt that writes data. Review the preview, then say *"OK, create them."*

## 1. Find and understand

```text
Summarize this Confluence page in 5 bullet points for a new team member.
Then list open questions and unclear requirements.
<page link>
```

```text
Find all open bugs in project <PROJ> with priority High or Highest.
Show a table: key, summary, status, assignee, created date.
```

```text
Explain what "<internal term>" means in our company. Search Confluence and Jira, and give me the sources.
```

## 2. Write and create

```text
Read the spec page below and write user stories in this format:
"As a <role>, I want <goal>, so that <benefit>."
Add acceptance criteria in Given / When / Then.
Show me first. Do not create anything yet.
<page link>
```

```text
Create the stories you just showed me in Jira project <PROJ>, under Epic <PROJ-100>.
```

```text
Here are my meeting notes. Find the action items, the owner of each one, and the due date.
Then propose Jira tasks in project <PROJ>. Show me first.
<paste notes>
```

```text
Create a Confluence page in space <SPACE> titled "<title>".
Use these sections: Background, Goals, Scope, Out of scope, Requirements, Open questions.
Fill it with the information from <PROJ-123> and its linked tickets.
Show me the draft first.
```

## 3. Report

```text
Write a weekly status report for project <PROJ>:
done this week, in progress, blocked, and risks.
Keep it short, for a manager who has 2 minutes.
```

```text
Compare the stories in Epic <PROJ-100> with the requirements on this page.
Which requirements have no story? Which stories are not in the page?
<page link>
```

## 4. Clean up the backlog

```text
Find stories in project <PROJ> that have no acceptance criteria or no description.
List them. Do not change them.
```

```text
Find possible duplicate tickets in project <PROJ> about "<topic>". Explain why you think they are duplicates.
```

## 5. Update tickets

```text
Add a comment to <PROJ-123>: "<your comment>". Show me the comment first.
```

```text
Move <PROJ-456> to "In Review" and add a comment that the design is ready for review.
```

---

*Some example prompts are inspired by the "Example workflows" in the [official Atlassian MCP README](https://github.com/atlassian/atlassian-mcp-server) (Apache-2.0).*
