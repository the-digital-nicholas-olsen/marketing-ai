# Accelerate flight approval check (Vision or Aesthetics)

- Division: US Vision Marketing or US Aesthetics, whichever the requester names: Vision only, Aesthetics only, or both. The flight sheet holds both divisions; work only the rows and sheets for the division being checked. Do not apply this procedure to Hospital.
- Scope: Accelerate events with a shared flight registration sheet. Non-flight registrations are out of scope.
- System: Smartsheet event folder (see the [event backend shape](../../../.agents/skills/lumenis-accelerate-campaign/references/smartsheet.md#shape)) and the internal sales org chart sheets, Smartsheet copies of the monthly sales org chart (one for Vision Sales, one for Aesthetics Sales). Traveler names, practices, contact details, sheet links, IDs and cost center codes remain in the internal work system.
- Subject owner: Kaelyn Gray; maintainer: @the-digital-nicholas-olsen.
- Status: draft for review.
- Source and review: Kaelyn Gray's working procedure, set 2026-10-07 and narrowed to Vision only on 2026-10-23; extended to Aesthetics, with a human email check after org chart changes, on 2026-10-28; rep follow-up email templates added 2026-11-10; practices with more than two travelers barred from fill suggestions without explicit reviewer approval, and same-person matching by email, first name and area added, on 2026-11-20. Sheet names, column names and Division values were observed read-only in two Q4 2026 event folders on 2026-10-23 (Vision) and 2026-10-28 (Aesthetics).
- Division-specific gate: Vision retains its rep-entered `RSM Approval`; Aesthetics requires `RSM Approved (RSM to complete)`, as detailed below.

## Use this when

Someone asks to check flight approvals for an Accelerate city. The goal is to confirm that every traveler of the requested division on the flight sheet was approved through that division's rep approval sheet, with the RSM's approval, then fill in rep, manager and cost center details for the approved travelers.

**Pick the division first.** If the request doesn't say Vision, Aesthetics or both, ask. When checking both, run the steps once per division and keep the results in separate sections of the review list. Never match a Vision traveler against the AES sheet or the reverse, and never use one division's org chart for the other.

The check is **read-only until the review list is approved**. Post the list and ask whether it looks good. Write nothing before a clear yes.

**"Unchecked guests only"** means flight sheet rows whose `Send to Travel Agent` checkbox is not ticked. Skip rows whose notes columns say `DUPE` or `DISREGARD`, and the sheet's placeholder example rows. Such a run still covers both divisions unless the request names one; report each division separately.

**`Send to Travel Agent` is not part of the fill.** Tick it only when the reviewer asks, in a separate request after the rows are filled.

## Division settings

The steps are the same for both divisions. Only these inputs change:

| Setting | Vision | Aesthetics |
|---|---|---|
| Flight sheet rows | `Division` = `Vision` | `Division` = `Aesthetics` |
| Rep approval sheet | `VIS Rep Approval - <Event>` | `AES Rep Approval - <Event>` |
| RSM approval column | `RSM Approval` | `RSM Approved (RSM to complete)`. The AES sheet also has a separate `RSM Approval` column; do not use it for this check |
| Org chart sheet | `VIS Sales Org Chart` | `AES Sales Org Chart` |

Observed 2026-10-28: the AES column's description says marketing only sends a flight to the travel agency when it says `Yes`.

## Required inputs

- Read access to the event folder's `<City> Flight Registration (AES+VIS)` sheet and the rep approval sheet for each division being checked.
- Read access to the division's sales org chart sheet. Its `Notes` column header carries the org chart edition date, as `Notes (Last updated YYYY.MM.DD)`; say which edition was used. If a newer monthly org chart PDF has been issued, update the sheet from it first (see "Reading the org chart").
- **Confirmation that the org chart sheet's emails were verified by a person since the sheet last changed** (see "Verify emails after every org chart change"). If that hasn't happened, the check can still be posted for review, but no emails are written until it has.
- Write access to the flight sheet, used only after approval.

If a required sheet is missing, or the city has more than one event folder, stop and ask.

## 1. Read the sheets

**Flight sheet.** Filter `Division` to the division being checked before anything else. Drop the other division's rows entirely: do not match, count, flag or fill them. Read the first, middle and last name columns (labelled "as it appears on your government ID"), `Email`, `Company Name` (the practice), `Sales Rep`, `City`, `State` and the four output columns: `Salesperson Email`, `Sales Manager EMail`, `Cost Center` and `Lumenis Notes`.

Observed 2026-10-23: the `Division` picklist offers only `Vision`, but Aesthetics rows hold a typed `Aesthetics` value because validation is off. A blank or other value is unclear. List it in the review rather than guessing.

**Rep approval sheet.** Read `Rep Name`, `RSM Name`, the division's RSM approval column (see "Division settings"), `Practice / Account Name` and both attendees' first name, last name and email address (`Attendee #1` and `Attendee #2`). Each approval row can approve two people. A traveler qualifies as flight-approved only when their matching approval row's RSM approval column = `Yes`. A matching name and practice alone is not approval. Blank, `No`, pending or unexpected values are not approved; list the current value in the review and leave those travelers' flight-sheet cells unchanged. Approval of the review list does not replace this requirement.

Confirm that every row was read, not a sample.

## 2. Cross-reference

A match needs the **name and the practice** to line up: flight `Company Name` against approval `Practice / Account Name`.

**Same person by email.** Treat a traveler and an approval attendee as the same person, even when the last name or the practice differs, when all three hold:

- **Same email:** flight `Email` equals that attendee's email address on the approval row (ignore letter case and spaces).
- **Same first name or a nickname of it**, such as Liz for Elizabeth or Bill for William.
- **Same area:** the flight row's `City` / `State` is in the same city or metro area as the approval row's practice. If the approval row gives no location, it's the same area when the practice is in the rep's territory and that territory covers the flight row's state.

A different last name (maiden/married) or practice name (a second location, a new business name) does not block the match. Show both versions side by side. When the approval row's RSM approval column = `Yes`, put the traveler under **In both sheets — approved** and suggest filling the row. The fill still waits for the reviewer's approval of the list, and the rule for practices with more than two travelers still applies. If any of the three checks fails, the email is blank or shared (such as a general practice inbox used by more than one attendee), or the RSM approval isn't `Yes`, it stays a possible match.

| Group | Meaning |
|---|---|
| In both sheets — approved | Traveler found on the division's rep approval sheet with matching name and practice, or as the same person by email (above), and the RSM approval column = `Yes` |
| In both sheets — not RSM approved (flag) | Name and practice match, but the RSM approval column is blank, `No`, pending or another value. Report the value, the rep and the rep's RSM; do not fill the flight row |
| Possible match (flag) | Nickname, maiden/married name or small practice-name difference that doesn't pass the same-person-by-email check. Show both versions and why they look alike; don't decide |
| Flight sheet only | Traveler not found on the division's rep approval sheet |

For each flight-only traveler, find their sales rep and say where it came from: the flight sheet's `Sales Rep` cell, or the practice appearing elsewhere with a rep. If it can't be found, say so.

## 3. Post the review list and ask

Include, per division:

- Name, practice and the sheets each traveler is on.
- **Not RSM approved:** every traveler who is on both the flight sheet and the rep approval sheet but whose RSM approval is not `Yes`. Give the traveler, practice, current approval value, **the rep's name and the rep's RSM** (name and email, from the org chart sheet; use the approval row's `RSM Name` if the rep isn't on the chart, and say so). These are not flight-approved; the list feeds the rep follow-up emails in step 5.
- Same-person-by-email matches that are RSM approved: suggest filling them, and show both names and practices plus the shared email so the reviewer can see why.
- Possible-match flags, with both spellings side by side and the matching approval row's RSM approval value.
- For flight-only travelers: the salesperson's name and email, and their RSM's email (looked up as in step 4). This is for the report only; nothing is written to these rows.
- Practices with more than one traveler.
- **Always flag a practice with more than two travelers**, with every name, the practice's sales rep and that rep's RSM. If the rep or RSM can't be found, say so. Count travelers across the whole flight sheet for the division, including rows already sent to the travel agent.
- **Never suggest filling a practice with more than two travelers.** List it under the flag only: not under "approved", not as "ready to fill", and with no offer such as "confirm and I'll fill these". This holds even when every traveler is RSM approved. A suggestion can be accepted by mistake as a flight approval, and these flights need the division VP's and Stacey's sign-off first (see step 5).
- Any Canada flag from step 4.
- The org chart edition used, and whether its emails have been verified since it last changed.

Ask: "Does this look good?" Apply the reviewer's corrections before writing.

## 4. After approval, fill the flight sheet

For travelers in **In both sheets — approved**, plus identity-match flags the reviewer confirms **whose matching approval row also has the RSM approval column = `Yes`**. Re-read the approval field immediately before writing; if it is no longer `Yes`, leave the flight row unchanged and flag it. A reviewer confirming an identity match or approving the review list does not override a missing or negative RSM approval.

**Practices with more than two travelers are excluded** unless the reviewer explicitly approves filling that practice, by name, after the review list is posted. Approving the review list as a whole, confirming an identity match, or saying "looks good" does not count. Without that explicit approval, leave every row from the practice unchanged.

For each row that qualifies:

1. **Sales rep:** `Rep Name` from the rep approval row.
2. **`Salesperson Email`:** the rep's company address, from the org chart sheet's `Email`.
3. **`Sales Manager EMail`:** the rep's **RSM** (the sheet's `Reports To` on the rep's row), not the DSM.
4. **`Cost Center`:** the RSM's cost center (the rep row's `Manager Cost Center`). **Canadian guests always get the designated Canada cost center** (recorded internally), whoever the rep or manager is. Decide by where the guest or practice is located, not the rep's territory. If the country is unclear but the rep covers a Canadian territory, flag it instead of guessing.
5. **`Lumenis Notes`:** when more than one traveler comes from the same practice, list all of their names on each of their rows so it's clear who flies together.

Leave flight-only and not-RSM-approved rows unchanged unless told otherwise. If a rep or manager isn't on the org chart sheet, or a name is truncated or unusually formatted, leave the cell blank and list it in the report. Don't write emails from an org chart sheet whose emails haven't been verified since its last change.

## 5. Draft rep follow-up emails

Once the review list is approved, draft emails for every flight-sheet-only and not-RSM-approved traveler in the division being checked. These are drafts only: the reviewer checks and sends them.

- **To the sales rep, CC the rep's RSM**, with both addresses taken from the org chart sheet. Don't address the email to the RSM.
- Send one email per rep, covering all of that rep's travelers. When a rep has more than one practice, list the travelers as bullets grouped by practice (`<Practice>: <names>`).
- Use only the lines below. Don't add policy, background or a long sign-off.
- Each division has its own rep approval form for each city. Pull the link from Smartsheet: open the event's `VIS Rep Approval - <Event>` or `AES Rep Approval - <Event>` sheet, go to its forms, and copy that form's share link. Never reuse another city's or division's form, and never use an editor URL or a sheet link. If the form can't be found, leave the placeholder and flag it.
- If the org chart emails haven't been verified since the sheet last changed, say so with the drafts.

**Traveler not on the rep approval sheet:**

```text
To: {{REP_EMAIL}}
CC: {{RSM_EMAIL}}
Subject: Accelerate {{CITY}} – flight approval needed

Hi {{REP_FIRST_NAME}},
{{NUMBER}} guests from {{PRACTICE}}, {{TRAVELER_NAMES}}, have registered for flights to Accelerate {{CITY}}. They aren't on the {{VIS_OR_AES}} Rep Approval sheet yet.
Can you please submit here, if approved? {{REP_APPROVAL_FORM_URL}}
```

For one guest, the second line reads: `{{TRAVELER_NAME}} from {{PRACTICE}} has registered for a flight to Accelerate {{CITY}} and isn't on the {{VIS_OR_AES}} Rep Approval sheet yet.`

**Traveler on the sheet but not RSM approved:** no form link, because the row already exists.

```text
To: {{REP_EMAIL}}
CC: {{RSM_EMAIL}}
Subject: Accelerate {{CITY}} – RSM approval needed for {{PRACTICE}}

Hi {{REP_FIRST_NAME}},
{{TRAVELER_NAMES}} from {{PRACTICE}} are on the {{VIS_OR_AES}} Rep Approval sheet, but they still need {{RSM_FIRST_NAME}}'s RSM approval before we can book their flights.
```

Leave possible-match questions, such as a name spelled differently on the two sheets, out of the email. Those stay in the review list for the reviewer.

**More than two travelers from one practice:** always add this line to that rep's email, worded exactly as follows:

```text
Note: {{PRACTICE}} has {{NUMBER}} practice members on the flight registration sheet. Please confirm if the {{NUMBER}} flights have been approved by {{DIVISION_VP}} and Stacey, or advise which two people we should approve.
```

`{{DIVISION_VP}}` is the VP that the division's RSMs report to (`Reports To` on an RSM's org chart row), by first name. Look it up on the current edition each time rather than reusing an earlier one.

