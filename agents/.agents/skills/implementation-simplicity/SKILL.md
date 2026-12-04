---
name: implementation-simplicity
description: Use when implementing or refactoring code, preparing a change for review, or evaluating whether new state, wrappers, protocols, helpers, or custom infrastructure are necessary.
---

# Implementation Simplicity

Inspect existing APIs and comparable callers before adding custom machinery. Complete a simplification pass before handing implementation work to a reviewer.

## Before implementation

1. Identify the behavior and constraints the change must preserve.
2. Search the codebase, installed dependencies, and relevant platform APIs for an existing solution. Read its implementation or authoritative documentation and representative call sites. Verify availability and behavior in the current session.
3. Start with direct use or composition of that solution. Before adding an abstraction, name the concrete requirement it satisfies and the gap in the simpler option. A possible future use or a reassuring type name is insufficient justification.

## Follow the user's example

When the user points to a concrete implementation as the pattern to follow, read that code and a call site. Match its division of responsibilities and its shape before considering another approach. If the example uses a plain state struct, keep state in a plain struct and leave presentation with the existing component.

When the user corrects the approach by naming an example, return to that example and remove the mismatched code. Check the resulting diff against the example before review. If a requirement prevents following it, explain the specific mismatch and get agreement before substituting a different design.

## Frisbee UI

For any new or changed UI in a project that uses Frisbee, use existing Frisbee components wherever they meet the requirement.

1. Before writing UI, search the local Frisbee source and the installed design-system dependency for views, modifiers, and configurations by behavior. Read a comparable feature call site and trace it to the shared implementation. A search for a proposed view name alone can miss a component exposed by a modifier.
2. Try the existing component and its configuration first. Keep its built-in defaults and fallbacks. Compose shared components when needed. If a design differs, identify the concrete required difference and consider aligning it with Frisbee before extending the component. Build custom UI only when the shared component and composition cannot meet the requirement.
3. Before review, check each new UI surface in the diff against the Frisbee implementation you inspected. Remove duplicate layout, illustrations, and fallback behavior covered by Frisbee. Keep this check when custom code already exists or the review is near.

## Before review

Read the current diff and inspect each added layer, state variable, branch, observer, filter, and construction path:

- Replace custom plumbing when an existing API satisfies the required behavior.
- Remove state and checks already guaranteed by the event source or owning type.
- Prefer direct injection through an existing interface when an intermediary protocol only forwards a dependency. Keep a boundary when its actual implementation enforces a necessary invariant.
- Consolidate equivalent initialization and failure-construction paths; keep meaningful recovery differences explicit.
- Reuse existing test helpers and retain tests for distinct behaviors.

For each retained abstraction, briefly record the requirement, simpler alternative inspected, and concrete gap. Keep this in working notes or a concise handoff; add code comments only where future maintainers need the rationale.

When the inspected alternative can meet the requirements, try the simpler implementation within the authorized scope and verify the affected behavior. When inspection establishes a missing required guarantee, retain the necessary complexity and record that evidence. For event streams, check registration timing, buffering, cancellation, and lifetime when relevant. For sensitive requests, preserve retry, logging, and storage protections. State uncertainty when verification is unavailable.

For example, a callback observer wrapped in a custom stream prompts inspection of the platform's existing sequence and nearby callers before writing token cleanup or extra lifecycle state.

## Scope

In a read-only review, inspect without editing and recommend concrete simplifications when the requested review scope permits. Keep recommendations within the changed behavior and preserve required protections. A clean defect review does not complete this implementation pass.
