# Smartsheet working tips (draft)

- Division: US Vision Marketing. The tips are about Smartsheet itself, so they likely hold elsewhere, but they were only seen in the Vision workspaces.
- Scope: practical fixes for jobs the Smartsheet connector can't do or does badly, and house formats for Vision event sheets. Not a procedure on its own; the procedures in this folder link here.
- Subject owner: Kaelyn Gray; maintainer: @the-digital-nicholas-olsen.
- Status: draft. Observed 2026-09-12 to 2026-10-20 while editing Vision Marketing Events sheets; treatment lane rows added 2026-12-08. Smartsheet changes its interface often, so recheck before relying on a tip.

## Use this when

A Smartsheet task stalls on something the connector can't do (change a sheet's view, move a folder, fit column widths), or when adding rows to a show's `Agenda` sheet.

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

## Links, row inserts and formats in the browser grid

Use these when the connector isn't available and rows have to be added to a sheet in classic Grid view, for example a closing folder block in the Print Planner or new rows in the content library sheets. Observed 2026-12-17 on the Print Planner and the content library Catalog, Placements and Mimeo Library sheets.

- **Fill a row with Tab.** Click the row's first cell, press **F2**, type the value and press **Tab** to commit and move one column right. Repeat for each column, pressing Tab alone to skip a column you leave blank. A short pause between cells keeps every value; typing without F2 enters nothing. Count the Tab presses from the column order, and check the row with a reload afterwards.
- **Insert several rows at once.** Click the first row number, Shift-click the last, right-click the selection and choose **Insert N Rows Above** (or Below). The new rows take the indent of the row they're inserted next to. For one row, right-click its row number and choose **Insert Below**.
- **Add a link.** Select a cell that already holds the display text, press **Ctrl+K**, type the URL and press **Enter**. If the cell then shows the URL instead of the text, press Ctrl+K again, select all of the display text field, type the text and click **OK**.
- **Copy a row's highlight.** Select the source cells as a range (click the first cell, Shift-click the last; a whole-row selection doesn't work), click the format painter in the toolbar once, then click the first cell of the target row. Do one row at a time and check a screenshot before the next; batching these clicks or double-clicking the painter didn't apply the format. Scroll right first if the last column is off screen, or it's missed.
- **Get back to the first column.** After filling a wide row the grid stays scrolled right. Reload the sheet with `&rowId=<masked row ID>` on its URL to return to the left edge at that row.

Save the sheet when done, then reload and read the new rows back, links and formats included.
## Things the connector can't do

| Task | Do it in the browser |
|---|---|
| Switch a sheet from the new Table view to Grid | Open the sheet by its permalink (sheet IDs in `/sheets/<id>` URLs are refused; get the link from the sheet's path). Table view loads with `?view=grid&newview=true`, classic Grid with just `?view=grid`; check the URL before clicking, because on a Grid sheet the same spot is the Print button. Use the view dropdown at the top left of the toolbar > **Grid**. The first time, a feedback dialog appears: tick "Don't show this again". The choice sticks. |
| Move a folder to another workspace | Open the folder's permalink, which loads the classic Browse tree. Drag the folder onto the target workspace's name and confirm the sharing prompt. Subfolders and contents move with it. Check the result afterwards. |
| Fit column widths | Smartsheet has no auto-fit in either view. The connector can set a column's pixel `width`, so estimate widths from the content. Opening a `newview=true` link switches that sheet to Table view for the person, so switch it back after. |
| Copy a whole folder | See [trade show planner](trade-show-planner.md): **Save as New** in the browser, or copy each sheet from its template sheet. |

## Mistakes to avoid

- Writing a presenter into `Notes` because the contact column rejected the value.
- Outdenting many rows in one call.
- Clicking toolbar positions without checking which view the sheet is in.

## Sources and open items

Source: Vision Marketing Events agenda and Master Budget work, September and October 2026; treatment lane format set by Kaelyn Gray on the 2027 Vision Expo and Vision Source Exchange agendas, December 2026. Sheet names, IDs and links stay in the internal work system. Open: whether these hold for the Accelerate and Sprint Plans workspaces has not been checked.