Fictional example: rep Jordan Example has three travelers from Lake Example Eye Care and one from Example Vision, and none of them are on the approval sheet. Jordan gets one email, CC to their RSM, with two practice bullets, the "more than two travelers" note for Lake Example Eye Care, and the division's rep approval form link.

## Reading the org chart

Look reps up in the division's **sales org chart sheet**, not the PDF. Each is a Smartsheet transcription of one sales page of the org chart (`VIS Sales Org Chart` or `AES Sales Org Chart`, both in **Accelerate Series (Master) > Sales Org Charts**), with one row per named person:

| Column | Holds |
|---|---|
| `Name` | Person. Correct misspellings here (see below) |
| `Title`, `Territory / Region` | As printed on the chart (RSM, DSM, SM / Sr. SM, ASM / Sr. ASM) |
| `Department` | `Vision Sales` or `AES Sales` |
| `Reports To` | The rep's RSM; for an RSM, the VP |
| `Manager Cost Center` | The `Reports To` person's cost center, typed from the chart |
| `Status` | Formula, if present. Observed on the Vision sheet only on 2026-10-28; neither sheet had it on 2026-12-02 |
| `Email` | Column formula: `firstname.lastname@` the company domain, built from `Name` |
| `Notes (Last updated YYYY.MM.DD)` | Caveats only, such as the Canada cost center, an open RSM region or a name that is easy to confuse. The header's date is the org chart edition the sheet was last updated from (changed 2026-12-16 from `Notes`, so the sheet names no longer carry a date). Match the column by its `Notes` prefix, since the date changes each month |

