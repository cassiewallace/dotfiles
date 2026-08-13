---
name: figma-bdd-acceptance-criteria
description: Use when drafting product/design specs, BDD acceptance criteria, Given/When/Then scenarios, or implementation-ready requirements from Fay Figma designs, FigJam flows, product mocks, kickoff notes, or design-review artifacts.
---

# Figma BDD Acceptance Criteria

## Overview

Turn Fay Figma designs into engineer-ready BDD implementation contracts. Prioritize Figma evidence, then verify product, platform, API, and analytics context from GitHub and Notion before writing scenarios.

## Required Inputs

- Figma design URL, FigJam board URL, screenshots, or exported design artifacts.
- Target surface: iOS, Android, web, backend, or cross-platform.
- Feature name and expected document destination if the user has one.

If any required input is missing, ask for the smallest missing piece first. Do not invent entry points, analytics events, navigation behavior, or non-happy-path states.

## Source Order

1. Figma/FigJam design context for screens, variants, annotations, flows, and component states.
2. GitHub source context from the Fay repos named in `references/source-map.md`.
3. Notion analytics source of truth from `references/source-map.md`.
4. Google Meet/spec-planning notes when the user provides a meeting title/date or asks to refine from kickoff notes.
5. User answers to pointed questions.

Do not use local checkouts as source context. Use GitHub as the portable source so the workflow works for any authorized Fay teammate.

## Workflow

1. Inspect the design.
   - Use Figma tools when a Figma URL is available.
   - Extract screens, variants, empty/loading/error states, visible copy, controls, affordances, annotations, and implied navigation.
   - List anything the design does not prove.
2. Pull GitHub context.
   - Read `references/source-map.md`.
   - Query GitHub for relevant files in `fayhealthinc/ios`, `fayhealthinc/android`, and `fayhealthinc/fay-service`.
   - Prefer existing feature implementations, navigation patterns, API schemas/endpoints, model names, analytics wrappers, and test examples.
   - Cite repo, file path, and line or symbol when a criterion depends on code context.
3. Pull analytics context.
   - Fetch or search the Notion analytics source of truth before proposing events.
   - Reuse existing event names and properties when they match the intended behavior.
   - For new or changed events, use snake_case event names, Title Case property names, platform coverage, status, and a plain-English firing rule.
   - Cross-check client code conventions in GitHub before finalizing names.
4. Ask pointed questions.
   - Read `references/question-bank.md`.
   - Ask only questions that resolve real ambiguity found in the design or sources.
   - Group questions by Entry points, States, Interactions, Navigation, Analytics, Permissions, and Backend/API.
   - Keep questions concrete enough for product/design to answer with a decision.
5. Draft the BDD document.
   - Use `references/bdd-output-template.md`.
   - Read `references/bdd-examples.md` before writing scenarios.
   - Write scenarios as `Given / When / Then / And`.
   - Make every `Then` observable by engineering or QA: visible UI, navigation, persisted state, API result, analytics emission, or explicit absence of behavior.
   - Separate confirmed behavior from open questions.
   - Include traceability: design node, GitHub source, Notion analytics row/page, or user answer.
6. Classify analytics.
   - For every tracked behavior, label it as one of: `Reuse existing event`, `Add property to existing event`, `Create new event`, or `No analytics`.
   - Reused events must cite the Notion row/page and any GitHub implementation convention.
   - Added properties must name the existing event, property key, type/value set, nullability, and firing rule change.
   - New events must include event name, product name, description, properties, platform coverage, owner/reviewer, and draft/live recommendation.
7. Run the meeting-notes refinement pass when notes are available.
   - Query meeting notes by title/date when connected tools expose them, or use user-provided/exported notes.
   - Run `scripts/refine_prompts_from_meeting_notes.py` on the transcript or notes text.
   - Add any missing edge-case questions before finalizing the criteria.
8. Run the Definition of Ready gate.
   - Use the checklist in `references/bdd-output-template.md`.
   - If any gate item is missing, mark the document `Not Ready for Engineering`, put the gap in Open Questions or Review-Room Packet, and do not imply engineering can implement from the spec.
   - Mark `Ready for Engineering` only when every gate item is confirmed, explicitly out of scope, or assigned as a non-blocking follow-up.

## Quality Bar

- Cover entry points, empty states, loading states, error states, screen interactions, navigation, analytics, and backend/API assumptions.
- Include cross-platform differences when iOS and Android differ.
- Do not write vague scenarios such as "Then it works" or "Then the user sees the correct state."
- Do not use implementation-ambiguous words in BDD outcomes: appropriate, correct, handles, supports, works, seamless, intuitive, normal, robust.
- Do not treat Figma visuals as proof of API behavior, analytics naming, permission behavior, or rollout rules.
- Do not create analytics events without checking Notion and GitHub first.
- Do not depend on a local repo path in the final document.

## Output

Return or create a document with:

- Feature summary.
- Source links and evidence.
- Assumptions.
- Open questions for product/design.
- BDD acceptance criteria grouped by flow and state.
- Analytics specification.
- Review-room packet for product/design approval.
- Definition of Ready result.
- Out-of-scope items and follow-up review notes.

Use Markdown unless the user asks for Notion, Google Docs, Linear, or another destination.
