---
name: lumenis-org-chart-update
description: Update the VIS Sales and AES Sales org chart sheets in the Accelerate Series (Master) Smartsheet workspace from a new Lumenis North America org chart PDF. Use whenever someone shares an org chart PDF (for example "2026.12.02 - December Org Chart.pdf"), even with no message - sharing the file is the request. Reads the PDF and both sheets, applies the adds, updates and deletes without asking, then reports what changed.
---

# Sales org chart update

Owner: Vision Marketing (Kaelyn Gray).
Status: draft procedure, written 2026-12-02 from one completed run (December 2026 chart); checks added 2026-12-09 after a recheck of that edition and a run on the next one; edition date moved from the sheet names to the Notes header 2026-12-16; browser steps added 2026-12-30 from one run without the connector; sheets moved to the Accelerate Series (Master) workspace and the Vision sheet renamed 2026-12-30. Review required.

HR sends a new North America org chart PDF about once a month. Marketing keeps the two sales divisions in Smartsheet so other procedures can look up a rep's division, RSM and cost center: the [attendee lists](../lumenis-accelerate-attendee-lists/SKILL.md#division) division rule, the RSM Name picklist check in [Accelerate Smartsheet setup](../lumenis-accelerate-campaign/references/smartsheet.md) and the [flight approval check](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md).

**Trigger:** an org chart PDF shared on its own is a request to run this skill. Don't ask what to do with it; start at step 1.

## Inputs

- **The org chart PDF.** It has a cover page, then one page per team. Only two pages are used: **Vision Sales** and **Aesthetic Sales**. The other pages (leadership, marketing, finance, service and so on) are not tracked in Smartsheet.
- **Two sheets** in **Accelerate Series (Master) > Sales Org Charts**: `VIS Sales Org Chart` and `AES Sales Org Chart`. Until 2026-12-30 they were in the Vision Marketing Events workspace and the Vision sheet was named `Vision Sales Org Chart`. The names have had no date since 2026-12-16. Find them with Smartsheet search ("org chart"). Search can show an old name for a while after a rename, so take each sheet's current name from `get_sheet_summary`. If either is missing, or more than one matches, stop and ask.

The sheet layout (columns, no vacancy rows, naming, interim titles) is defined once in [Reading the org chart](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md#reading-the-org-chart). Follow it; this skill adds only the monthly refresh steps. Observed 2026-12-02: both sheets have Name, Title, Territory / Region, Department, Reports To, Manager Cost Center, Email (column formula) and Notes. Since 2026-12-16 the Notes header carries the edition date: `Notes (Last updated YYYY.MM.DD)`.

## Procedure

### 1. Read the PDF

Read every page and find the two sales pages. For each person write down: name, title (RSM, DSM, Regional DSM, Sr. SM, SM, Sr. ASM, ASM, Interim CAD RSM), territory, their RSM and the RSM's cost center (the number under the RSM's name). Box colors only mark role type (DSM, SM, open). They don't carry extra data.

### 2. Read both sheets in full

Read each sheet with all columns and check it isn't sampled (rows returned = rows in sheet). Fetch column IDs and exact titles with `get_columns`; never reuse IDs or the Notes title from an earlier run, because the Notes title changes each month.

### 3. Compare, person by person

Group by RSM and compare both ways. Do this even when both Notes headers already carry the PDF's date: the same edition can be shared again, and the sheets may hold earlier errors. Report "no changes" only after the full comparison.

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

### 5. Stamp the edition date

On each sheet, rename the Notes column to `Notes (Last updated YYYY.MM.DD)` with the PDF's date: `update_column` with only `title`, using the Notes column ID from step 2. Do this even when no rows changed, so the header shows the latest edition checked. Change only the title; the cells and other columns stay as they are.

Don't put the date anywhere else. A column description only shows when someone hovers over the header (the user couldn't find one on 2026-12-16), and a date row would get an Email formula value and be read as a person. Sheets aren't renamed: the connector's `rename_sheet` returned "not available" on 2026-12-16, which is why the date moved out of the sheet name.

