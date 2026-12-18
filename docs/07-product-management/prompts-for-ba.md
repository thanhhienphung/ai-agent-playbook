# Prompts for BAs: product management plugin

Copy, paste and change the parts in `<angle brackets>`. You need the plugin installed first: [Set up the plugin](setup.md).

> [!TIP]
> You can start a prompt with the skill name, for example `/product-management:write-spec`, or just ask in plain English. Naming the skill is useful when you want to be sure which one runs.

> [!IMPORTANT]
> Ask for a **draft first**. Say "show me first" or "do not create anything yet" before any step that creates or changes items in Jira, Confluence or another tool.

## Requirements: write a spec or PRD

**From a short idea**

```text
/product-management:write-spec <Customers want to pay with a QR code at checkout.>
Ask me the most important questions first, one at a time.
```

**From meeting notes or a request email**

```text
/product-management:write-spec
Here are the notes from the workshop with the <Finance> team:
<paste notes>
Write the PRD. Put anything we did not agree on under Open questions, with who should answer.
```

**From a Confluence page** (Atlassian connected)

```text
/product-management:write-spec
Read this Confluence page first: <https://your-company.atlassian.net/wiki/spaces/SPACE/pages/123456>
Turn it into a PRD in our template from CLAUDE.md. Do not change the page.
```

**Check an existing spec**

```text
Review this spec as a senior BA. Use the write-spec guidance.
List missing non-goals, requirements without acceptance criteria, unclear success metrics and open questions.
<paste the spec or the link>
```

## Discovery: synthesize research

**Interviews**

```text
/product-management:synthesize-research
Here are notes from <6> customer interviews about <the returns process>:
<paste notes>
Find the main themes, rank them by how often and how strongly they appear, and quote the evidence.
Do not include customer names in the result.
```

**Support tickets or survey answers**

```text
/product-management:synthesize-research
Attached is an export of <200> support tickets tagged "<checkout>". Group them into themes,
estimate how many tickets each theme has, and suggest which themes should become backlog items.
```

**Explore before you write**

```text
/brainstorm <Should we let customers edit an order after payment?>
Challenge my assumptions. End with the 3 riskiest assumptions and the cheapest way to test each.
```

## Planning: sprint and roadmap

**Plan a sprint**

```text
/product-management:sprint-planning <Sprint 24, 06/01/2027 to 17/01/2027>
Team: <4> developers, <1> QA. <Minh> is off 2 days.
Backlog: the top <15> items in Jira project PROJ, status "Ready".
Show the plan first. Do not change anything in Jira.
```

**Change priorities after news**

```text
/product-management:roadmap-update <The payment provider API is 3 weeks late.>
Here is our current roadmap: <paste or give the link>.
Show what moves, what depends on it, and two options to recover. Use Now, Next, Later.
```

**Prioritize a list of requests**

```text
/product-management:roadmap-update
Score these <10> change requests with RICE. Show the scores in a table and explain the top 3.
<paste the list>
```

## Reporting: stakeholder updates

**Weekly update for leadership**

```text
/product-management:stakeholder-update Weekly update for leadership, project <Checkout v2>.
Use Jira project PROJ and the Confluence page <link> for context.
Keep it under 200 words. Use Green, Yellow or Red status and list risks with an owner.
```

**Same news, different audiences**

```text
/product-management:stakeholder-update
Write the release of <QR payment> in three versions: for leadership, for the development team,
and for customers. Customers must not see internal names or ticket numbers.
```

**Escalate a risk**

```text
/product-management:stakeholder-update Risk escalation for <Checkout v2>.
The risk: <the bank has not signed the API contract>. Impact: <go-live may move by 2 weeks>.
Give options and the decision we need, and by when.
```

## Analysis: competitors and metrics

**Compare a feature with competitors**

```text
/product-management:competitive-brief <Order tracking in the mobile app>
Compare us with <competitor A> and <competitor B>, using only public information.
Show a feature table and list what we lack, what we do better, and what it means for our backlog.
```

**Explain the numbers after a release**

```text
/product-management:metrics-review <Last 4 weeks, checkout conversion>
Here are the numbers: <paste a table or attach a file>.
Compare with the target of <3.5%> and the 4 weeks before the release. What changed, and why might it have changed?
```

## Full workflows

**From a workshop to a Jira backlog** (with the [Atlassian plugin](../01-jira-confluence/README.md) and [ba-skills](../ba-skills-plugin.md))

```text
1. Use /product-management:write-spec on the workshop notes below. Show me the PRD.
2. After I approve, use the user-story-writer skill to write detailed stories for every P0 requirement.
3. Then use the spec-to-backlog skill to propose an Epic and tickets in project PROJ.
Stop after each step and wait for my OK. Do not create anything until I say "create".
<paste notes>
```

**From interviews to a decision**

```text
1. Use /product-management:synthesize-research on the interview notes below.
2. Use /brainstorm on the top theme: list solution options and the riskiest assumptions.
3. Write a one-page recommendation for the product owner with the option you suggest and why.
<paste notes>
```

**Friday reporting in 10 minutes**

```text
1. Use /product-management:stakeholder-update for leadership, project <Checkout v2>, from Jira project PROJ.
2. Use /product-management:roadmap-update to show what changed this week, if anything.
3. Put both in one draft. Do not send or publish it. I will review it first.
```

## Next step

Map these skills to each phase of your work in the [BA playbook](../ba-playbook.md).
