# Accelerate raffle waiver clone

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-11-06 after making the Scottsdale and Miami waivers this way. Review required.

Use this to make the raffle waiver form for an upcoming Accelerate by copying the last event's form in Jotform. The waiver wording stays the same. Only the event name, location and state law change, and the attached PDF is turned off.

The result is the form's public link. Vonazon makes the raffle waiver graphic from that link and the production company prints it, so marketing doesn't build the [Accelerate raffle QR sign](accelerate-raffle-qr-sign.md) itself (since 2026-12-29).

This is not the procedure for a new or rewritten waiver. If legal or compliance changed the wording, the new form has to be built from the approved document, not copied from an old one.

## Inputs

- **The event city and state,** for example Scottsdale, Arizona.
- **The source form:** the most recent Accelerate raffle waiver that is **not** the kiosk version. Ignore any form with "Kiosk" in its title. If you can't tell which form is the current one, stop and ask Kaelyn.
- **Jotform access** to the Lumenis account. It's a HIPAA account, so you sign in and edit forms on `hipaa.jotform.com`. The public link Jotform reports for each form is `https://form.jotform.com/<form ID>`. Every person signs in with their own login. An AI never types the password.

Keep form links and submissions in Jotform and the event's work folder, not in Git.

## What changes and what doesn't

| Part of the form | Change it to |
|---|---|
| Form title and page title | `Accelerate Raffle Waiver <City>`. Remove "Clone of", "Kiosk", "Draft" or "Superseded" |
| Location line under the main heading | `Accelerate • <City>, <State>` |
| "To the fullest extent permitted by \<State\> law" (6. Release of Claims) | The event's state |
| "the laws of the State of \<State\>" (10. Governing Law) | The event's state |
| Closed-form message (shown only when the form is closed) | A neutral line such as "This form is currently closed." Never another event's name |
| Form status | Enabled. A copy of a disabled form starts out disabled |
| Attached PDF | Off: no preview on the opening page, no preview button, and not attached to the autoresponder email. See [The attached PDF](#the-attached-pdf) |

Change nothing else. That means none of the eligibility, compliance, release, publicity, privacy or certification wording, and none of the fields (name, company, email, phone, signature, date). If something else looks wrong, stop and ask Kaelyn rather than fixing it in the copy.

Swapping the state is the team's standing decision for each event's location. It isn't a legal review. If legal says a waiver must use a specific governing-law state, follow legal.

## The attached PDF

The original form was made from a PDF, and every clone carries that PDF along. Changing the form's text doesn't change the PDF, so it still names the city and state of the event it was written for. If it's on, entrants see it on the opening page and get it attached to their confirmation email. The waiver doesn't need it, so turn it off in every copy.

Turning it off doesn't delete the file. Don't use Jotform's PDF download of an entry as the record of what the entrant agreed to without checking which city and state it names.

## Procedure

1. **Find the source form.** In Jotform, go to My Forms and search for "Raffle Waiver". Pick the latest non-kiosk Accelerate waiver.
2. **Clone it once for each event.** Open the form's menu, choose **Clone**, and repeat for each upcoming event. Each copy starts out named "Clone of …".
3. **Make the changes in the table above** in each copy:
   - Title: Form Builder → Settings → Form Settings → Title.
   - Location line: click the main heading and edit its subheading.
   - State law: edit the two text blocks under "6. Release of Claims" and "10. Governing Law". Replace the state name only.
   - Closed-form message: in Settings → Form Settings, find the message shown when the form is closed or has reached its limit.
   - Status: Settings → Form Settings → Form Status → Enabled.
   - Attached PDF: turn off its preview on the opening page, its preview button and its autoresponder attachment.
4. **Check the emails.** A clone copies the source form's notification and autoresponder emails (Settings → Emails). Confirm who gets the notification and who the autoresponder comes from for this event. Turning emails on or changing who receives them is a decision for the event owner.
5. **Read it back.** Open each new form's public link (`https://form.jotform.com/<form ID>`) and confirm:
   - The title and location line name the new event.
   - Both legal sections name the new state.
   - The old city and state appear nowhere on any page. Look at the page as well as searching its text: a PDF preview is drawn as a picture, so a text search misses it.
   - The form opens straight to the waiver, with no PDF preview.
   - The form opens without a "closed" message.
6. **Hand over the link.** Once a form passes step 5, give the event owner its public link and save the link in the event's work folder or Key Info. Don't share the link of a form that failed step 5. Give Christian the link too: Christian sends it to Vonazon, who make the raffle waiver graphic from it. On show day, the person setting up the front desk scans the printed graphic to check it opens this event's form (L6).

Don't submit test entries to a live waiver unless the event owner asks. A test entry counts as a submission and has to be deleted.

## For an AI with browser access

An AI can do steps 2–6 from the person's signed-in Jotform tab. It calls Jotform's own API on the same site (for example `POST /API/form/<id>/clone`, `POST /API/form/<id>/properties` and `POST /API/form/<id>/question/<qid>`), using the browser session and no API key. It must:

- Ask which source form to use when more than one could be the current waiver.
- Change only what the table above lists, replacing text in place, never retyping the legal text.
- Turn the PDF off with the form properties `importedPdfEnableThumbnail`, `importedPdfEnablePreviewButton` and `importedPdfAutoresponderAttachment`, each set to `No`.
- Read every changed field back afterwards, search the whole form for the old city and state, and take a screenshot of the public page after it finishes loading.
- Report the copied email settings to the person instead of changing them.
- Give the person the link from the form's `url` (`GET /API/form/<id>`) once the form passes the read-back.
- Stop and ask the person to sign in again if Jotform answers `401`. The session times out, and nothing was changed.

## Good result and common mistake

Good: two new forms named for their events, each naming its own city and state in the heading and both legal sections, enabled, with the old event's city appearing nowhere and no PDF preview. The event owner has each link.

Mistake: cloning the kiosk version. Mistake: leaving the "Clone of" title, the old city in the heading, or the old state in one of the two legal sections. Mistake: leaving the copy disabled because the source was disabled. Mistake: leaving the attached PDF on, so entrants see and receive a waiver that names another event's city and state.

## Source and review

Source: the Accelerate Scottsdale and Miami waivers, made 2026-11-06 by cloning the non-kiosk Nashville waiver. On 2026-12-29 the Charlotte waiver was made the same way. Its read-back found that the clone still showed a PDF naming an earlier event's city and state; Kaelyn decided the waiver doesn't need a PDF, and confirmed that Vonazon makes the raffle waiver graphic and the production company prints it. The PDF was turned off with the properties above and the public page was checked again. Proposed subject reviewer: Kaelyn. GitHub approval isn't legal approval of the waiver, the Official Rules or the governing-law choice.
