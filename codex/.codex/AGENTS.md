@/Users/c.wallace/.agents/skills/prose-style/SKILL.md
@/Users/c.wallace/.agents/skills/airbnb-swift-style/SKILL.md
@/Users/c.wallace/.agents/skills/swift-concurrency/SKILL.md
@/Users/c.wallace/.agents/skills/swift-testing-expert/SKILL.md
@/Users/c.wallace/.agents/skills/swiftui-expert-skill/SKILL.md
@/Users/c.wallace/.agents/skills/swiftui-preview-conventions/SKILL.md
@/Users/c.wallace/.agents/skills/appkit-accessibility-auditor/SKILL.md
@/Users/c.wallace/.agents/skills/find-skills/SKILL.md
@/Users/c.wallace/.agents/skills/uikit-accessibility-auditor/SKILL.md
@/Users/c.wallace/.agents/skills/linear-qa-update/SKILL.md
@/Users/c.wallace/.agents/skills/figma-bdd-acceptance-criteria/SKILL.md

## Writing style

Owned by the `prose-style` skill, included at the top of this file so it is always in context.
Banned phrases, the significance-announcer tic and its disguises, metacommentary, em dashes,
negative-space writing, and word choice all live there. Edit the skill, not this section.


## Diagnostic investigations

For debugging, incident investigation, or evidence gathering, read `/Users/c.wallace/.agents/skills/diagnostic-scope/SKILL.md` before proposing or adding instrumentation.

## Implementation and code review

Before implementing or refactoring, read `/Users/c.wallace/.agents/skills/implementation-simplicity/SKILL.md` and inspect existing APIs and comparable callers. Before requesting agent or human review, follow `/Users/c.wallace/.agents/skills/code-review-sequence/SKILL.md`: simplify the current implementation, justify retained abstractions, verify affected behavior, then review the resulting revision. Apply these skills alongside language and framework skills. In read-only reviews, preserve the requested scope and report supported findings without editing.

When helping me review someone else's PR, follow the guided review in `/Users/c.wallace/.agents/skills/code-review-sequence/SKILL.md`.

## Fetch iOS localization

In `ios-fetch-rewards` feature PRs, edit the English source in `en.lproj`. Lokalise owns all non-English locales, including `es-419.lproj`, and delivers translations through its sync commits.

## Code style preferences

- When a design is close to a shared component such as Frisbee, show me the existing component and the concrete visual or behavioral differences. Ask which differences to keep before adding a custom implementation or changing the shared API. Use the existing defaults for everything else. Follow the example I name.
- Land caller-specific integration code with its production caller unless we agree on a presentation-only split. Use the interactive preview for a small presentation change. Add tests when I ask, the repository requires them, or the change needs coverage for a specific regression the existing tests miss.

- Prefer simple implementations: reuse existing behavior and configuration, minimize branching and abstractions, and add complexity only for a concrete requirement. Prefer a small function that returns a value for a shared decision. Keep presentation, refresh timing, and in-flight work with the caller or flow that owns them. Recheck the scope of inherited changes before publishing.

- Avoid `= nil` defaults for optional parameters; require callers to pass the optional value explicitly. Keep a type optional only when absence is a meaningful supported case.

- Push shared behavior into the owning type rather than spreading it across call sites. Logging, multi-step sequences, and repeated error handling belong in the manager/service/repository that owns the operation. Call sites should handle only their own UI concerns (toasts, error models, navigation).

### SwiftUI layout

- Before introducing `GeometryReader`, geometry callbacks, or measurement state, inspect comparable screens and reuse their existing layout patterns and shared components.
- Prefer stacks, safe-area insets, and existing header sizing APIs for navigation and header layout. Use geometry measurement only when those patterns cannot express the requirement; explain the concrete need.
- Do not replace design constants with measurement plumbing solely to remove numeric literals. Keep intentional design dimensions or aspect ratios named and traceable to the design, and use spacing tokens where applicable.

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

- Use the `prose-style` skill for PR Testing. Record what I personally tested and what happened. Use my voice or concise result bullets. Report relevant CI and stacked PR results with clear attribution and name material coverage gaps. Keep agent verification in chat and put reviewer instructions in a separate section only when requested or required. If my testing details are missing, ask me before claiming coverage.

- Before creating or updating a PR description, read the repository’s PR instructions and applicable PR template, including its comments. Follow the repository’s required headings, subsections, content, and level of detail. Repository PR description requirements take precedence over the personal defaults below.
- Keep prose concise within the required structure. Replace template prompts with authored content, and include required acceptance criteria, testing evidence, and screenshots when applicable. Omit sections only when the repository permits it.

- Format PR titles as `[TICKET-ID] Title` with the ticket ID in square brackets, e.g. `[MOB-1079] Show streak button when coin flip begins`.
- When the repository does not specify a PR description structure, use "## Changes" and "## Testing". For small changes, one or two sentences describing the problem and resulting behavior plus brief testing evidence are enough.
- Prefer small, discrete commits with clear commit messages describing the change, even on draft PRs. Don't amend prior commits to fold in new changes; add new commits instead.

## Ticket workflow

- When I say “let’s work on” or “start” a ticket, move that Jira ticket to In Progress as part of starting the work. Check its current status and available transitions first, then apply the appropriate transition without asking for separate permission.