### 6. Read back

Filter each sheet to the changed names and to anyone whose Reports To changed. Confirm the values, that the Email formula filled for new rows, that deleted names are gone, and that the row count is the old count plus adds minus deletes. Check that no rep still reports to an RSM placeholder that has been filled, that every Manager Cost Center you wrote reads back as a plain number with no `.0`, and that the Notes header shows the new date.

### 7. Hand off the manual step

- **Email check:** the sheets changed, so a person must run the [email check](../../../divisions/vision/smartsheet/accelerate-flight-approval-check.md#verify-emails-after-every-org-chart-change) before the emails are used to fill flight sheets. An agent can't do it. Name the new people whose addresses are only formula guesses.

## Without the connector

Use this when the session has no Smartsheet connector but the person is signed in to Smartsheet in Claude's browser with edit access. Steps 1, 3 and 7 don't change. Observed 2026-12-30: five rows added and both Notes headers renamed. Updates and deletes weren't needed that day, so those two browser steps are untested here.

1. **Open each sheet** from **Accelerate Series (Master) > Sales Org Charts** in Browse, in Grid view. Look at the **Automation** menu: if a workflow alerts people when rows change, ask before going on.
2. **Read the whole sheet** with [Reading a whole sheet without the connector](../../../divisions/vision/smartsheet/smartsheet-working-tips.md#reading-a-whole-sheet-without-the-connector). Blank rows at the bottom also show up in the scan, so count only rows with a Name. Every numbered row down to the last name should be there.
3. **Add people in the first blank rows** under the last name. Click the Name cell, then for each column press **F2**, type and press **Tab**: Name, Title, Territory / Region, Department, Reports To, Manager Cost Center. Stop before Email, which fills itself.
   - Type the cost center with a leading apostrophe (`'12345678`) so Smartsheet keeps it as text. The apostrophe doesn't show in the cell.
   - Department is a dropdown. Typing the exact picklist value after F2 and pressing Tab worked here; check that the cell shows it.
4. **Update or delete** with [Editing a text cell in the browser](../../../divisions/vision/smartsheet/smartsheet-working-tips.md#editing-a-text-cell-in-the-browser) and [Deleting a task row](../../../divisions/vision/smartsheet/smartsheet-working-tips.md#deleting-a-task-row). Record a deleted row's values first, as in step 4 of the procedure, and confirm the row with the person before deleting it.
5. **Stamp the date.** Double-click the Notes column header, replace only the **Name** in the box that opens, and click **Ok**. Leave Column Type alone.
6. **Save** with the Save icon and wait until it turns grey. Then reload the sheet, read it in full again and run the step 6 checks.

If the person isn't signed in or can only view the sheets, make no changes: give them the comparison from step 3 as the list of edits to make.

## Output

After the read-back, in chat: links to both sheets; per sheet, a table of every add, update (old → new) and delete made, with the deleted rows' recorded values, and the old and new row counts; name spellings left as they were; the new Notes header; and the email check reminder.

**Missing input:** if the PDF has no Vision Sales or Aesthetic Sales page, or a page can't be read, stop for that sheet and say which page. If one sheet can't be found or written, finish the other and report what's left.

## Example

A December chart shows a new RSM Central, a new ASM under the SouthEast RSM and one SM missing from the West. The run updates the new RSM's row (title and region), changes Reports To on seven Central reps from `OPEN (RSM Central)` to the RSM's name, adds one row and deletes one row, then reports all of it. The sheet keeps the same row count and every Central rep reports to the new RSM.

**Mistake to avoid:** adding a row for each purple OPEN box, or "fixing" a rep's name to the PDF's nickname, which breaks their email.

## Boundaries

- The only writes are to the two org chart sheets. Don't edit approval sheets, picklists or forms from this skill; other procedures check those against the org chart.
- People's names, cost centers and sheet links stay in Smartsheet. Never copy them into this repository or an issue.
