---
name: diagnostic-scope
description: Use when investigating a bug, timing issue, error-rate increase, or request to capture evidence before the cause is established, including when choosing diagnostic instrumentation.
---

# Diagnostic scope

Match the work to the question the user is trying to answer. An investigation should produce an observation that distinguishes plausible causes. Treat a production fix or telemetry rollout as part of the scope when the user requested it.

## Choose the experiment

Before editing, state the hypothesis, the missing observation, and the smallest experiment that can obtain it. Inspect existing logs, debugger hooks, tests, and request callbacks first. Verify that the chosen observer captures the failure class: a network viewer that requires an HTTP response can hide transport failures.

Use the least invasive sufficient option:

1. Existing data and read-only inspection.
2. Local reproduction with existing tooling.
3. A temporary, narrowly filtered debug log, non-stopping breakpoint, or focused harness.
4. Production instrumentation when the required observation is only available in production or documented local attempts cannot capture it.

Keep the original trigger and scheduling intact while collecting a baseline. Breakpoints that pause execution, extra actor hops, retries, and delays can change a timing failure. Test a timing change as a separate experiment after capturing the baseline.

## Keep scope explicit

A short approval such as "do it" authorizes the described experiment. It does not require implementing every diagnostic field or turning a local investigation into reusable infrastructure. Use implementation discretion to choose a smaller sufficient experiment and explain the choice. Preserve explicitly requested deliverables.

If evidence gathering starts requiring changes to shared error types, public protocols, several modules, analytics schemas, or rollout machinery, reassess before expanding. Explain what observation requires that scope and why local tooling cannot provide it. If production instrumentation was explicitly requested, implement it proportionally without repeating permission questions. For a material expansion of the requested outcome or deployment scope, present the change for agreement while continuing independent local work. Routine implementation choices within the authorized scope need no new approval.

Keep temporary diagnostics local and identifiable. Preserve user edits. Save or remove only your own experiment changes when switching approaches. Do not stage diagnostic experiments as deliverable product changes unless that is the agreed outcome.

## Report the evidence

Separate the reproduced mechanism from its relevance to production. Passing tests verifies the instrumentation; it does not prove the incident's cause. Report what was observed, what remains unknown, and the next experiment that would resolve it. Stop adding instrumentation once the current question is answered.
