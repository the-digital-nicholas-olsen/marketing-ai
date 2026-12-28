# Smartsheet working tips (draft)

- Division: US Vision Marketing. The tips are about Smartsheet itself, so they likely hold elsewhere, but they were only seen in the Vision workspaces.
- Scope: practical fixes for jobs the Smartsheet connector can't do or does badly, and house formats for Vision event sheets. Not a procedure on its own; the procedures in this folder link here.
- Subject owner: Kaelyn Gray; maintainer: @the-digital-nicholas-olsen.
- Status: draft. Observed 2026-09-12 to 2026-10-20 while editing Vision Marketing Events sheets; treatment lane rows added 2026-12-08; copying a template without the connector added 2026-12-28. Smartsheet changes its interface often, so recheck before relying on a tip.

## Use this when

A Smartsheet task stalls on something the connector can't do (change a sheet's view, move a folder, fit column widths), when a campaign template has to be copied into the live sprint plan without the connector, or when adding rows to a show's `Agenda` sheet.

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

## Copying a template into the live sprint plan without the connector

Use this when a campaign's template rows have to go into the live sprint plan and the Smartsheet connector isn't available, but the person is signed in to Smartsheet in the browser with edit access to both sheets. It carries out [sprint plan setup](../../../.agents/skills/lumenis-sprint-plan-setup/SKILL.md) by hand: that skill still decides the template, the dates, the default values and the checks. Observed 2026-12-28 on the Sprint Plans live sheet, adding six trade shows.

Before starting, check that the live sheet has every template column, that the campaign's Project row exists (one only) and that it has no template rows yet. Open the live sheet's **Automation** menu too: if a workflow alerts people when rows are added or changed, ask before going on.

1. **Copy the rows.** In the template (Grid view), select every row by its row number, right-click and choose **Copy to Another Sheet...**, then pick the live plan. The rows land at the bottom of the live plan with their owners, indentation and text. Don't choose **Move to Another Sheet**: it takes the rows out of the template. Count the new rows against the template before going on.
2. **Fill the due dates with a temporary formula.** In the block's first `Due Date` cell press **F2**, type the formula and press **Tab**. Select from that cell to the block's last row (click, then Shift-click) and press **Ctrl+D**. For an event with Day 1 on April 14 and a first business day after the show on April 19:

   ```
   =IF([Row Type]@row = "Workstream", "", IF(Timing@row = "First business day after show", DATE(2027, 4, 19), IF(Timing@row = "First business day after show + 2", DATE(2027, 4, 21), IF([Days from Event]@row = "", "", DATE(2027, 4, 14) + VALUE([Days from Event]@row)))))
   ```

   Keep `VALUE`: some `Days from Event` cells are stored as text. Rows with other wording in `Timing` need their own rule from the row's `AI Instructions`.
3. **Turn the formulas into plain dates.** With the same cells selected, right-click > **Copy**, right-click again > **Paste Special...** > **Values** > **OK**. Paste the same values into `Original Due Date`, starting at the block's first row. Never choose **Convert to Column Formula**: it changes the whole column for every project.
4. **Fill `Status` and `Sprint` the same way,** with `=IF([Row Type]@row = "Workstream", "", "Not Started")` and `=IF([Row Type]@row = "Workstream", "", "Backlog")`, then Paste Special > Values. Workstream rows stay blank.
5. **Move the block under its Project row.** Select the block by its row numbers, right-click > **Cut**, right-click the row that comes straight after the Project (and any rows already under it) and choose **Paste**. The block lands above that row. While it's still selected, click **Indent** in the toolbar once: Workstream rows go under the Project and Task rows stay under their Workstreams. With several campaigns, start with the block at the very bottom of the sheet.
6. **Move the teammates' own rows** under the Workstream they fit with the same Cut and Paste. A row pasted above the next Workstream row takes the level of the row above it, so it needs no indent; check that it lines up with the tasks around it.
7. **Save after each step,** then reload and check: row count against the template, the `Project` column on every new row, an owner on every task, each due date against `Days from Event`, and no rows left at the bottom of the sheet.

After Tab or a save the grid can shift sideways, so a click at the same spot hits another column. Take a new screenshot and check the column heading before every fill or paste. If a fill lands in the wrong place, reload without saving to throw it away.

Mistakes: typing a date or formula into a selected cell without F2 (nothing is entered); filling before checking which column is selected; leaving formulas in the date columns, so later date moves can't be typed or logged.

## Mistakes to avoid

- Writing a presenter into `Notes` because the contact column rejected the value.
- Outdenting many rows in one call.
- Clicking toolbar positions without checking which view the sheet is in.

## Sources and open items

Source: Vision Marketing Events agenda and Master Budget work, September and October 2026; treatment lane format set by Kaelyn Gray on the 2027 Vision Expo and Vision Source Exchange agendas, December 2026. Sheet names, IDs and links stay in the internal work system. Copying a template without the connector: done once, for six trade shows on the Sprint Plans live sheet, 2026-12-28; not tried with the Accelerate or Webinar templates. Open: whether the other tips hold for the Accelerate and Sprint Plans workspaces has not been checked.
