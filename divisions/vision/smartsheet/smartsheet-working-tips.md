# Smartsheet working tips (draft)

- Division: US Vision Marketing. The tips are about Smartsheet itself, so they likely hold elsewhere, but they were only seen in the Vision workspaces.
- Scope: practical fixes for jobs the Smartsheet connector can't do or does badly, and house formats for Vision event sheets. Not a procedure on its own; the procedures in this folder link here.
- Subject owner: Kaelyn Gray; maintainer: @the-digital-nicholas-olsen.
- Status: draft. Observed 2026-09-12 to 2026-10-20 while editing Vision Marketing Events sheets; treatment lane rows added 2026-12-08; reading without the connector added 2026-12-17. Smartsheet changes its interface often, so recheck before relying on a tip.

## Use this when

A Smartsheet task stalls on something the connector can't do (change a sheet's view, move a folder, fit column widths), the connector isn't available and a sheet has to be read, or rows are being added to a show's `Agenda` sheet.

## Agenda sheets

**Day header rows** (`DAY 1 – FRIDAY, OCTOBER 9`) are all caps, bold, underlined, with a light grey background across the row. Through the API the format descriptor is `,,1,,1,,,,,18,,,,,,,` (bold, underline, background palette index 18, light grey). Set it on the row **and** on the `Activity` cell: the cell carries its own format, which overrides the row's, so a row-only update shows no underline. A cell update must include `value`. Palette indexes are listed in the public server info (`https://api.smartsheet.com/2.0/serverinfo`, `formats.color`); open it in a browser tab, since a fetch from the Smartsheet app is blocked.

**Treatment lane rows** (the E7 schedule from the [treatment lane planner](../../../.agents/skills/lumenis-treatment-lane-planner/SKILL.md)) go directly under that day's `Exhibit Hall Hours` row: one row per lane per time block, in time order, with the lanes in order inside each block. Block times follow [Treatment blocks](../../../.agents/skills/lumenis-treatment-lane-planner/SKILL.md#treatment-blocks) in the lane planner.

A one-lane show uses `Clinical Treatments` as the Activity, with no background color, even when the lane offers two devices. With two or three lanes, name each row by lane number and device, and color it by device; lane numbers follow the order Kaelyn gives the lanes. The full three-lane set:

| Activity | Background | Palette index | Format descriptor |
|---|---|---|---|
| `Treatments – Lane 1: OptiLIFT` | light purple `#EBC7EF` | 16 | `,,,,,,,,,16,,,,,,,` |
| `Treatments – Lane 2: TriLIFT` | light pink `#FFCCD2` | 11 | `,,,,,,,,,11,,,,,,,` |
| `Treatments – Lane 3: OptiLIGHT` | light blue `#B9DDFC` | 15 | `,,,,,,,,,15,,,,,,,` |

Put the booth in `Location` and the start and end times in `Start` and `End`, and leave `Who's Involved` blank until clinical trainers or KOLs are confirmed. Set the format on the row (it colors the blank cells) and on every cell that has a value. To insert the rows, send one `add_rows` call per day with `siblingId` = that day's `Exhibit Hall Hours` row; the rows land below it in the order sent. When the last block of the day is shorter so treatments end 20 minutes before the hall closes, say so in `Notes` (for example `40-min block: treatments end 20 min before the hall closes at 6:00 PM`).

Mistake: picking the darker purple (index 24, `#D190DA`) for OptiLIFT. It doesn't match the light pink and blue.

**Agenda sheets are flat**, with no collapsible parent rows. To flatten one without scrambling the order, don't batch `outdent`: one update moves the rows as a block and bunches children from different parents together. Instead record the current order, then send one update listing every row except row 1, in that order, each with `siblingId` = row 1's ID. Find child rows with the filter `=COUNT(ANCESTORS([Activity]@row)) > 0`.

**`Who's Involved` holds the presenter's or team's name, never `Notes`.** If the column is a contact list, the API rejects plain text and name-only contacts (it needs an email for each), so make the column a text column (`TEXT_NUMBER`) rather than falling back to Notes. New Agenda sheets should start with it as text. Accelerate agendas use a different layout without this column.

## Things the connector can't do

| Task | Do it in the browser |
|---|---|
| Switch a sheet from the new Table view to Grid | Open the sheet by its permalink (sheet IDs in `/sheets/<id>` URLs are refused; get the link from the sheet's path). Table view loads with `?view=grid&newview=true`, classic Grid with just `?view=grid`; check the URL before clicking, because on a Grid sheet the same spot is the Print button. Use the view dropdown at the top left of the toolbar > **Grid**. The first time, a feedback dialog appears: tick "Don't show this again". The choice sticks. |
| Move a folder to another workspace | Open the folder's permalink, which loads the classic Browse tree. Drag the folder onto the target workspace's name and confirm the sharing prompt. Subfolders and contents move with it. Check the result afterwards. |
| Fit column widths | Smartsheet has no auto-fit in either view. The connector can set a column's pixel `width`, so estimate widths from the content. Opening a `newview=true` link switches that sheet to Table view for the person, so switch it back after. |
| Copy a whole folder | See [trade show planner](trade-show-planner.md): **Save as New** in the browser, or copy each sheet from its template sheet. |

## Reading a whole sheet without the connector

Use this when the Smartsheet connector isn't available in the session but the person is signed in to Smartsheet in the browser, and the job is to check a sheet's text (for example, "make sure no row still mentions X"). It's read-only: make any edits by hand in the sheet, or wait until the connector is back. Observed 2026-12-17 on Sprint Plans sheets; the page's internal names below can change without notice, so check them first.

1. Open the sheet from Smartsheet search or its permalink, not a `/sheets/<id>` URL. Make the browser viewport wide (about 1600 px) so more columns show at once.
2. Expand the rows you need. Collapsed child rows aren't on the page, so they can't be read. Find (Ctrl+F) jumps to a row by name, which is a quick way to reach a project.
3. The grid only puts the rows and columns on screen into the page. Each cell is an element with `data-client-type="gce"` and `data-client-index="rk:<row key>:<column number>"`; row numbers use `grn`, and column headers use `chd` with the same column number. In the browser's script tool, scroll the widest grid container (class `clsMC`) in small steps, no more than 300 px down and 500 px across, waiting about 350 ms after each step, and record every cell's text. Then filter by the Project column and search the text.
4. Check the count: the rows you captured for a project should match what the sheet shows for it. If the count is short, scroll more slowly and run it again.

The in-page `/2.0/sheets/<id>` endpoint returns 404, so the API isn't an option. Find (Ctrl+F) covers every column but stops on one match at a time, so it suits a single term rather than a full check.

Mistake: trusting a scan whose row count came out short. Large scroll steps or short waits skip rows, and the missing rows don't show up as errors.

## Mistakes to avoid

- Writing a presenter into `Notes` because the contact column rejected the value.
- Outdenting many rows in one call.
- Clicking toolbar positions without checking which view the sheet is in.

## Sources and open items

Source: Vision Marketing Events agenda and Master Budget work, September and October 2026; treatment lane format set by Kaelyn Gray on the 2027 Vision Expo and Vision Source Exchange agendas, December 2026. Sheet names, IDs and links stay in the internal work system. Open: whether these hold for the Accelerate and Sprint Plans workspaces has not been checked.
