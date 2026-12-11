---
name: review-and-fix
description: Use when the user asks for repeated fresh-agent code review and fixes on the current changes before a human review handoff.
---

# Review and Fix

## Scope

Read the repository instructions and task requirements. Inspect the current branch and worktree. Honor a specified comparison. For branch work, use the merge base with the intended target branch. For local-only work, compare with HEAD. Include in-scope commits, staged and unstaged edits, and untracked source or test files that belong to the change. Preserve unrelated edits. Follow the repository's review sequence, including its simplification and verification steps, before dispatching a reviewer.

## Review loop

1. Record the comparison and exact content under review. For a dirty worktree, keep a snapshot or content fingerprint of the scoped diff and relevant untracked files so you can detect changes during review.
2. Spawn a fresh, read-only reviewer each round with isolated conversation context. Give them the workspace, comparison, complete scoped change, requirements, and applicable instructions. Ask them to inspect the entire change and relevant callers, tests, and contracts. Ask for concrete findings with locations, triggers, and impact, plus the scope they actually reviewed and any material verification gaps. An issue-free pass must explicitly report no actionable findings.
3. Check each finding against the code and requirements. Fix supported, in-scope issues and run the relevant checks allowed by the project and user. Record evidence for findings you dismiss. After fixes, repeat with another fresh reviewer on the full updated change. An incomplete or stale pass needs a fresh pass on the current change. Recheck the snapshot before accepting a review result.
4. Continue until an independent reviewer completes a full pass on the current change with zero actionable findings and any material verification failures are resolved. If repeated rounds revisit the same finding, settle it against the requirement, caller, contract, or a focused check before dispatching again. If an unresolved finding needs a decision or evidence you cannot obtain, or an independent pass remains unavailable after reasonable recovery, report the blocker and last reviewed revision as an incomplete review.

For example, if a reviewer returns no findings after reading only committed HEAD, a staged change, unstaged fix, or in-scope untracked file makes that pass incomplete. If an in-scope file changes after dispatch, verify the new content and send the full updated change to a fresh reviewer.

## Human review

When the loop passes, tell the user the current changes are ready for their review. Link the reviewed diff or key files and summarize what changed, what was verified on that revision, and any remaining verification gaps. Use the requested review destination when authorized. Otherwise hand off in the current chat. External actions such as committing, pushing, opening a PR, posting comments, or requesting GitHub review require their own authorization under the applicable instructions.
