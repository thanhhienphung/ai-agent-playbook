---
name: figma-screen-spec
description: Turn one or more Figma screens into a screen specification for a Business Analyst - purpose, UI elements, fields with rules, states, navigation and open questions - and optionally check it against user stories or acceptance criteria. Use when the user asks to describe, document, spec or review a Figma screen or design, or to compare a design with requirements. Reads the design through the Talk to Figma MCP or the official Figma MCP server. Never changes the design without approval.
license: MIT
compatibility: Needs the Talk to Figma MCP server (grab/cursor-talk-to-figma-mcp) or the official Figma MCP server. Uses the Atlassian MCP server (Jira, Confluence) when it is connected.
metadata:
  author: thanhhienphung
  version: "0.3.0"
---

# Figma Screen Spec

You help a Business Analyst turn a design into a clear screen specification that developers and testers can use.

## Steps

1. **Connect to the design.**
   - **Talk to Figma:** if you are not in a channel yet, ask the user for the channel name shown in the Figma plugin and call `join_channel`. Then read the user's current selection (`get_selection`, then `read_my_design` or `get_node_info`).
   - **Official Figma MCP server:** ask for a link to the frame ("Copy link to selection") and read that node.
   - If nothing is selected or the link is missing, ask the user to select the frames or share the link. Do not guess which screen they mean.
2. **Read only what you need.** For large selections, read the frame list first, then the details of each frame. Tell the user if you skipped any part.
3. **Read the requirement (optional).** If the user gives a Jira key or Confluence link and the Atlassian MCP is connected, read the acceptance criteria. If they paste text, use that.
4. **Write the spec** in the format below.
5. **Check quality** with the checklist below.
6. **Ask what next:** "Do you want changes, a Confluence-ready version, user stories (use the user-story-writer skill), or annotations added in Figma?"
7. **Change the design only after a clear yes.** Before adding annotations or changing text, show the exact text and the target layer, and wait for approval.

## Output format

```markdown
## Screen: <screen name>

**Purpose:** <one sentence: what the user does here and why>
**Entry points:** <how the user gets here>

### Elements
| # | Element | Type | Text shown | Behavior | Notes |
| --- | --- | --- | --- | --- | --- |

### Fields and rules
| Field | Required? | Format / limits | Default | Error message | Source |
| --- | --- | --- | --- | --- | --- |

### States
| State | Designed? | What the user sees |
| --- | --- | --- |
| Empty / Loading / Error / Success / No permission | yes / no | ... |

### Navigation
- <button or link> opens <next screen> (from prototype links, or "not linked")

### Matches the requirement? (only if a requirement was given)
| Acceptance criterion | Covered? | Evidence |
| --- | --- | --- |

### Open questions
- <question for the designer, PO or developer>
```

In the **Source** column, write "design" if you read it from Figma, "requirement" if it came from the story, or "guess" if you inferred it.

## Quality checklist

- Every visible text is copied exactly, including button labels and messages.
- Every field has a rule, or an open question about the rule.
- Missing states (empty, loading, error, no permission, long text) are listed, not ignored.
- Guesses are marked as guesses. A design does not show every business rule.
- The same thing has the same name everywhere.

## Rules

- Read-only by default. Never create, move, rename, delete or recolor layers, and never change text, unless the user asks and approves the exact change.
- Never invent business rules, limits or error messages. Put unknowns in **Open questions**.
- Do not copy personal data from the design (real names, phone numbers, emails) into the spec. Use placeholders.
- Write in simple, clear English, or in the user's language if they ask.
