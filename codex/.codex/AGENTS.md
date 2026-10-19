@/Users/c.wallace/.agents/skills/prose-style/SKILL.md
@/Users/c.wallace/.agents/skills/airbnb-swift-style/SKILL.md
@/Users/c.wallace/.agents/skills/swift-concurrency/SKILL.md
@/Users/c.wallace/.agents/skills/swift-testing-expert/SKILL.md
@/Users/c.wallace/.agents/skills/swiftui-expert-skill/SKILL.md
@/Users/c.wallace/.agents/skills/appkit-accessibility-auditor/SKILL.md
@/Users/c.wallace/.agents/skills/find-skills/SKILL.md
@/Users/c.wallace/.agents/skills/uikit-accessibility-auditor/SKILL.md
@/Users/c.wallace/.agents/skills/linear-qa-update/SKILL.md
@/Users/c.wallace/.agents/skills/figma-bdd-acceptance-criteria/SKILL.md

## Writing style

Owned by the `prose-style` skill, included at the top of this file so it is always in context.
Banned phrases, the significance-announcer tic and its disguises, metacommentary, em dashes,
negative-space writing, and word choice all live there. Edit the skill, not this section.

## Code style preferences

- Push shared behavior into the owning type rather than spreading it across call sites. Logging, multi-step sequences, and repeated error handling belong in the manager/service/repository that owns the operation. Call sites should handle only their own UI concerns (toasts, error models, navigation).

### Frisbee spacing

- In projects using Frisbee, use its spacing tokens for padding, stack spacing, and layout insets whenever an exact token exists, including in previews (for example, `.space4x` for 16 points).
- Before finishing UI changes, inspect every added or modified spacing expression in the diff and replace matching numeric literals with Frisbee tokens. Passing SwiftFormat alone does not satisfy this check.
- Verify token values in Frisbee source or tests. Preserve exact design measurements when no token matches; do not round them to a token or substitute spacing tokens for unrelated dimensions such as corner radii.

## Commit message preferences

- Always write 1-line commit messages. No body, no trailing newlines, no extra paragraphs.

## Git push preferences

- Never run `git commit`, `git push` (or `git push --force`, `--force-with-lease`, etc.) unless I explicitly tell you to. Stage changes if helpful, but don't commit or push.

## Verification

- Never assert claims about code behavior, framework APIs, idiomatic patterns, or library internals from memory. Verify in the current session (cupertino, SDK source, running tests, simulator screenshot) or say "I don't know, let me check."
- Never assert that a file, diff, or review comment is valid, applicable, correct, or unchanged without first reading the actual current file or diff using Read or Bash. Memory does not persist reliably across turns.
- When a reviewer or user suggests a change, try it first. Defending the existing code is the second move, not the first.
- If verification cost is high (e.g. needs the simulator and would be disruptive), say that and let the user decide whether to verify or trust the claim. Do not silently assert.

## Reviewing API contracts

For changes that decode or map API responses, compare validation and fallback
behavior against the authoritative contract, including missing, unspecified, and
unknown enum values. Trace those inputs through decoding, mapping, and the
caller's error handling.

A PR description or test that confirms intentional behavior does not establish
correctness. Report actionable conflicts with the contract even when the
implementation and tests agree. If the contract is ambiguous or unavailable,
state the uncertainty. Regression tests should assert the contract's expected
outcome, including future unknown values.

## PR preferences

- Format PR titles as `[TICKET-ID] Title` with the ticket ID in square brackets, e.g. `[MOB-1079] Show streak button when coin flip begins`.
- Use "## Testing" (not "## Test plan") as the testing section heading.
- Use "## Changes" (not "## What changed") as the changes section heading.
- Write testing steps as user-facing scenarios (what the user does and sees), not implementation details. Reference the user type/situation from the Linear ticket when relevant (e.g. "as a user with an active multi-day streak") and frame steps in simulator terms.
- Prefer small, discrete commits with clear commit messages describing the change, even on draft PRs. Don't amend prior commits to fold in new changes; add new commits instead.