Find the rep and use `Reports To` and `Manager Cost Center`.

**No vacancy rows.** Vacant (`OPEN`) positions are not rows; the sheets list named people only. To find out whether an RSM spot is open, check the org chart PDF or the rep row's `Notes`. A rep or RSM who isn't in the sheet is flagged, never guessed.

**Format for new org charts.** When a new org chart is provided, copy the current sheet's format for that division exactly. Read the existing sheet first to confirm the layout:

- Use the same columns in the same order. Don't add columns. Keep `Status` (where present) and `Email` as column formulas.
- One row per person, grouped by region: each RSM's row first, then that RSM's reports.
- Leave out vacant (`OPEN`) positions.
- Name the sheet `VIS Sales Org Chart` or `AES Sales Org Chart`, with no date. Put the chart's edition date in the `Notes` column header instead: `Notes (Last updated YYYY.MM.DD)`.
- Carry forward any name spelling corrections from the previous edition, then run the email check below.

- **Open RSM** (confirmed from the PDF): leave `Sales Manager EMail` and `Cost Center` blank for that region's reps and list them in the review for the reviewer to decide. Never borrow the other division's RSM.
- **Interim or acting titles:** treat them as the manager, and mention them in the report.
- **Same name on the other division's chart:** use only the sheet for the division being checked. Similar surnames are not the same person.
- **Truncated or unusual names:** the `Email` formula can't be trusted until the email check passes. Flag it.
- **Keeping it current:** org charts come out monthly. When a newer PDF arrives, follow [org chart update](../../../.agents/skills/lumenis-org-chart-update/SKILL.md) to update the division's sheet from its sales page, including each row's `Manager Cost Center` (or make a new sheet named for the new edition, in the format above), then verify its emails before running the check. Read the PDF only for that refresh or to confirm an open position.

