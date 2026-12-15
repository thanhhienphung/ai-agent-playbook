# Prompts for BAs: Claude in Chrome

Copy, paste and change the parts in `<angle brackets>`. Start Claude Code with `claude --chrome`, or turn the browser on with `/chrome`.

> [!TIP]
> Use **staging or test** websites and **test data**. Say "stop and ask me" before any step that saves, sends or pays.

## Test a web app (UAT)

**Check acceptance criteria**

```text
Open <https://staging.example.com/cart>. I am already logged in.
Test these acceptance criteria one by one:
<paste criteria, or give the Jira key if the Atlassian MCP is connected>
For each one: steps you did, expected result, actual result, pass or fail.
Do not place a real order. Stop and ask me before any payment step.
```

**Try the error cases**

```text
On <page URL>, test the form with wrong input:
empty required fields, too long text, wrong email format, special characters.
Table: input, message shown, is the message clear? (yes / no).
```

## Write a bug report

```text
On <page URL>, do these steps: <step 1>, <step 2>.
If something goes wrong, collect:
- exact steps to reproduce
- expected vs actual result
- console errors (only errors, not all logs)
- a screenshot
Then write a Jira bug in this format: Summary, Steps, Expected, Actual, Evidence, Environment.
Show me first. Do not create the ticket yet.
```

**Record a short demo or bug video**

```text
Record a GIF while you go through the sign-up flow on <page URL> with test data.
Save it and tell me the file path.
```

## Check a design

```text
Open <page URL> and compare it with this Figma screen: <Figma link or description>.
List differences in texts, fields, buttons, order and colors.
Mark small visual differences as "minor".
```

## Read web tools that have no connector

```text
Open <internal dashboard URL>. Read the numbers in the "<widget name>" section
and summarize them in 5 bullet points. Do not click any button that changes data.
```

## Collect data

```text
Open <page URL>. Copy the table "<table name>" into a CSV file named <file-name>.csv
in this folder. Keep the column names. Tell me how many rows you saved.
```

## Good habits

- Give the **exact URL**. Claude is faster when it does not need to search.
- Ask for **only errors** from the console. Full logs are long.
- Watch the first run. Press `Esc` to stop Claude at any time.
- Prefer an MCP connector when one exists (Jira, GitHub, Google, Microsoft 365). It is faster and more reliable.
