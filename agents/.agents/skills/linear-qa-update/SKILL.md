---
name: linear-qa-update
description: Rewrites the description of a Linear ticket for a QA audience: user-facing scenarios, no implementation details
---

# Linear QA Update

Rewrites (or adds to) a Linear ticket's description so that a QA reviewer can understand what changed and how to test it, without needing to read code.

## When to invoke

Use this skill when the user asks to:
- Update a Linear ticket for QA
- Add test scenarios to a ticket
- Rewrite a ticket description in non-technical terms
- Prepare a ticket for QA handoff

## What this skill does

1. Fetches the current Linear ticket via MCP.
2. Fetches the linked PR diff (if a GitHub PR is attached to the ticket) to understand what actually changed.
3. Rewrites the ticket description to preserve original context (the "why") and add two new sections written for QA:
   - **What changed** — user-facing description only. What the user sees and can do that they couldn't before. No Swift types, method names, property names, architectural patterns, or internal coordination details.
   - **Test areas** — concrete scenarios written as user actions and expected outcomes. Each scenario names the user's situation, what they tap/swipe/see, and what the correct result is.
4. Updates the ticket via MCP.

## Writing rules

**What changed section**
- Every bullet is a user-visible behaviour, not an implementation detail.
- Bad: "Added `allProviders: [Provider]` loaded alongside the existing provider load"
- Good: "Patients with more than one provider see a chevron next to the provider name in the chat header."
- Bad: "`chatAppeared()` is now async"
- Good: (this is not user-visible — omit it)
- If a change has no user-visible effect, leave it out entirely.

**Test areas section**
- Each scenario has a short bold heading (the situation), then bullet steps.
- Steps describe what the user taps/sees, not what the code does.
- Reference the user's situation where relevant (e.g. "as a patient with two providers").
- Include happy paths, edge cases, and regression areas (existing features that touch the changed screen).
- Bad: "Verify `isChatInputDisabled` is true after `providerSelected` is called"
- Good: "As a patient with a past provider: tap the provider name in the chat header, select the past provider. The chat history updates and the message input is disabled."

**Tone**
- Plain English. Short sentences. No jargon.
- Do not mention file names, class names, function names, Swift keywords, or architecture terms.
- Do not use em dashes. Use colons, commas, or new sentences instead.

## Output

Update the Linear ticket in place. Preserve any existing content above the new sections (original request, Figma embeds, stakeholder notes). Replace any existing Changes or Test areas sections with the new ones.

Do not print the full description back to the user — confirm the ticket URL and summarise what sections were added or replaced in one sentence.

## Input

The user provides a Linear ticket ID (e.g. `MOB-1292`). If no ID is given, ask for one before proceeding.

If no GitHub PR is attached to the ticket, ask the user to describe what changed before writing the sections.
