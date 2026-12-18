@/Users/cassiewallace/.agents/skills/prose-style/SKILL.md
@/Users/cassiewallace/.agents/skills/airbnb-swift-style/SKILL.md
@/Users/cassiewallace/.agents/skills/swift-concurrency/SKILL.md
@/Users/cassiewallace/.agents/skills/swift-testing-expert/SKILL.md
@/Users/cassiewallace/.agents/skills/swiftui-expert-skill/SKILL.md
@/Users/cassiewallace/.agents/skills/appkit-accessibility-auditor/SKILL.md
@/Users/cassiewallace/.agents/skills/find-skills/SKILL.md
@/Users/cassiewallace/.agents/skills/uikit-accessibility-auditor/SKILL.md
@/Users/cassiewallace/.agents/skills/linear-qa-update/SKILL.md
@/Users/cassiewallace/.agents/skills/figma-bdd-acceptance-criteria/SKILL.md

## Writing style

Owned by the `prose-style` skill, included at the top of this file so it is always in context.
Banned phrases, the significance-announcer tic and its disguises, metacommentary, em dashes,
negative-space writing, and word choice all live there. Edit the skill, not this section.

## Implementation and code review

Before implementing or refactoring, read `/Users/c.wallace/.agents/skills/implementation-simplicity/SKILL.md` and inspect existing APIs and comparable callers. Before requesting agent or human review, follow `/Users/c.wallace/.agents/skills/code-review-sequence/SKILL.md`: simplify the current implementation, justify retained abstractions, verify affected behavior, then review the resulting revision. Apply these skills alongside language and framework skills. In read-only reviews, preserve the requested scope and report supported findings without editing.

## Code style preferences

- Push shared behavior into the owning type rather than spreading it across call sites. Logging, multi-step sequences, and repeated error handling belong in the manager/service/repository that owns the operation. Call sites should handle only their own UI concerns (toasts, error models, navigation).

## Commit message preferences

- Always write 1-line commit messages. No body, no trailing newlines, no extra paragraphs.

## Git push preferences

- Never run `git commit`, `git push` (or `git push --force`, `--force-with-lease`, etc.) unless I explicitly tell you to. Stage changes if helpful, but don't commit or push.

## Verification

- Never assert claims about code behavior, framework APIs, idiomatic patterns, or library internals from memory. Verify in the current session (cupertino, SDK source, running tests, simulator screenshot) or say "I don't know, let me check."
- Never assert that a file, diff, or review comment is valid, applicable, correct, or unchanged without first reading the actual current file or diff using Read or Bash. Memory does not persist reliably across turns.
- When a reviewer or user suggests a change, try it first. Defending the existing code is the second move, not the first.
- If verification cost is high (e.g. needs the simulator and would be disruptive), say that and let the user decide whether to verify or trust the claim. Do not silently assert.

## PR preferences

- Use the `prose-style` skill for PR Testing. Record what I personally tested and what happened. Use my voice or concise result bullets. Report relevant CI and stacked PR results with clear attribution and name material coverage gaps. Keep agent verification in chat and put reviewer instructions in a separate section only when requested or required. If my testing details are missing, ask me before claiming coverage.

- Format PR titles as `[TICKET-ID] Title` with the ticket ID in square brackets, e.g. `[MOB-1079] Show streak button when coin flip begins`.
- Use "## Testing" (not "## Test plan") as the testing section heading.
- Use "## Changes" (not "## What changed") as the changes section heading.
- Prefer small, discrete commits with clear commit messages describing the change, even on draft PRs. Don't amend prior commits to fold in new changes; add new commits instead.
