---
name: code-review-sequence
description: Use when preparing code for review, requesting an agent or human review, reviewing a diff or pull request, or addressing review feedback.
---

# Code Review Sequence

## Implementation handoff

1. **Read the current change.** Confirm the target, requirements, applicable instructions, and complete diff.
2. **Simplify before dispatch.** Use [implementation-simplicity](../implementation-simplicity/SKILL.md). Inspect existing APIs and comparable callers, apply supported simplifications, and justify retained abstractions before requesting review. This is the implementer's responsibility even when tests already pass.
3. **Verify the resulting behavior.** Run checks appropriate to the changes. Include affected timing, cancellation, or recovery paths. Identify any unverified behavior.
4. **Review the resulting revision.** Follow the requested reviewer setup and comparison. Ask for concrete correctness findings and, when the review scope permits, actionable simplification feedback. Supply requirements, relevant source references, and the actual diff or revisions; let the reviewer assess the code independently.
5. **Resolve feedback and recheck.** Try a proposed simplification before defending the existing design. Verify affected behavior after changes and ensure the review evidence describes the resulting revision.
6. **Prepare human review.** State the resulting behavior, why remaining complexity is needed, and verification limits. Complete the simplification pass before calling the work ready for review.

## Read-only reviews

Preserve the user's pinned comparison, fresh-reviewer requirements, and no-edit boundaries. When delegation is required, include the simplicity inspection in the reviewer's task. Report concrete maintainability opportunities separately from defects when the requested format allows them. In a defects-only review, retain its finding threshold and describe only qualifying defects and material uncertainties.

This sequence does not authorize commits, pushes, publishing comments, or unrelated refactoring.
