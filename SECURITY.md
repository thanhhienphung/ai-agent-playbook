# Security Policy

This repository contains **guides only**. It does not run a service. But the guides teach you to connect an AI Agent to real company tools, so please read these rules.

## Golden rules for readers

1. **Never paste a token or password into the AI chat.** Store it in an environment variable or let the tool sign you in with your browser (OAuth).
2. **Give the smallest permission you need.** For GitHub, use a *fine-grained* token with access to only the repositories you need, and set an expiry date.
3. **Read before you approve.** The AI Agent will ask before it creates or changes things. Read the request. Say no if you are not sure.
4. **Do not share company or customer data** with tools that your company has not approved.
5. **If a token leaks** (for example, you pushed it to GitHub by mistake): revoke it right away, create a new one, and tell your security team.

## Report a problem in this repository

If you find a security problem in this repository (for example, a guide that leaks a secret or teaches an unsafe step), please **do not open a public issue**. Use GitHub's [private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability) on this repository instead.
