# Prompts for BAs: GitHub

Copy, paste, and change the words in `<angle brackets>`. Replace `<owner>/<repo>` with the repository, for example `my-company/web-app`.

> [!TIP]
> **Safe habit:** add *"Show me first. Do not create or change anything yet."* to any prompt that writes data (issues, comments, labels).

## 1. Understand what is being built

```text
List the open Pull Requests in <owner>/<repo>.
For each one, give one plain-English sentence about what it changes for users.
```

```text
Explain PR #<number> in <owner>/<repo> for a non-technical reader:
what changes, which screens or features are affected, and any risks.
```

```text
Which files changed in PR #<number>? Group them by feature, not by folder.
```

## 2. Check against requirements

```text
Read the acceptance criteria in Jira ticket <PROJ-123>.
Then read PR #<number> in <owner>/<repo>.
Which criteria look covered, which look missing, and what should I ask the developer?
```

(This needs both the Atlassian MCP and the GitHub MCP.)

## 3. Release notes and reports

```text
List the PRs merged into main in <owner>/<repo> in the last 7 days.
Write release notes for customers in 3 groups: New, Improved, Fixed.
Do not mention internal names or technical details.
```

```text
Compare the last two releases of <owner>/<repo>. What changed for users?
```

## 4. Issues

```text
Find open issues in <owner>/<repo> that mention "<keyword>".
Show: number, title, labels, last update.
```

```text
Write a GitHub issue for this bug report. Use sections: Summary, Steps to reproduce,
Expected result, Actual result, Environment. Show me first. Do not create it yet.
<paste the bug report>
```

```text
Create the issue you showed me in <owner>/<repo>.
```

## 5. Learn the project

```text
I am a new BA on <owner>/<repo>. Read the README and the main folders.
Explain in simple words what this product does and how it is organized.
```
