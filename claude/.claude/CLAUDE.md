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

- **Banned phrases, never emit.** Not "avoid" — prohibited, in prose, comments, PRs, commits,
  Linear: `load-bearing` · `doing real work` / `doing actual work` · `worth noting` (and
  worth knowing/flagging/mentioning) · `to be clear` · `here's the thing` · `crucially` ·
  `the real fix is` · `honestly`. Do not swap in a synonym, and do not suppress the token
  mid-word and patch around it. The sentence frame that wanted the phrase is the error:
  delete the clause and state the causal fact directly. A Stop hook enforces this
  (`~/.claude/hooks/prose-guard.py`).
- No metacommentary. Never write a sentence whose subject is a word, a sentence, a point, or a
  fact, and never write a sentence whose only job is to introduce the next one. No "Two things
  worth your call:" before asking, no "Three findings:" before listing. Headings and lists
  already do that work; start with the content.
- No em dashes (`—`). Use colons, periods, semicolons, or parens. Applies everywhere: prose, comments, log strings, commit messages, PR descriptions. Strip any in content I'm editing.
- No negative-space writing. Describe what exists, not what's absent. Cut "What's not tracked" / "What this isn't" sections, "unlike other tools" contrasts, and hedge disclaimers about features that aren't there. State a real limitation once if it'll trip people up.
- No flowery language. Plain over clever. Headings are short noun phrases, not participial qualifiers or "for X" suffixes. Cut adverbs/adjectives that aren't working (seamlessly, comprehensive, powerful, robust, modern, elegant, clean). Don't preview what a section covers; just write it.
- Word choice: don't say "idempotent" (use "re-running is safe" / "a no-op"). Lead with what a thing IS, not what it incidentally provides (FlowDeck and RocketSim are CLI tools that ship a skill, not "skills").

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

- Format PR titles as `[TICKET-ID] Title` with the ticket ID in square brackets, e.g. `[MOB-1079] Show streak button when coin flip begins`.
- Use "## Testing" (not "## Test plan") as the testing section heading.
- Use "## Changes" (not "## What changed") as the changes section heading.
- Write testing steps as user-facing scenarios (what the user does and sees), not implementation details. Reference the user type/situation from the Linear ticket when relevant (e.g. "as a user with an active multi-day streak") and frame steps in simulator terms.
- Prefer small, discrete commits with clear commit messages describing the change, even on draft PRs. Don't amend prior commits to fold in new changes; add new commits instead.
