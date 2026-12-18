# Contributing

Thank you for helping! This playbook is for people who are **new to IT**. Every change should keep it easy to read.

## Ways to help

- Fix a typo, a broken link, or an old screenshot.
- Tell us a step did not work for you (open an [issue](https://github.com/thanhhienphung/ai-agent-playbook/issues/new/choose)).
- Suggest a new topic (use the **Guide request** issue template).
- Write a new guide (start from [`templates/guide-template.md`](templates/guide-template.md)).

## Writing rules

1. **Clear language.** Short sentences. One idea per sentence. Common words over jargon.
2. **Explain every new word** the first time you use it, or link to the [Glossary](docs/00-basics/glossary.md).
3. **One action per step.** Tell the reader what they should see after each step.
4. **No secrets.** Never put a real token, password, email, or company name in examples. Use `YOUR_TOKEN_HERE`, `your-site.atlassian.net`, `PROJ-123`.
5. **Link to the official source** for commands that may change.
6. **Credit what you reuse.** If you copy or adapt content from another open-source project, add it to the *Credits* section of the README and keep its license notice.
7. **Plain, professional style.** Do not use emoji, arrow symbols, long dashes or decorative icons in guides, tables or headings. Write the words instead:
   - Menu paths: `Settings > Connectors` (use `>`).
   - Steps: "Run `/chrome`, then choose **Reconnect extension**" (use words such as *then* or *and*).
   - Lists of links: separate them with commas.

## Diagrams and images

- **Use SVG files** in `assets/images/`, not Mermaid blocks or screenshots. SVG files look the same on GitHub and on the website, and stay sharp on any screen.
- **Build them with the script.** All diagrams come from [`tools/diagrams/build_diagrams.py`](tools/diagrams/build_diagrams.py). Change the script, then run `python tools/diagrams/build_diagrams.py` from the repository root. Do not edit the SVG files by hand.
- **Keep one style:** navy `#2a2b86` for text and lines, and gold `#fcaf16` only as a fill for the one or two things the reader must notice. No shadows, gradients or emoji.
- **Write useful alt text** that says what the diagram shows, for readers who cannot see it.
- **No real data.** Use example names such as `PROJ-123`, never real customers, people or company systems.

## Workflow

1. Create a branch from `main`, for example `docs/add-notion-guide`.
2. Make small commits with clear messages. We use [Conventional Commits](https://www.conventionalcommits.org/):
   - `docs: ...` for guides
   - `feat(skills): ...` for new example skills
   - `fix: ...` for corrections
   - `chore: ...` for config and housekeeping

   Commit message rules:
   - **Subject line:** `type(scope): summary`, in the imperative mood ("add", not "added"), lowercase after the colon, no full stop, up to about 72 characters.
   - **Body (optional):** after one blank line, explain **what** changed and **why**, wrapped at about 72 characters. Use `-` for list items.
   - **Plain text only:** no emoji, arrow symbols or long dashes.
   - One topic per commit. Do not mix a new guide with unrelated fixes.

   Example:

   ```text
   docs(figma): add setup steps for Talk to Figma

   Explain how to run the local relay server, add the MCP server to
   Claude Code and connect the Figma plugin with a channel name.
   ```
3. Open a Pull Request to `main` and fill in the template.
4. Wait for a review. Do not merge your own Pull Request without a review.
5. After the merge, the website [thanhhienphung.github.io/ai-agent-playbook](https://thanhhienphung.github.io/ai-agent-playbook/) updates by itself, usually in a few minutes.

## Code of Conduct

By taking part, you agree to follow our [Code of Conduct](https://github.com/thanhhienphung/ai-agent-playbook/blob/main/CODE_OF_CONDUCT.md).
