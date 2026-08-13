# BDD Examples

Use these examples to calibrate acceptance criteria before drafting the final document.

## Good BDD

Scenario: Existing patient opens emergency contact from Profile
Given the patient is logged in and has no emergency contact on file
And the patient enters from Profile
When the patient taps "Add emergency contact"
Then the Emergency Contact form is presented as a pushed Profile flow
And the form shows empty name, phone, and relationship fields
And the analytics event `emergency_contact_viewed` fires once with `Entry: Profile`

Why this is good:
- The entry point is explicit.
- The initial data state is explicit.
- The action is observable.
- Navigation is specified.
- Field state is specified.
- Analytics include event, cadence, and property.

Scenario: Save fails because the server rejects the phone number
Given the patient has entered a name, relationship, and invalid phone number
When the patient taps "Save"
And the backend returns a validation error for the phone field
Then the patient remains on the Emergency Contact form
And the phone field displays the server-provided error copy
And the "Save" button is enabled after the request completes
And no `emergency_contact_saved` event fires

Why this is good:
- The error source is explicit.
- The retained screen state is explicit.
- Button state after the request is explicit.
- Analytics non-emission is explicit.

## Bad BDD

Scenario: User saves emergency contact
Given the user is on the screen
When they fill out the form
Then it works correctly

Why this is bad:
- "User" is too generic if role/state matters.
- The screen is unnamed.
- Required fields are unknown.
- "Works correctly" is not observable.
- No navigation, persistence, error, or analytics behavior is testable.

Scenario: Loading is handled
Given the app is loading
When the data comes back
Then the correct UI appears

Why this is bad:
- It does not say which data is loading.
- It does not specify skeleton/spinner/cached content behavior.
- It does not say which controls are disabled.
- "Correct UI" requires another conversation.

## Rewrite Pattern

Replace vague outcomes with observable implementation checks:

- Bad: `Then the app handles the error`
- Good: `Then the patient remains on the form, sees "We couldn't save this. Try again.", and the Save button is enabled`
- Bad: `Then the correct analytics fire`
- Good: `Then the existing event add_to_calendar_error fires once with Page: Appointments`
- Bad: `Then the user goes to the next screen`
- Good: `Then the app pushes Appointment Confirmation and removes Book Appointment from the navigation stack`
