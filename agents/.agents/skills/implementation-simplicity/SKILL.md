---
name: implementation-simplicity
description: Use when implementing or refactoring code, preparing a change for review, or evaluating whether new state, wrappers, protocols, helpers, or custom infrastructure are necessary.
---

# Implementation Simplicity

Choose the simplest design that preserves the required behavior. Apply this throughout implementation and before every handoff, even when tests pass and reviewers find no defects. Use established project patterns and carry forward lessons from earlier reviews when the same constraints apply.

## Before implementation

Plan the smallest change a teammate can review in one pass. Start from the original behavior and consider what can stay in place. When revising a PR, measure its full diff first. Simplify the implementation before considering a split. Preserve required behavior and regression coverage.

For inherited work, inspect the full change against the intended base before editing, including staged, unstaged, and untracked files. Identify the parts that fulfill the current request and the parts whose production callers belong to separate work. Preserve existing user edits outside the requested scope.

1. Identify the behavior and constraints the change must preserve.
2. Search the codebase, installed dependencies, and relevant platform APIs for an existing solution. Read its implementation or authoritative documentation and representative call sites. Verify availability and behavior in the current session.
   Before adding a lifecycle observer or callback, trace how the production caller already handles the same event. Reuse that path when it covers the required timing and lifetime. If it falls short, state the missing guarantee before adding a new path. Repeat this check after splitting or narrowing the change.
3. Start with direct use or composition of the existing solution. For a shared decision, first try a function that returns a value. Before adding a class, observer, or mutable state, name its production owner and the current requirement that needs it. For each added abstraction, explain what the simpler option cannot express.

4. Identify the current production caller or the intended caller if integration is deferred. Inspect the closest existing implementation and identify the smallest remaining gap. When production wiring is deferred, keep caller-specific helpers and dependencies with that work. Keep presentation-only code in the current change when that split is part of the agreed scope.

## Shared session state

When session state must outlive individual presentations, keep it with the existing caller or application owner that controls its lifetime. Have the caller resolve the session and pass it explicitly to the composer. Keep the composer focused on constructing the feature. When moving member-scoped state, verify that reopening for the same member reuses the session and that a different member starts fresh.

## Follow the user's example

When the user points to a concrete implementation as the pattern to follow, read that code and a call site. Match its division of responsibilities and its shape before considering another approach. If the example uses a plain state struct, keep state in a plain struct and leave presentation with the existing component.

When the user corrects the approach by naming an example, return to that example and remove the mismatched code. Check the resulting diff against the example before review. If a requirement prevents following it, explain the specific mismatch and get agreement before substituting a different design.

## Fetch iOS localization

For a feature copy change in `ios-fetch-rewards`, add or update the key in the owning `en.lproj` strings file. Lokalise syncs the corresponding translations to non-English locales.

## Frisbee UI

For any new or changed UI in a project that uses Frisbee, use existing Frisbee components wherever they meet the requirement.

1. Before writing UI, search the local Frisbee source and the installed design-system dependency for views, modifiers, and configurations by behavior. Read a comparable feature call site and trace it to the shared implementation. A search for a proposed view name alone can miss a component exposed by a modifier.
2. Try the existing component through its normal presentation API. Identify what the existing caller gets for layout, sizing, actions, illustration, fallback, and accessibility. Keep those defaults and limit changes to the gap the feature requires.
3. When a design is close to Frisbee and differs in a concrete way, tell Cassie which component and caller you found, what reuse would look like, and which visual or behavioral details differ. Ask which differences to keep and recommend aligning to Frisbee when appropriate. Wait for her direction before implementing a workaround, custom UI or asset, or shared API change for the gap. Continue any work independent of that decision. Apply her direction directly if she has already resolved the difference.
4. Before review, check each new or changed UI surface against the Frisbee implementation and its existing callers. Remove duplicate layout, illustrations, and fallback behavior covered by Frisbee.

## Before review

If the repository checks PR size in Danger or similar CI tooling, run its size rule against the intended base before creating the review commit. Report the measured score and whether it warns or blocks.

Read the current diff and inspect each added layer, state variable, branch, observer, filter, and construction path:

- Replace custom plumbing when an existing API satisfies the required behavior.
- Remove state and checks already guaranteed by the event source or owning type.
- Give each fact one owner. Derive presentation from that state. Keep separate state only for a distinct lifetime or decision, such as whether the UI already handled an event.
- Trace callbacks end to end. Remove callbacks that only synchronize duplicate state and wrappers that only forward calls. Preserve required ordering, cancellation, and lifetime guarantees.
- Review the whole flow after a refactor. Check whether the change removed decisions or duplication, or just moved them across more files. Simplify again when the caller still coordinates work the new owner can handle.
- Prefer direct injection through an existing interface when an intermediary protocol only forwards a dependency. Keep a boundary when its actual implementation enforces a necessary invariant.
- Consolidate equivalent initialization and failure-construction paths; keep meaningful recovery differences explicit.
- Reuse existing test helpers and retain tests for distinct behaviors.

For each retained abstraction, briefly record the requirement, simpler alternative inspected, and concrete gap. Keep this in working notes or a concise handoff; add code comments only where future maintainers need the rationale.

When the inspected alternative can meet the requirements, try the simpler implementation within the authorized scope and verify the affected behavior. When inspection establishes a missing required guarantee, retain the necessary complexity and record that evidence. For event streams, check registration timing, buffering, cancellation, and lifetime when relevant. For sensitive requests, preserve retry, logging, and storage protections. State uncertainty when verification is unavailable.

For example, a callback observer wrapped in a custom stream prompts inspection of the platform's existing sequence and nearby callers before writing token cleanup or extra lifecycle state.

## Scope

In a read-only review, inspect without editing and recommend concrete simplifications when the requested review scope permits. Keep recommendations within the changed behavior and preserve required protections. A clean defect review does not complete this implementation pass.
