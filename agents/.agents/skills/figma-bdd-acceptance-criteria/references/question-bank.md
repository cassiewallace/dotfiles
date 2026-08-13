# Pointed Question Bank

Ask only questions tied to ambiguity in the design or source evidence. Product/design should be able to answer with a decision, not an essay.

## Question Style

- Lead with the decision needed: `Choose one:` or `Confirm one:`.
- Offer 2-5 concrete options and include `Something else: ___` only when the choice space is genuinely open.
- State why the answer matters for implementation.
- Avoid "How should this work?" unless the design has no discoverable direction.

Good:
- `Choose one loading behavior for the appointments list: skeleton rows, centered spinner, keep previous content with refresh indicator, or no loading state. This affects iOS/Android view-state implementation.`

Bad:
- `What should loading be?`

## Entry Points

- Choose all launch surfaces in scope: tab, push notification, deep link, home card, profile, chat, onboarding, backend-triggered state, or other.
- Confirm availability: all users, role-gated, eligibility-gated, feature-flagged, experiment-gated, platform-specific, app-version-gated.
- Choose re-entry behavior after completion/abandonment/partial progress: restart, resume, show completed state, redirect elsewhere, or block entry.

## Empty, Loading, And Error States

- Choose the empty-state trigger: no records ever, records filtered out, data deleted, user ineligible, provider unavailable, permission denied, or backend unavailable.
- Choose the empty-state recovery: refresh, retry, contact support, change filters, navigate elsewhere, or no recovery.
- Choose loading behavior: skeleton, spinner, disabled controls, optimistic content, previous cached content, or no visible loading state.
- List backend errors needing distinct copy: validation, auth, eligibility, conflict, timeout, offline, server error, unknown error.
- Choose post-success refresh failure behavior: keep success and show warning, roll back success, retry silently, require manual retry, or navigate away.

## Screen Interactions

- For each control, choose behavior: immediate submit, confirmation step, opens sheet/modal, navigates, toggles locally, or disabled until valid.
- Confirm duplicate-action handling: ignore second tap, disable while pending, allow retry, dedupe server-side, or create multiple records.
- Split validation by location: client-only, server-only, both, or none.
- Choose persistence boundary: survives back navigation, app backgrounding, app restart, failed submission, or nothing persists.
- For destructive actions, choose safety model: confirm first, undo after, delayed execution, reversible from history, or irreversible.

## Navigation

- Choose next destination for each primary/secondary action: previous screen, named screen, root tab, external URL, confirmation state, or dismiss.
- Choose back/close/cancel behavior at each step: discard, save draft, ask confirmation, return to previous step, or disabled.
- Choose presentation style: push, modal, sheet, replace current flow, root-tab switch, or deep-link landing.
- Confirm whether deep links/notifications land inside this flow, at the root, or are out of scope.

## Analytics

- Classify each tracked behavior: reuse existing event, add property to existing event, create new event, or no analytics.
- For reused events, confirm the existing Notion event and whether the firing rule changes.
- For added properties, confirm property name, value type, enum values, required/optional/nullability, and whether old dashboards remain compatible.
- For new events, confirm event name, product name, description, properties, platform coverage, status, and owner/reviewer.
- Choose firing cadence: once per screen creation, every visible appearance, every tap, every attempt, success only, failure only, or backend event only.

## Backend And API

- Confirm backend dependency: existing endpoint/model, modified endpoint/model, new endpoint/model, no backend change, or unknown.
- For each user action, choose state transition: create, update, delete/archive, submit, cancel, complete, no state change, or backend-calculated.
- Confirm authorization/eligibility source: current user role, patient state, provider state, appointment state, feature flag, experiment, or none.
- Choose conflict behavior: server rejects, client refreshes, last write wins, optimistic update rolls back, or manual resolution.
- Confirm OpenAPI impact: none, new request/response model, changed enum, changed optionality, new endpoint, or mobile regeneration required.

## Product Review

- Confirm which sections must be reviewed live: entry points, states, navigation, analytics, API assumptions, copy, visual variants, or rollout.
- Classify assumptions: acceptable to implement, needs product sign-off, needs design sign-off, needs engineering sign-off, or blocks implementation.
- Confirm first-version scope: must ship, nice-to-have, explicit non-goal, follow-up ticket, or experiment-only.