### Verify emails after every org chart change

The org chart PDF has spelling errors in people's names, and the `Email` formula builds each address from `Name`, so a misspelled name produces an invalid address. **Whenever an org chart sheet changes** (a new edition, a new sheet, or any edit to `Name`), a person must check every email on it before it is used to fill flight sheets:

1. Copy the whole `Email` column from the org chart sheet.
2. Paste all of the addresses into the To line of a new email draft in the company mail client. Do not send it.
3. Look for any address the mail client can't resolve (shown as unrecognised or invalid).
4. For each invalid address, find the person's correct spelling and **fix the `Name` cell** in the org chart sheet. The `Email` formula updates on its own. Don't type over the `Email` cell.
5. Paste the corrected addresses into the draft again to confirm they resolve, then discard the draft.

This step needs a person with access to the company directory; an agent can't do it. Before writing emails to a flight sheet, an agent asks whether the check was done for the current version of the sheet and says so in the review list. Because corrections live in `Name`, they carry forward when the next edition copies the previous sheet's names; a fresh transcription from the PDF can reintroduce the error, which is why the check runs on every change.

Fictional check: the chart prints "Jonh Example", so the formula gives `jonh.example@`, which the draft flags as unresolved. The person fixes `Name` to "John Example", the address becomes `john.example@`, and the draft resolves it.

