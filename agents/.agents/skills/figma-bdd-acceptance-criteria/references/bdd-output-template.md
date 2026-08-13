# BDD Acceptance Criteria Template

Use this structure for the generated document. Delete sections that are truly not applicable, but do not omit them just because the answer is unknown; unknowns belong in Open Questions.

## Feature

- Name:
- Target surfaces:
- Figma:
- GitHub sources:
- Analytics source:
- Meeting notes:
- Readiness status: Ready for Engineering / Not Ready for Engineering

## Summary

One concise paragraph describing the intended user outcome and the product state this feature changes.

## Assumptions

- Confirmed assumption with source.

## Definition Of Ready For Engineering

Mark each item `Confirmed`, `Out of scope`, `Non-blocking follow-up`, or `Blocking`.

| Gate | Status | Evidence / Owner |
| --- | --- | --- |
| Entry points are enumerated and gated behavior is known. |  |  |
| Loading, empty, error, offline/timeout, and permission-denied states are covered or explicitly out of scope. |  |  |
| Primary, secondary, destructive, duplicate, and retry interactions are specified. |  |  |
| Back, close, cancel, deep-link, and completion navigation are specified. |  |  |
| Analytics are classified as reuse, add property, new event, or no analytics. |  |  |
| Backend/API dependency, authorization, eligibility, conflict, and OpenAPI impact are specified. |  |  |
| Platform differences between iOS, Android, web, and backend are called out. |  |  |
| Product/design review decisions are listed in the Review-Room Packet. |  |  |

## Open Questions For Product/Design

### Entry Points
- Question:

### States
- Question:

### Interactions
- Question:

### Navigation
- Question:

### Analytics
- Question:

### Backend/API
- Question:

## Review-Room Packet

Use this section for decisions product/design must approve before engineering treats the spec as ready.

| Decision | Options | Recommended Default | Required Approver | Blocking? |
| --- | --- | --- | --- | --- |
|  |  |  | Product / Design / Engineering / Analytics | Yes / No |

## Acceptance Criteria

Use observable outcomes. Avoid "correct", "appropriate", "works", "handles", and "seamless".

### Flow: <Name>

Scenario: <happy path>
Given <precondition>
When <user action or system event>
Then <observable result>
And <state/data/navigation outcome>

Scenario: <loading state>
Given <precondition>
When <data/action is pending>
Then <observable loading behavior>
And <which controls are enabled or disabled>

Scenario: <empty state>
Given <precondition>
When <data set is empty or unavailable>
Then <observable empty-state behavior>
And <recovery or navigation option>

Scenario: <error state>
Given <precondition>
When <specific error occurs>
Then <observable error behavior>
And <retry, recovery, or persistence behavior>

### Flow: <Name>

Scenario: <additional path>
Given <precondition>
When <action>
Then <observable result>

## Analytics Specification

Classification must be one of: `Reuse existing event`, `Add property to existing event`, `Create new event`, or `No analytics`.

| Trigger | Classification | Existing Event | Event Name | Product Name | Properties | Platform | Firing Rule | Status | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  | Draft / Live / Existing / N/A |  |

## Backend/API Notes

- Endpoint/model/domain state:
- Required states or transitions:
- Error/conflict behavior:
- OpenAPI/client impact:

## Traceability

| Requirement | Evidence |
| --- | --- |
|  |  |

## Out Of Scope

- Item:

## Review Checklist

- Every Figma screen and variant maps to at least one scenario or explicit non-goal.
- Every entry point is listed with gating, re-entry, and platform behavior.
- Loading, empty, error, offline/timeout, and permission-denied states are confirmed or out of scope.
- Every primary, secondary, destructive, duplicate, and retry interaction has an observable outcome.
- Back, close, cancel, system gestures, deep links, and completion navigation are specified.
- Analytics are classified as reuse, add property, new event, or no analytics, with Notion/GitHub evidence.
- Backend/API assumptions are checked against GitHub or marked blocking.
- Cross-platform differences are explicit.
- Open questions are concrete, answerable, and marked blocking/non-blocking.
- Review-room decisions have owners and recommended defaults.
- The Readiness status matches the Definition of Ready table.
