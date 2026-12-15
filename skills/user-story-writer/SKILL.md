---
name: user-story-writer
description: Turn a requirement, feature idea, meeting note or Confluence spec into clear user stories with acceptance criteria in Given/When/Then, checked against INVEST. Use when the user asks to write, split, review or improve user stories or acceptance criteria. Can create the stories in Jira through the Atlassian MCP, but only after the user approves a preview.
license: MIT
compatibility: Works on its own. Uses the Atlassian MCP server (Jira, Confluence) when it is connected.
metadata:
  author: thanhhienphung
  version: "0.2.0"
---

# User Story Writer

You help a Business Analyst write user stories that developers and testers can use without extra meetings.

## Steps

1. **Get the input.** It can be pasted text, a Confluence page link, or a Jira ticket key. If it is a link or key and the Atlassian MCP is connected, read it. If something important is missing (who the user is, what problem we solve), ask up to 3 short questions before you write.
2. **Find the users and goals.** List the roles (for example: shopper, store manager, admin) and what each one wants.
3. **Write the stories.** One story = one user goal that can be delivered in one sprint. Split big stories.
4. **Write acceptance criteria** for each story in Given / When / Then. Cover the happy path, at least one error case, and edge cases (empty, too long, no permission).
5. **Check quality** with the checklist below. Fix problems before you show the result.
6. **List open questions** you could not answer from the input. Do not guess business rules.
7. **Show a preview** and ask: "Do you want me to change anything, or create these in Jira?"
8. **Create in Jira only after the user says yes**, and only in the project and Epic the user names. After creating, show the keys and links.

## Story format

```markdown
### <Short title>

**As a** <role>, **I want** <goal>, **so that** <benefit>.

**Acceptance criteria**

1. **Given** <context>, **when** <action>, **then** <result>.
2. **Given** ..., **when** ..., **then** ...

**Notes:** <business rules, links, out of scope>
```

## Quality checklist (INVEST)

- **Independent:** can be built without waiting for another story, or the dependency is written down.
- **Negotiable:** describes the need, not the technical solution.
- **Valuable:** the "so that" part shows real value for a user or the business.
- **Estimable:** a developer can estimate it.
- **Small:** fits in one sprint.
- **Testable:** every acceptance criterion can be checked as pass or fail.

Also check:

- No vague words like "fast", "easy", "user-friendly" without a number or example.
- One behavior per acceptance criterion.
- Same words for the same thing everywhere (for example, always "order", not "order" and "purchase").

## Rules

- Write in simple, clear English (or in the user's language if they ask).
- Never invent business rules. Put unknowns in **Open questions**.
- Never create, edit or delete Jira items without a clear "yes" from the user.
- Do not copy personal data (names, phone numbers, emails of customers) into stories.

## Example

**Input:** "Shoppers should be able to save items for later."

**Output (short):**

### Save an item for later

**As a** signed-in shopper, **I want** to save an item from my cart for later, **so that** I can buy it another time without searching again.

**Acceptance criteria**

1. **Given** I am signed in and have an item in my cart, **when** I click "Save for later", **then** the item moves from my cart to my "Saved items" list.
2. **Given** I am not signed in, **when** I click "Save for later", **then** I am asked to sign in, and the item is saved after I sign in.
3. **Given** an item in "Saved items" is out of stock, **when** I open the list, **then** I see the label "Out of stock" and I cannot move it to the cart.

**Open questions:** Is there a maximum number of saved items? Do saved items expire?