### Fictional example

A practice has three Aesthetics travelers on the flight sheet. Two match an AES approval row exactly; the third is listed as "Liz" on the flight sheet and "Elizabeth" on the approval row. The approval row for the first two has `RSM Approved (RSM to complete)` = `Yes`; the row for Elizabeth is blank. The review list flags the Liz/Elizabeth pair, lists Elizabeth as not RSM approved with her rep and the rep's RSM so the team can email the RSM, flags the practice for having more than two travelers, and names its rep and RSM. Because the practice has three travelers, the review list does not offer to fill any of its rows, and approving the list leaves all three unchanged. Only if the reviewer later says to fill that practice by name do the first two rows get the rep's email, the RSM's email, the RSM's cost center and a note listing all three names. Elizabeth's row stays unchanged until her approval row says `Yes`.

## Avoid

- Writing to any sheet before the review list is approved.
- Treating a name/practice match as flight approval, or filling a flight row when its matching approval row's RSM approval column is not `Yes`.
- Suggesting, offering or filling rows for a practice with more than two travelers without the reviewer's explicit approval of that practice.
- Using the AES sheet's plain `RSM Approval` column instead of `RSM Approved (RSM to complete)`.
- Mixing divisions: matching against the other division's approval sheet or looking reps up on the other division's org chart.
- Changing the AES or VIS Rep Approval sheets. They are read-only references.
- Adding rows or columns to the flight sheet.
- Using the DSM as the sales manager.
- Typing over the org chart's `Email` formula; fix the `Name` instead.
- Writing emails from an org chart sheet that changed and hasn't had its emails verified.
- Copying traveler details, sheet links or cost center codes into public issues or pull requests.
- Addressing follow-up emails to the RSM instead of the rep, or sending them without the reviewer's go-ahead.

## Missing information and decisions

- The rep approval sheets have their own `RSM Name` column. The procedure uses the org chart sheet. If they disagree, flag both values and ask the reviewer to resolve the conflict before filling the affected manager fields.
- The flight sheet's `Division` picklist lists only `Vision`. The [event backend reference](../../../.agents/skills/lumenis-accelerate-campaign/references/smartsheet.md#known-source-template-failures) already records this. Until the template offers both values, typed values can vary.
- This file covers both divisions but lives in the Vision folder. Move it to a shared location if Aesthetics procedures get their own folder.

## Maintenance

Review date: 2026-11-10. Revalidate sheet and column names on each new event folder; copied templates can drift. Keep the review list and approval evidence in the internal work system.
