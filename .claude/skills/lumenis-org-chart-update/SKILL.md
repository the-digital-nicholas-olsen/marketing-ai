---
name: lumenis-org-chart-update
description: Update the Vision Sales and AES Sales org chart sheets in the Vision Marketing Events Smartsheet workspace from a new Lumenis North America org chart PDF. Use whenever someone shares an org chart PDF (for example "2026.12.02 - December Org Chart.pdf"), even with no message - sharing the file is the request. Reads the PDF and both sheets, applies the adds, updates and deletes without asking, then reports what changed.
---

# Sales org chart update

Owner: Vision Marketing (Kaelyn Gray).
Status: draft procedure, written 2026-12-02 from one completed run (December 2026 chart); checks added 2026-12-09 after a recheck of that edition and a run on the next one. Review required.

HR sends a new North America org chart PDF about once a month. Marketing keeps the two sales divisions in Smartsheet so other procedures can look up a rep's division, RSM and cost center: the [attendee lists](../lumenis-accelerate-attendee-lists/SKILL.md#division) division rule, the RSM Name picklist check in [Accelerate Smartsheet setup](../lumenis-accelerate-campaign/references/smartsheet.md) and the [flight approval check](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md).

**Trigger:** an org chart PDF shared on its own is a request to run this skill. Don't ask what to do with it; start at step 1.

## Inputs

- **The org chart PDF.** It has a cover page, then one page per team. Only two pages are used: **Vision Sales** and **Aesthetic Sales**. The other pages (leadership, marketing, finance, service and so on) are not tracked in Smartsheet.
- **Two sheets** in the **Vision Marketing Events** workspace: `Vision Sales Org Chart (<date>)` and `AES Sales Org Chart (<date>)`. Find them with Smartsheet search ("org chart"). If either is missing, or more than one matches, stop and ask.

The sheet layout (columns, no vacancy rows, naming, interim titles) is defined once in [Reading the org chart](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md#reading-the-org-chart). Follow it; this skill adds only the monthly refresh steps. Observed 2026-12-02: both sheets have Name, Title, Territory / Region, Department, Reports To, Manager Cost Center, Email (column formula) and Notes.

## Procedure

### 1. Read the PDF

Read every page and find the two sales pages. For each person write down: name, title (RSM, DSM, Regional DSM, Sr. SM, SM, Sr. ASM, ASM, Interim CAD RSM), territory, their RSM and the RSM's cost center (the number under the RSM's name). Box colors only mark role type (DSM, SM, open). They don't carry extra data.

### 2. Read both sheets in full

Read each sheet with all columns and check it isn't sampled (rows returned = rows in sheet). Fetch column IDs with `get_columns`; never reuse IDs from an earlier run.

### 3. Compare, person by person

Group by RSM and compare both ways. Do this even when both sheet names already carry the PDF's date: the same edition can be shared again, and the sheets may hold earlier errors. Report "no changes" only after the full comparison.

| Finding | Action |
|---|---|
| On the PDF, not on the sheet | **Add** a row |
| On the sheet, not on the PDF | **Delete** the row |
| Title, territory, RSM or cost center differs | **Update** those cells |
| A new RSM fills a vacancy | Update the RSM's own row, and change Reports To on every rep under them (for example from `OPEN (RSM Central)`) |
| An RSM changes title or region | Update the RSM's row; their reps' Reports To stays unless the name changed |

Rules:

- **OPEN boxes get no row.** When a whole RSM seat is open, the reps under it show `OPEN (RSM <Region>)` in Reports To.
- **Keep the sheet's spelling of names** when the PDF only shortens or misspells them (Mike/Michael, Matt/Matthew, Joe/Joseph, a dropped letter). The sheet's names carry earlier [email check](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md#verify-emails-after-every-org-chart-change) corrections, and the Email formula builds the address from Name. Note each mismatch in the report instead.
- **Reports To uses the short name shown on the PDF** (for example `Sam Lee` even when that RSM's own row says `Samuel Lee`), as existing rows already do.
- **Manager Cost Center** is the RSM's number from the PDF. RSM rows take the VP's cost center. Write it as text, digits only. A value with a trailing `.0` (seen 2026-12-09 on three RSM rows) counts as different: update it to the plain number, because the `.0` breaks lookups and gets copied onto flight sheets. Leave existing Notes as they are (Canadian cost center notes, "Not <other person>" notes).
- **Don't write to Email.** It's a column formula: `first.last@lumenis.com`, blank for OPEN. Addresses for new people are a guess until someone checks them.
- A person whose name is on the other division's page has moved. Delete them from one sheet and add them to the other.

### 4. Apply without asking

Don't stop for a yes. Sharing the PDF is standing approval to apply every add, update and delete from the comparison (set by the Vision Marketing owner on 2026-12-02). This covers the Smartsheet connector's usual confirmation before multi-row writes and deletes.

Deleted rows can't be restored, so first record each deleted row's full values (Name, Title, Territory / Region, Reports To, Manager Cost Center, Notes) for the report. Then on each sheet: `update_rows` for the changes, `add_rows` (Department set to the sheet's picklist value, Email left out) and `delete_rows` (10 IDs per call at most). Report any failed call; never say done when one errored.

### 5. Read back

Filter each sheet to the changed names and to anyone whose Reports To changed. Confirm the values, that the Email formula filled for new rows, that deleted names are gone, and that the row count is the old count plus adds minus deletes. Check that no rep still reports to an RSM placeholder that has been filled, and that every Manager Cost Center you wrote reads back as a plain number with no `.0`.

### 6. Hand off the manual steps

- **Rename:** the Smartsheet connector can't rename a sheet. Ask the user to change the date in both sheet names to the PDF's date, `(YYYY.MM.DD)`.
- **Email check:** the sheets changed, so a person must run the [email check](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md#verify-emails-after-every-org-chart-change) before the emails are used to fill flight sheets. An agent can't do it. Name the new people whose addresses are only formula guesses.

## Output

After the read-back, in chat: links to both sheets; per sheet, a table of every add, update (old → new) and delete made, with the deleted rows' recorded values, and the old and new row counts; name spellings left as they were; and the rename and email check reminders.

**Missing input:** if the PDF has no Vision Sales or Aesthetic Sales page, or a page can't be read, stop for that sheet and say which page. If one sheet can't be found or written, finish the other and report what's left.

## Example

A December chart shows a new RSM Central, a new ASM under the SouthEast RSM and one SM missing from the West. The run updates the new RSM's row (title and region), changes Reports To on seven Central reps from `OPEN (RSM Central)` to the RSM's name, adds one row and deletes one row, then reports all of it. The sheet keeps the same row count and every Central rep reports to the new RSM.

**Mistake to avoid:** adding a row for each purple OPEN box, or "fixing" a rep's name to the PDF's nickname, which breaks their email.

## Boundaries

- The only writes are to the two org chart sheets. Don't edit approval sheets, picklists or forms from this skill; other procedures check those against the org chart.
- People's names, cost centers and sheet links stay in Smartsheet. Never copy them into this repository or an issue.
