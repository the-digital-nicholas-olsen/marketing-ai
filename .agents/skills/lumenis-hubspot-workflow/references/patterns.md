---
title: HubSpot workflow patterns
summary: Recorded patterns (form conversion, segment membership) and proposed patterns for other activities.
status: recorded patterns are source-derived; proposed patterns are drafts needing marketing operations confirmation
owner: marketing operations
reviewed: 2026-10-26
---
# Workflow patterns

Recorded patterns are source-derived: they were built in past campaigns and haven't been re-checked against today's portal. Both are conversion workflows. Proposed patterns are ideas for activities that have no recorded build here yet. Confirm their design with marketing operations, and their consent and subscription rules, before building one.

## Recorded: form conversion to a Salesforce campaign

Use for a lead-capture form whose leads go to Salesforce: event interest, contact or demo request. The recorded example is the Accelerate interest workflow, where the event-specific settings are recorded in the [Accelerate workflow reference](../../lumenis-accelerate-campaign/references/workflows.md).

1. Prepare the automated acknowledgment email first, with its sender and subscription confirmed.
2. Enrollment: has filled out [form], any page, any number of times, anytime. Add one OR group per division form when more than one division is in scope; never add another division's form to a single-division workflow.
3. **Edit record → Latest Lead Info** as the first action, written as a plain-language description of the conversion for the rep.
4. A delay before Salesforce handling only when it's still intended (the recorded template used 15 minutes). It doesn't prove CRM sync is complete.
5. Branch by Imported Record Type (Aesthetics or Ophthalmic) when divisions share the workflow. An unknown value must not default to another division.
6. Each branch sets its division's Salesforce campaign and approved member status.
7. Send the automated acknowledgment email; keep Capture Date behavior only when its current meaning is confirmed.
8. Associate the workflow with the HubSpot campaign and verify it from the campaign's Assets.

## Recorded: segment membership

For an approved single conversion tracked by a segment, the source event pattern used Contact → Memberships → Segment/List membership → is member of [segment], re-enrollment OFF, then Edit record → Latest Lead Info first, then CRM → Set Salesforce campaign. Multiple conversions such as dinner and treatment should preserve separate segments/statuses or explicit branches. A single combined status loses conversion meaning.

## Built, not activated: brochure delivery from the trade show kiosk

Built in Vision on 2026-12-29 and still OFF, so it isn't a recorded pattern yet. HubSpot's Test view predicted the right path for one product; no email has gone through it. Use it as a starting point for a request form that covers several products. The page and its form are described in the [kiosk guide](../../lumenis-content-hub/references/tradeshow-kiosk.md#repeat-requests).

It is a conversion workflow, contact-based:

1. Publish one automated email per product first. A workflow can only select published emails.
2. Enrollment: submitted the brochure form, with re-enrollment on, so a contact who asks for a second product gets that email too. The page sends the same form again for each new product. An older repeat-request form is still in the enrollment and comes out once testing passes.
3. Branch on the property labelled *UTM_Content*, which holds the product. *Original utm content* is a different property. A value that matches no branch ends without an email.
4. In each branch, set Latest Lead Info first, for example "Requested the OptiLIGHT brochures at the Lumenis Vision trade show kiosk." Then **Edit record → Set marketing contact status**.
5. Then branch on whether the contact was already sent that product's email. Yes: end. No: send it. Products that share an email check the same one. Don't put a delay before this check: a contact still waiting in the workflow may not be enrolled again for the next product.

Steps 4 and 5 were added to every branch on 2026-12-31; no contact has gone through them yet.

Settle these before turning it on:

- **The brochure form must be on the corporate override's exclusion list.** In a test, that workflow replaced Latest Lead Info 7 seconds after a repeat request.
- **The already-sent check needs a live test** with an authorized test contact, including two requests close together, to show that "already sent" updates fast enough.
- **Marketing contacts.** The form creates non-marketing contacts, and HubSpot doesn't send them marketing email. The form has its own switch for this, but only HubSpot admins can change it, so the workflow sets the status instead. Kiosk leads count as marketing contacts (decided in Vision, 2026-12-31). Tell a HubSpot admin before activation, because it can change billing.
- **"Don't send to unengaged contacts"** was on in the cloned emails and would skip someone who just asked for a brochure. It was turned off in all six on 2026-12-31. Check it again in any newly cloned email.
- Regulatory approval of the emails, the consent wording, the sender and the subscription type.
- Existing contacts: don't enroll them when HubSpot asks at activation.

## Proposed patterns for other activities

None of these has a recorded build in this repository. Each needs a named owner, the consent and subscription decision, and a test plan before it's built.

| Activity | Conversion workflow? | Trigger | Likely actions | Open questions |
|---|---|---|---|---|
| Webinar registration | Yes | ON24 registration, if ON24's HubSpot connection is set up | Latest Lead Info, Salesforce campaign status (registered), confirmation email | Whether the ON24 connection is live; otherwise registrant data arrives by import, which needs its own consent and import rules |
| Webinar attendance and reminders | No: leave Latest Lead Info alone | ON24 attendance data, or registration for reminders | Salesforce status (attended or no-show), reminder or recording email | Same ON24 question; who decides attended versus no-show |
| Post-event thank-you and survey | No: leave Latest Lead Info alone | Membership in a confirmed attended list or segment | Thank-you and survey email, attended member status | Who confirms attendance; never use the interest segment as the attended audience |
| Content download or contact request | Yes | A dedicated form | Latest Lead Info, Salesforce campaign, auto-reply with the asset link | Which assets are gated; sender and subscription per division |
| Tradeshow registration (stated 2026-11-04) | Yes | Booth demo form or dinner form on the show's landing page | Branch by form; Latest Lead Info first in each branch. Dinner: "Registered for the <show> dinner. Please reach out to vet them for the dinner and confirm they're coming." Booth demo: "Signed up for a demo treatment at <show>." Then the show's Salesforce campaign: Registered for Dinner or Signed Up for Treatment (all trade show statuses count as Responded) | None recorded; build and test before moving to Recorded |
| Tradeshow lead upload | Yes, per import | Import list membership for badge scans, Jotform treatments, dinner check-ins, session lists | Latest Lead Info with the show notes, then Badge Scanned, Received Treatment, Registered for Dinner or Session Attended | Which import lists map to which status; treatment leads need the Jotform marketing opt-in before any email |
| Follow-up series after a conversion | No: leave Latest Lead Info alone | Form or segment membership | Several timed emails with exit conditions | Subscription types, frequency caps and unsubscribe handling; must not re-enroll contacts into a conversion workflow |

When one of these is built and tested, move it into the recorded section with its source and date.
