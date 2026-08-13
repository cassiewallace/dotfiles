# Fay Source Map

Use remote GitHub sources for repo context. Do not use local checkouts as evidence for product, platform, API, or analytics behavior.

## GitHub Repositories

- iOS: `fayhealthinc/ios`
  - Look for SwiftUI views, view models, navigation, tests, OpenAPI models, and analytics wrappers.
  - Useful search terms: feature name, screen title, button copy, `TrackingEvent`, `TrackingProperty`, `trackingService.track`, `page_viewed`.
- Android: `fayhealthinc/android`
  - Look for Activities, Fragments, ViewModels, Compose/XML screens, analytics sealed classes, and property value mappers.
  - Useful search terms: feature name, screen title, button copy, `AnalyticsEvent`, `AnalyticsManager`, `trackEvent`, `PageProperty`.
- Backend: `fayhealthinc/fay-service`
  - Look for API routes, Pydantic models, domain services, OpenAPI generation, domain events, and backend Mixpanel emitters.
  - Useful search terms: feature name, API noun, route noun, `MixpanelEvent`, `MixpanelClient`, `event_name`, OpenAPI schema/model names.

## GitHub Retrieval Guidance

- Prefer GitHub app or `gh api` reads. Do not use local file paths.
- Resolve default branch before assuming `main`.
- Use GitHub search for broad discovery, then fetch exact files for evidence.
- Record source evidence as `repo:path` plus line number, symbol, or URL.
- If GitHub access is blocked, state that the affected criteria are unverified and ask for repo excerpts or access.

## Analytics Source Of Truth

- Notion page: `Mixpanel Events (Client + Website)`
- URL: `https://www.notion.so/14a34f71e34e80d2a8f1f628fc814db3`
- Use this page before proposing event names, properties, platform coverage, or live/draft status.
- Notion columns to preserve in output when relevant:
  - Event
  - Description
  - Event Name (snake_case)
  - Properties (Title Case)
  - Mobile
  - Web
  - Live?

## Meeting Notes

When the user asks to refine from kickoff/spec-planning notes:
- Use the Notion meeting notes query tool if available.
- Search by meeting title terms such as `kickoff`, `spec`, `planning`, `design review`, and the feature name.
- Filter by exact date when the user gives one.
- Fetch the selected note with transcript included when supported.
- Feed the note text to `scripts/refine_prompts_from_meeting_notes.py`.
- Treat generated questions as prompts to ask product/design, not as confirmed requirements.
