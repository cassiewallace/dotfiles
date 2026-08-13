---
name: prose-style
description: Use in every response. Governs Cassie's phrasing rules for prose, comments, commits, PRs, and Linear: the banned-phrase list, the significance-announcer tic and its disguises, and the rewrite to apply instead.
---

# Prose style

Applies to every surface: chat replies, code comments, commit messages, PR descriptions, Linear
tickets, docs. A Stop hook (`~/.claude/hooks/prose-guard.py`) blocks the turn on the literal
patterns. The hook is a backstop, not the rule. Passing it is not the goal; not reaching for the
frame is.

## The significance-announcer tic

The recurring failure is a clause whose only job is to tell the reader that what follows matters,
instead of just saying the thing. It is a verbal tic. Cut it permanently.

The tokens are banned, and so is the frame. Suppressing the banned words and keeping the frame is
the same error with better camouflage. Every row below is the same mistake:

| Reached for | Write instead |
|---|---|
| "worth knowing / noting / flagging / mentioning: X" | "X" |
| "worth stating plainly: X" | "X" |
| "worth saying / repeating / emphasizing / spelling out: X" | "X" |
| "a negative result worth stating plainly: X" | "X" |
| "to put it plainly, X" / "put bluntly, X" | "X" |
| "worth your call / while / time" | state the decision, then ask |
| "one thing to know: X" | "X" |
| "something to keep in mind: X" | "X" |
| "keep in mind that X" / "bear in mind X" | "X" |
| "for what it's worth, X" | "X" |
| "of note: X" / "notably, X" | "X" |
| "two things that came up: A, B" | "A. B." |
| "two things I did not touch: A, B" | "A. B." |
| "a few findings:" / "three things:" before a list | start the list |
| "someone should X" | name who, or say "unverified: X" |

A heading or a list already signals that its contents matter. Adding a preamble that counts the
items or rates their importance is pure padding. Start with the content.

`worth` followed by a speech-act verb is always this tic, whatever the verb: stating, saying,
noting, repeating, emphasizing, spelling out, pointing out, being explicit about. The list is open,
so do not treat the enumerated ones as the boundary. `worth` followed by an *action* is a real value
judgment and is fine: "the refactor is worth doing", "that hop is not worth optimizing".

Rating a result before delivering it is the same move. "It is a negative result worth stating
plainly: the flag had no effect" carries one fact. Write that fact. Whether it is negative, and
whether it deserves plain statement, is the reader's call and is visible from the fact itself.

### Test before sending

For each sentence: delete it and check whether the reader loses a fact. If not, it was announcing
rather than saying. Delete it.

If a caveat genuinely matters, state the caveat itself as the sentence. "I did not build-verify the
merge" is a fact. "One thing to flag: I did not build-verify the merge" is the same fact wearing a
preamble.

## Banned outright

Never emit, in any surface. Do not substitute a synonym, and do not suppress the token mid-word and
patch around it.

- `load-bearing`
- `doing real work` / `doing actual work`
- `worth noting` and every variant above
- `to be clear` / `let me be clear` / `let me be direct`
- `here's the thing`
- `the real fix is` / `the real issue is` / `the real problem is`
- `the operative word` / `is the point`
- `crucially`
- `at the end of the day`
- `honestly` / `to be honest` (self-certifying hedge; state the assessment)
- em dash (`—`). Use colons, periods, semicolons, or parens.

## Related rules

- No metacommentary. Never write a sentence whose subject is a word, a sentence, a point, or a
  fact, and never write a sentence whose only job is to introduce the next one.
- No negative-space writing. Describe what exists, not what is absent. State a real limitation once
  if it will trip someone up.
- No flowery language. Plain over clever. Headings are short noun phrases. Cut adverbs and
  adjectives that are not working (seamlessly, comprehensive, powerful, robust, modern, elegant,
  clean).
- Do not say `idempotent`. Say "re-running is safe" or "a no-op".
- Lead with what a thing IS, not what it incidentally provides. FlowDeck and RocketSim are CLI tools
  that ship a skill, not "skills".

## When the hook blocks a turn

The hook's feedback names the matched token. Do not treat it as a find-and-replace request. Find the
sentence frame that wanted the token and delete the frame. Then re-read the rewritten sentence and
check it against the disguise table above, because the reflex is to swap one row for another.
