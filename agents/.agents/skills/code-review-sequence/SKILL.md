---
name: code-review-sequence
description: Use when preparing code for review, requesting an agent or human review, reviewing a diff or pull request, or addressing review feedback.
---

# Code Review Sequence

## Implementation handoff

1. **Read the current change.** Read the applicable instructions and latest ticket scope. Compare the full diff against the intended base. Tie each added dependency, string, asset, test, and caller-facing helper to a requirement. Recheck these additions when the scope narrows or its production caller moves to another change.
2. **Simplify before dispatch.** Use [implementation-simplicity](../implementation-simplicity/SKILL.md). Inspect existing APIs and comparable callers, apply supported simplifications, and justify retained abstractions before requesting review. This is the implementer's responsibility even when tests already pass.
3. **Verify the resulting behavior.** For shared components, trace the existing and new call paths, including default configuration, fallbacks, and accessibility. Run checks appropriate to the current revision within the user's build and test instructions, including affected timing, cancellation, or recovery paths. Distinguish formatter and diff checks, past test results, and behavior verified on the current revision.
4. **Review the resulting revision.** Follow the requested reviewer setup and comparison. Ask for concrete correctness findings and, when the review scope permits, actionable simplification feedback. Supply requirements, relevant source references, and the actual diff or revisions; let the reviewer assess the code independently.
5. **Resolve feedback and recheck.** Try a proposed simplification before defending the existing design. Verify affected behavior after changes and ensure the review evidence describes the resulting revision.
6. **Check review size.** Before publishing or handing off a change, report the additions, deletions, and file count a reviewer will see against the intended merge base. Include new files and tests in the total, then break out production and tests. Report net growth and weighted CI scores separately if useful. For a simplification, compare the same counts before and after. If the diff grew or still triggers a size warning, revisit the design before publishing and explain what requires the remaining changes.
7. **Prepare human review.** Before staging and before pushing, check the full branch diff and staged files for unrelated changes, including Xcode project and scheme rewrites. Keep unrelated worktree edits out of the commit. Check that reviewer steps match the current preview fixture. Honor the user's instructions on PR description edits and preserve their wording and screenshots. State why any remaining complexity is needed and the verification limits for the revision under review. Name the live entry points and any follow-up integration. Rate risk using the repository’s criteria and the behavior users can reach in this revision.

## Commit identity on GitHub

Before an authorized commit for a GitHub PR, check the effective author and committer email against the current user's known GitHub commit identity on that branch. If the account protects a private email, use its verified GitHub noreply address for that commit. If GitHub rejects a push with `GH007`, correct the identity on the affected unpublished commit, verify that its file tree is identical, and retry the normal push. Leave GitHub privacy settings and global Git configuration as configured.

## Fetch iOS localization

When reviewing an `ios-fetch-rewards` feature PR, check the locale files in its diff against the target branch. Flag hand-edited non-English entries and keep the English source change. Lokalise sync commits own the translated entries.

## Read-only reviews

Preserve the user's pinned comparison, fresh-reviewer requirements, and no-edit boundaries. When delegation is required, include the simplicity inspection in the reviewer's task. Report concrete maintainability opportunities separately from defects when the requested format allows them. In a defects-only review, retain its finding threshold and describe only qualifying defects and material uncertainties.

## Guided review of a teammate’s PR

Use this default when helping the user review someone else’s PR. Follow an explicit output request, such as a defects-only review or full findings upfront, when it differs.

### Establish the evidence

- Record the PR URL and the reviewed base and head SHAs. Use the requested comparison or the full PR diff. Read the relevant callers, requirements, contracts, and tests at the matching revision.
- Confirm a defect by tracing a reachable trigger through the change to a concrete consequence. Check where the expected behavior comes from and whether existing callers, guards, or tests change the conclusion. A source trace, a relevant test result, or an authoritative contract can establish the behavior. Record what you inspected or ran.
- Treat a material risk with a missing premise as an open question. Identify the source or observation that would resolve it. Base severity on impact and reachability, independently of confidence.

### First response

1. **Serious confirmed findings.** Surface these immediately and put them first. Examples include permanent data loss, significant privacy or access-control failures, and breakage of a core user flow. For each, give the exact line, trigger, evidence, and user impact. If a serious issue is confirmed during a lengthy review, flag it before finishing the rest. If none were confirmed, say so within the scope reviewed.
2. **Questions for your review.** Choose the changed snippets most useful to inspect, including lower-impact confirmed findings, material open questions, and consequential behavior that appears sound. Give each a short identifier, a neutral label, an exact line link, one question about a concrete input or sequence, and a pointer to the caller, test, or contract to inspect. Keep the answer, diagnosis, and proposed fix out of these entries. For example, ask “What does the badge predicate do for zero, one, and two pending items?” and point to the screen’s visibility requirement.
3. **Coverage.** State the comparison, what you checked, and material verification limits without revealing the answers. End by inviting the user to share their reasoning or request analysis by identifier, or for all questions.

### Exact line links

Use Codex PR diff links when supported. Construct `codex://review?pr=PR_URL&path=FILE_PATH&line=LINE&side=right` with the encoded PR URL and repository-relative path and a verified one-based diff line. Use `side=left` and the old line for deletions. Take line numbers from the respective sides of the reviewed diff. Link to the smallest relevant snippet and add related source links only where they help the user trace it. If the current PR has moved or a diff link is unavailable, use a line permalink at the reviewed head or base SHA, as appropriate. When the evidence lacks exact line coordinates, name that gap and give the file and symbol you verified.

### Reveal on request

For the requested items, explain the path through the code, cite the evidence, and state whether it establishes a defect, supports the current behavior, or leaves a question open. If the user shares their reasoning, compare the evidence with their trace and explain where the conclusions agree or diverge. Keep other answers for later. Anchor the explanation to the original revision and call out any newer changes you inspect.

This sequence does not authorize commits, pushes, publishing comments, or unrelated refactoring.
