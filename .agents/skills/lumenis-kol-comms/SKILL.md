---
name: lumenis-kol-comms
description: Draft the emails and notes a KOL receives across a Lumenis campaign (recruitment, scheduling, approvals, presenter logistics, thank-you, invoice request, handwritten note) from agreed templates and the campaign's Smartsheet record. Use when a KOL message is due for a webinar, an Accelerate or a tradeshow; drafts only, a person sends.
---

# KOL comms

Owner: Nicholas, with Ted for content-stage messages and Kaelyn for post-event messages.
Status: draft procedure, written 2026-10-27. The webinar templates were reviewed with Nicholas, Ted, EJ and Kaelyn on 2026-10-27; they stay drafts until the first live webinar. At that webinar's retro (P15), Nicholas and each sender compare the drafts with what was sent and update the templates; then they're approved guidance. The tradeshow templates were added on 2026-11-03 from the tradeshow planning session and stay drafts until the first show's retro.

KOLs hear from several people on our team over two months. This skill keeps those messages consistent, fills them from the campaign record instead of memory, and leaves sending to the person who owns the relationship.

## Inputs

- **Campaign type and step.** The Smartsheet row says which message is due (its Step ID matches a template below) and who sends it.
- **The campaign's rows in the live sprint plan:** KOL name, host (if any), date, title, links and PO number come from Key Info cells. Never fill a bracket from a past campaign.
- **The event schedule, for event facts (Accelerates and trade shows):** the `<year> Event Schedule` sheet in the Vision Marketing Events Smartsheet workspace, for the year the event falls in. Match the row on EVENT **and** CITY (EVENT holds only the series name, which repeats across cities); WHEN gives the dates, CITY the location and VENUE the hotel or venue. Check it whenever the sprint plan's Key Info leaves the city, dates or venue blank or says TBD, and use it over a TBD. If the schedule and the sprint plan disagree, don't pick one: name both to the sender and ask. The show's `Fast Facts` sheet in the same workspace has the venue address and rooming link when a template needs them.
- **Template set:** [webinar emails](references/webinar-emails.md), [Accelerate emails](references/accelerate-emails.md), [tradeshow emails](references/tradeshow-emails.md). Every event type, rep events included, sends the same [thank-you and invoice request](references/thank-you-invoice-request.md), cc'ing Derek. Other campaign types add their own reference file here. Accelerate presenter briefings (sessions, decks, schedule) stay with [lumenis-accelerate-kbyg-emails](../lumenis-accelerate-kbyg-emails/SKILL.md).

## Procedure

1. **Pick the template** for the step. If none fits, draft from the closest one and say it's new wording.
2. **Settle the KOL's time zone before the first time goes out** (webinars; Accelerate times are local to the venue and say so). That's recruitment (K4). If K4 Key Info already has a zone, use it. Otherwise find the practice location (KOL library, then a web search), map it to a named zone (America/Chicago) and save it in K4 Key Info. Several practices in different zones, or no location found: ask the sender which applies, and don't guess. Convert each time for its own date, so a November webinar and an October interview each get the right daylight saving offset.
3. **For interview scheduling (C1), find the times next.** Read Ted's Outlook calendar through the calendar connector and pick three free hours on or before T-45, in Ted's working hours, then show them in the KOL's zone from K4 Key Info. With no calendar connector, ask Ted for his free times and still convert them.
4. **Fill every bracket** from the campaign record, looking up the city, dates and venue on the event schedule when the sprint plan doesn't have them (Inputs). Optional lines (marked in the template notes) are dropped whole when their fact is missing, never left with a bracket. A required fact that's missing (the date, the KOL's name, the presenter link) blocks the draft: list it and stop.
5. **Run [Ted's clarity gate](../copy-clarity-gate/SKILL.md)** on the filled draft. Any clinical statement goes through the [claims library](../../../assets/claims-reference/index.md); KOL emails should rarely need one.
6. **Save as a draft** in the sender's mailbox when an email connector is available, otherwise return the text. Attach files named in the template (flyer, deck link) from the project folder; the invoice request uses the sender's standing template instead (see its notes).
7. **Update the Smartsheet row** to Ready for Review with a note of where the draft is. The sender sends; then the row moves to Complete.

## When an input is missing (fictional examples)

- **Recruitment for a new KOL.** Dr. Example's K4 is due; nothing has a time zone yet. The KOL library lists one practice in Denver, so the agent saves America/Denver in K4 Key Info and shows the 5:00 PM PT start as 6:00 PM MT. C1 later reuses that zone.
- **Unclear location.** Dr. Sample practices in Chicago and Atlanta. The agent doesn't pick one: it asks Nicholas which zone to use, and K4 stays Not Started with "KOL time zone?" in Notes / Blocker.
- **Venue TBD on the sprint plan.** An Accelerate invitation (K3) is due and the Project row's Key Info says "Springfield, IL (venue TBD)". The agent opens the `<year> Event Schedule`, finds the Accelerate Springfield row, and reads VENUE: "The Example Hotel Springfield". The invitation names the hotel, and the agent tells the sender the venue came from the schedule so the sprint plan can be updated.
- **No calendar access.** At C1 the calendar connector isn't available. The agent asks Ted for three free hours, converts them to the KOL's zone and drafts the reply; C1 goes Ready for Review as usual.
- **No invoice file in the project folder.** At P6 the project has no `Invoices/` folder. That's expected: the invoice is the evergreen one in Kaelyn's standing email template, which the KOL fills in. The agent drafts the email anyway and moves P6 to Ready for Review; Kaelyn pastes the text into that template and sends.

## Boundaries

- Drafting never authorizes sending. Each message is sent by the named person.
- Don't add promises the template doesn't make (extra fees, travel, timelines).
- **Honorarium:** the offer (recruitment) uses the amount in the campaign record; the purchase requisition is raised only after the KOL agrees, so it can't gate the offer. The invoice request must match the approved requisition and PO.
- **Times** come from the campaign record's confirmed live start, shown to the KOL in their own time zone. Never assume the usual 5:00 PM PT. Accelerate arrival and departure times are hotel times in the venue's time zone, never flight times.
- Handwritten-note text goes to the note service only after the sender approves it.
- Reading a calendar is for finding free times. Don't create, move or accept events; the sender books the meeting.
