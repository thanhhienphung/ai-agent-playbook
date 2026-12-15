# Prompts for BAs: Figma

Copy, paste and change the parts in `<angle brackets>`. These prompts work with [Talk to Figma](setup-talk-to-figma.md) and with the official Figma MCP server.

> [!TIP]
> With Talk to Figma, first **select** the frames in Figma, then ask. With the official server, paste a link to the frame instead (right-click the frame and choose **Copy link to selection**).

## Read and understand

**Describe a screen**

```text
Read my current selection in Figma. Describe this screen for a BA:
- purpose of the screen
- every field, button, link and message, with the exact text
- what happens when the user clicks each button (if prototype links exist)
Mark anything you are guessing.
```

**Write a screen spec** (uses the [`figma-screen-spec`](../../skills/figma-screen-spec/SKILL.md) skill)

```text
Use the figma-screen-spec skill on my current selection.
Screen name: <Checkout - Payment>. Related story: <PROJ-123 or paste it>.
```

**List missing states**

```text
Look at the selected frames. Which states are missing?
Check: empty, loading, error, success, no permission, very long text, offline.
Give me a table: state, is there a design (yes / no), question for the designer.
```

## Check against requirements

**Design vs acceptance criteria**

```text
Compare the selected screen with these acceptance criteria:
<paste criteria, or give the Jira key if the Atlassian MCP is connected>
Table: criterion, covered by the design? (yes / partly / no), evidence, question.
```

**Wording and terms check**

```text
Scan all text in the selected frames. Find:
- different words for the same thing (for example "order" and "purchase")
- spelling mistakes
- texts that do not match our glossary: <paste terms>
Do not change anything. Show me a list.
```

## Change the design (after you approve)

> [!WARNING]
> These prompts change the Figma file. Use a copy first, and approve each change.

**Add business rules as annotations**

```text
Add Figma annotations to the selected screen for these rules:
<rule 1>, <rule 2>.
Show me the exact annotation text and the target layer first. Wait for my OK.
```

**Update text on many screens**

```text
Use the text replacement strategy. In the selected frames, replace "<old text>" with "<new text>".
First list every place you will change. Wait for my OK.
```

## Flows and handover

**User flow from the prototype**

```text
Read the prototype links in the selected frames.
Write the user flow as a numbered list, then as a Mermaid flowchart I can paste into Confluence.
```

**Handover summary for developers**

```text
For the selected screen, write a handover note for developers:
components used, fields with rules, states, and open questions.
Keep it short. Use a table for fields.
```

## Good habits

- Select **only** the frames you need. Big selections are slow.
- Ask Claude to **mark guesses**. A design does not show every business rule.
- Keep "Show me first, wait for my OK" in any prompt that changes the file.
- Do not paste customer data into Figma or into prompts.
