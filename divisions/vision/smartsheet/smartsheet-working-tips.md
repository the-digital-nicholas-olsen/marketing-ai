# Smartsheet working tips (draft)

- Division: US Vision Marketing. The tips are about Smartsheet itself, so they likely hold elsewhere, but they were only seen in the Vision workspaces.
- Scope: practical fixes for jobs the Smartsheet connector can't do or does badly, and house formats for Vision event sheets. Not a procedure on its own; the procedures in this folder link here.
- Subject owner: Kaelyn Gray; maintainer: @the-digital-nicholas-olsen.
- Status: draft. Observed 2026-09-12 to 2026-10-20 while editing Vision Marketing Events sheets; treatment lane rows added 2026-12-08; save rule and reading without the connector added 2026-12-17; copying a template without the connector, and Find & Replace, fill down and linked-cell edits, added 2026-12-28. Smartsheet changes its interface often, so recheck before relying on a tip.

## Use this when

A Smartsheet task stalls on something the connector can't do (change a sheet's view, move a folder, fit column widths), when a campaign template has to be copied into the live sprint plan without the connector, the connector isn't available and a sheet has to be read, many rows need the same change in the browser, or rows are being added to a show's `Agenda` sheet.

## Agenda sheets

**Day header rows** (`DAY 1 – FRIDAY, OCTOBER 9`) are all caps, bold, underlined, with a light grey background across the row. Through the API the format descriptor is `,,1,,1,,,,,18,,,,,,,` (bold, underline, background palette index 18, light grey). Set it on the row **and** on the `Activity` cell: the cell carries its own format, which overrides the row's, so a row-only update shows no underline. A cell update must include `value`. Palette indexes are listed in the public server info (`https://api.smartsheet.com/2.0/serverinfo`, `formats.color`); open it in a browser tab, since a fetch from the Smartsheet app is blocked.

**Treatment lane rows** (the E7 schedule from the [treatment lane planner](../../../.agents/skills/lumenis-treatment-lane-planner/SKILL.md)) go directly under that day's `Exhibit Hall Hours` row: one row per lane per time block, in time order, with the lanes in order inside each block. Block times follow [Treatment blocks](../../../.agents/skills/lumenis-treatment-lane-planner/SKILL.md#treatment-blocks) in the lane planner.

Name the rows by what the show offers, and use the same name for the session in BoomPop (tiers are in the [trade show planner](trade-show-planner.md)):

| Show | `Activity` |
|---|---|
| Tier 1 with more than one lane | `[Device] Treatments: Lane [#]`, one row per lane |
| Tier 1 with one lane that offers two devices (AAO Ophthalmology) | `OptiLIFT or TriLIFT Treatments` |
| Tier 2 and Tier 3 | `OptiLIFT Treatments`; these shows offer only OptiLIFT |

Don't use the older names `Clinical Treatments` or `Treatments – Lane 1: OptiLIFT` (changed 2026-12-30). One-lane rows are light purple, like OptiLIFT below. With two or three lanes, color each row by device; lane numbers follow the order Kaelyn gives the lanes. The full three-lane set:

| Activity | Background | Palette index | Format descriptor |
|---|---|---|---|
| `OptiLIFT Treatments: Lane 1` | light purple `#EBC7EF` | 16 | `,,,,,,,,,16,,,,,,,` |
| `TriLIFT Treatments: Lane 2` | light pink `#FFCCD2` | 11 | `,,,,,,,,,11,,,,,,,` |
| `OptiLIGHT Treatments: Lane 3` | light blue `#B9DDFC` | 15 | `,,,,,,,,,15,,,,,,,` |

**Booth number.** Always put the booth number in `Location` (`Booth #123`) when the show's `Fast Facts` sheet has one, without being asked. If there's no number yet, leave `Location` as it is and say so; never guess, and don't mistake the booth size for the number.

**Approval.** `Who's Involved` shows whether a treatment row is approved, and [BoomPop Know Before You Go](../../../.agents/skills/lumenis-boompop-kbyg/SKILL.md#7-build-the-agenda) imports only approved rows. Leave it blank until Kaelyn says the show's clinical treatment schedule is approved, then enter `Clinical Trainer` on its treatment rows. Put the trainer's name there instead once it's known, and a doctor's name on a block a doctor covers. Don't replace a name that's already there with `Clinical Trainer`.

Put the start and end times in `Start` and `End`. Set the format on the row (it colors the blank cells) and on every cell that has a value. To insert the rows, send one `add_rows` call per day with `siblingId` = that day's `Exhibit Hall Hours` row; the rows land below it in the order sent. When the last block of the day is shorter so treatments end 20 minutes before the hall closes, say so in `Notes` (for example `40-min block: treatments end 20 min before the hall closes at 6:00 PM`).

Mistake: picking the darker purple (index 24, `#D190DA`) for OptiLIFT. It doesn't match the light pink and blue.

**Agenda sheets are flat**, with no collapsible parent rows. To flatten one without scrambling the order, don't batch `outdent`: one update moves the rows as a block and bunches children from different parents together. Instead record the current order, then send one update listing every row except row 1, in that order, each with `siblingId` = row 1's ID. Find child rows with the filter `=COUNT(ANCESTORS([Activity]@row)) > 0`.

**`Who's Involved` holds the presenter's or team's name, never `Notes`.** If the column is a contact list, the API rejects plain text and name-only contacts (it needs an email for each), so make the column a text column (`TEXT_NUMBER`) rather than falling back to Notes. New Agenda sheets should start with it as text. Accelerate agendas use a different layout without this column (see below).

**Accelerate agenda columns.** A new Accelerate agenda can still have default headers (`Column2` to `Column7`). In order, the columns are:

| Position | Header on a finished agenda | What goes in it |
|---|---|---|
| Primary | `Session` | Short session title, without the tagline |
| 2 | `Deck Link` | Link to the session's deck |
| 3 | `Track` | `VIS`, `AES`, `All (AES + VIS)` for shared sessions, or `Internal (Lumenis)` |
| 4 | `Room Assignment` | Room name |
| 5 and 6 | `Start`, `End` | Times, such as `9:00 AM` |
| 7 | `Speaker / KOL Credentials` | Presenters, separated by commas |

Compare with a finished agenda from an earlier city before filling one in. The `Run of Show` sheet can hold the same rows, so check whether a presenter or session change belongs there too, and ask if the request names only one sheet. Observed 2026-12-28 on one 2026 and one 2027 Accelerate agenda.

## Links, row inserts and formats in the browser grid

Use these when the connector isn't available and rows have to be added to a sheet in classic Grid view, for example a closing folder block in the Print Planner or new rows in the content library sheets. Observed 2026-12-17 on the Print Planner and the content library Catalog, Placements and Mimeo Library sheets.

- **Fill a row with Tab.** Click the row's first cell, press **F2**, type the value and press **Tab** to commit and move one column right. Repeat for each column, pressing Tab alone to skip a column you leave blank. A short pause between cells keeps every value; typing without F2 enters nothing. Count the Tab presses from the column order, and check the row with a reload afterwards.
- **Insert several rows at once.** Click the first row number, Shift-click the last, right-click the selection and choose **Insert N Rows Above** (or Below). The new rows take the indent of the row they're inserted next to. For one row, right-click its row number and choose **Insert Below**.
- **Add a link.** Select a cell that already holds the display text, press **Ctrl+K**, type the URL and press **Enter**. If the cell then shows the URL instead of the text, press Ctrl+K again, select all of the display text field, type the text and click **OK**.
- **Rename a linked cell.** Select the cell, press **Ctrl+K**, replace only the **Display Text** and click **OK**; the link stays. To change the link itself, replace the URL in the same box, or press Delete, then F2, type the new URL and press Tab.
- **Fill the same value down.** Fill the first cell or row, select from it down over the rows below (Shift+Arrow keys) and press **Ctrl+D**. This is the quick way to add several similar rows: fill one, copy it down, then change only the cells that differ. Links are copied too, so replace each one.
- **Copy a row's highlight.** Select the source cells as a range (click the first cell, Shift-click the last; a whole-row selection doesn't work), click the format painter in the toolbar once, then click the first cell of the target row. Do one row at a time and check a screenshot before the next; batching these clicks or double-clicking the painter didn't apply the format. Scroll right first if the last column is off screen, or it's missed.
- **Get back to the first column.** After filling a wide row the grid stays scrolled right. Reload the sheet with `&rowId=<masked row ID>` on its URL to return to the left edge at that row.

Save the sheet when done, then reload and read the new rows back, links and formats included.

### Replace text in many cells

Use Find & Replace (**Ctrl+F**) when the same text has to change in several cells, for example a renamed brochure. Observed 2026-12-28 on the content library Placements sheet and the Print Planner.

1. **Limit it to the cells you mean.** Select those cells first: with several cells selected, it searches and replaces only inside the selection. With one cell selected, it covers the whole sheet.
2. Type the old and new text and press **Enter** in the Find box, so the buttons turn on.
3. **Take a screenshot before clicking a button.** The box can open or move to a different spot, and a click on its old position lands on the grid behind it.
4. Click **Replace All** and read the message. `Replaced 4 matches` should equal the number of cells you expected.
5. Save, reload and read the cells back.

**It can't change a cell that has a link.** It finds the text but reports `Could not replace 2 matches`. Rename those one at a time with Ctrl+K, as above.

Mistake: running Replace All with one cell selected when the old name must stay somewhere else, such as source IDs, dated notes or another platform's file names.

## Things the connector can't do

| Task | Do it in the browser |
|---|---|
| Switch a sheet from the new Table view to Grid | Open the sheet by its permalink (sheet IDs in `/sheets/<id>` URLs are refused; get the link from the sheet's path). Table view loads with `?view=grid&newview=true`, classic Grid with just `?view=grid`; check the URL before clicking, because on a Grid sheet the same spot is the Print button. Use the view dropdown at the top left of the toolbar > **Grid**. The first time, a feedback dialog appears: tick "Don't show this again". The choice sticks. |
| Edit a cell in a hidden column (for example the budget tracker's `_Master Budget Actual`) | Hidden columns aren't on the grid, so they can't be clicked. Right-click the row number > **Edit...**: the form lists every column, hidden ones included. Change the value, click **OK**, then save the sheet (Ctrl+S, or the Save icon when it's active) and read the value back after a reload. Leave the column hidden. Observed 2026-12-17 on the FY27 budget tracker. |
| Move a folder to another workspace | Open the folder's permalink, which loads the classic Browse tree. Drag the folder onto the target workspace's name and confirm the sharing prompt. Subfolders and contents move with it. Check the result afterwards. |
| Move sheets to a folder in another workspace | In the classic Browse tree, expand the target workspace so the folder shows. Open the workspace the sheets are in, tick them, then drag one of them onto the folder; all the ticked sheets move. Confirm the sharing prompt. The sheets take on the target workspace's sharing, so compare both **Workspace Shared To** lists first and tell the person who gains, loses or changes access. Observed 2026-12-30 with two sheets. |
| Rename a sheet | In Browse, right-click the sheet > **Rename...**, type the new name and click **OK**. Observed 2026-12-30. |
| Fit column widths | Smartsheet has no auto-fit in either view. The connector can set a column's pixel `width`, so estimate widths from the content. Opening a `newview=true` link switches that sheet to Table view for the person, so switch it back after. |
| Copy a whole folder | See [trade show planner](trade-show-planner.md): **Save as New** in the browser, or copy each sheet from its template sheet. |

## Save after browser edits

Edits made in the Smartsheet grid in a browser stay in that browser until the sheet is saved. Other people and other browser sessions don't see them. This includes rows inserted or filled through right-click > **Edit...**: clicking **OK** on that form doesn't save the sheet. After the last edit, click the **Save** icon at the top left of the toolbar (or press Ctrl+S). It's dark while there are unsaved changes and turns grey once saved. Don't report the work as done until the icon is grey. Leaving or reloading the page before saving throws the edits away. Observed 2026-12-17 on the FY27 budget tracker: two of twelve rows didn't show in another browser until the sheet was saved.

**Table view is different: it saves each change by itself.** This applies when the URL has `newview=true` and the toolbar's view menu says **Table**. There's no Save icon, and pressing Ctrl+S only shows a message that changes save automatically. That also means a reload doesn't throw away a mistake: use Undo, or clear the cell. Still reload and read the values back before reporting the work as done. Observed 2026-12-28 on two Accelerate sheets.

## Filling cells in Table view

Use this to add or fill a few rows when the sheet opens in Table view and the connector isn't available. The Tab steps under [Links, row inserts and formats](#links-row-inserts-and-formats-in-the-browser-grid) were seen in classic Grid view; in Table view, tabbing quickly from cell to cell put a value in the wrong column and dropped the ones after it. Observed 2026-12-28 on two Accelerate sheets.

1. **Insert the rows first.** Click a cell in the row above and press **Ctrl+Alt+I** for a blank row below it, or right-click the row number and choose **Insert 1 row above** or **below**. Take a screenshot and check the blank rows are where you want them.
2. **Fill one cell at a time.** Click the cell, wait about a second, press **F2**, type the value and press **Tab** to commit. Wait about two seconds, then click the next cell. Don't use Tab to move along the row.
3. **Check each row in a screenshot** before starting the next, and refill any cell that stayed blank.
4. **Reload and read back** every row you added.

If someone else has the sheet open (their initial shows at the top right), rows can move while you work, so check the row before each group of edits.

Mistake: filling a whole row with shorter waits. Single cells stayed blank with no error on the sheet.

## Reading a whole sheet without the connector

Use this when the Smartsheet connector isn't available in the session but the person is signed in to Smartsheet in the browser, and the job is to check a sheet's text (for example, "make sure no row still mentions X"). It's read-only: make any edits by hand in the sheet, or wait until the connector is back. Observed 2026-12-17 on Sprint Plans sheets; the page's internal names below can change without notice, so check them first.

1. Open the sheet from Smartsheet search or its permalink, not a `/sheets/<id>` URL. Make the browser viewport wide (about 1600 px) so more columns show at once.
2. Expand the rows you need. Collapsed child rows aren't on the page, so they can't be read. Find (Ctrl+F) jumps to a row by name, which is a quick way to reach a project.
3. The grid only puts the rows and columns on screen into the page. Each cell is an element with `data-client-type="gce"` and `data-client-index="rk:<row key>:<column number>"`; row numbers use `grn`, and column headers use `chd` with the same column number. In the browser's script tool, scroll the widest grid container (class `clsMC`) in small steps, no more than 300 px down and 500 px across, waiting about 350 ms after each step, and record every cell's text. Then filter by the Project column and search the text.
4. Check the count: the rows you captured for a project should match what the sheet shows for it. If the count is short, scroll more slowly and run it again.

The in-page `/2.0/sheets/<id>` endpoint returns 404, so the API isn't an option. Find (Ctrl+F) covers every column but stops on one match at a time, so it suits a single term rather than a full check.

Mistake: trusting a scan whose row count came out short. Large scroll steps or short waits skip rows, and the missing rows don't show up as errors. On 2026-12-28, 700 px steps with a 180 ms wait missed rows. After jumping straight to a distant part of a long sheet, wait 2 to 3 seconds before reading.

## Loading many finished rows without the connector

Use this when a sheet has to be rebuilt or many prepared rows added, the connector isn't available, and pasting into the grid is blocked (Ctrl+C and Ctrl+V did nothing in Claude's browser). It needs edit access to the destination sheet and the right to create a sheet. Observed 2026-12-29 on the content library sheets, with about 480 and 290 rows.

Before starting, save a copy of the destination sheet's current rows outside Smartsheet, and check that nobody has changed the sheet since the rows were prepared.

1. **Match the columns.** Add any new columns to the destination first. Give the CSV the same column names, spelled the same way.
2. **Import the CSV into a new, blank sheet.** Choose **Create (+)** > **Import** > **Microsoft Excel**; the dialog accepts CSV files too. If it warns that sheet data will be replaced, continue only when the target is the new blank sheet. In this import, row 1 was blank and the data started at row 2.
3. **Copy the rows across.** Open the new sheet in Grid view, select its rows by row number, right-click and choose **Copy to Another Sheet...**, then pick the destination. The rows land at the bottom.
4. **Check before deleting anything.** Read the destination back and compare every cell and link with the CSV. If the new rows replace old ones, look for attachments and comments on the old rows, and delete the old rows only after the comparison is clean and the person has agreed to the replacement.
5. **Save, reload and count the rows again.** Then delete the temporary sheet.

Missing input: if the destination has changed since the copy was saved, stop and fold those changes into the CSV first. Otherwise the load undoes someone's work.

### Links that contain a comma

Smartsheet ends a link at the first comma, so the cell shows the full address but a click opens a broken one. Write each comma in a web address as `%2C`. For example, `…/PB-00012340%20Rev%20A,%20Letter.pdf` becomes `…/PB-00012340%20Rev%20A%2C%20Letter.pdf`. To find broken ones, compare the link's address with the text in the cell.

### After adding, renaming or removing columns

A report doesn't pick up new columns by itself. Open each report built on the sheet, use its **Columns** button to add the new columns, and save it. Also open its **Filter**: if you changed a value the filter uses (such as a category or audience label), the rows disappear from the report without an error.

### Before typing into a cell from a browser tool

Check the window size and the target cell first. In Claude's browser a custom window size resets when a turn ends, so a click at a saved position can land somewhere else. On 2026-12-29 one such click landed on the workspace name, and the typed text renamed the workspace. Set the size again, take a new screenshot, and confirm the row and column under the click before pressing F2. If text goes into the wrong place, undo it at once, reload and tell the person.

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

## Updating many rows at once without the connector

Use this when the same columns have to change on dozens of rows, the connector isn't available, and the person is signed in to Smartsheet in the browser with edit access. Marking a batch of files as archived in the content library sheets is one example. For one or two rows, use [the row's Edit form](#several-cells-on-one-row-the-rows-edit-form). Observed 2026-12-28 on the content library Catalog and Placements sheets.

Before starting, have the list of row numbers, the old and new value for each column, and the number of matches to expect. If a row on the list can't be matched to its item with certainty, leave it out and report it.

1. **Take a before copy.** Read the whole sheet as in [Reading a whole sheet](#reading-a-whole-sheet-without-the-connector) and keep the cell values, so the result can be compared cell by cell.
2. **Filter to the rows.** Set a value the target rows will share, such as today's `Last Checked`, then create a filter on it. Don't share the filter. Other people's rows can match too: list what the filter shows and mark the rows that must not change.
3. **Select only the target cells.** Work one column at a time, and select around the rows that must not change. Check the first cell, the last cell and the `COUNT` at the bottom right before each replacement. Rows hidden by the filter inside the selection were not changed.
4. **Replace, and compare the count.** Press **Ctrl+F** and use **Replace All**. The number replaced must equal the number expected. If it doesn't, undo and find out why before going on.
5. **Add text to the start of existing notes.** For each cell press **F2**, **Ctrl+Home**, type a short marker that appears nowhere else on the sheet (such as `qaq`) and a space, then press **Return**, which commits and moves down one visible row. Use a different marker for each group of rows that needs different wording. Then replace each marker with its full text. The earlier note stays after it.
6. **Compare with the before copy.** Turn the filter off, read the whole sheet again and list every cell that differs. Only the planned rows and columns should be there, and no markers should be left.
7. **Clean up and read back.** Save, delete your own filter, save again, reload and check the rows once more.

**The Replace box holds 250 characters.** Longer text is cut without a warning, so count it first. Put anything longer in the cell by hand.

**Links stored as plain URL text** can be changed this way (for example the folder part of a SharePoint address, where a space is `%20`). Open one or two afterwards, or report them as not yet opened.

Example: 40 rows move from `5 Sales` to `7 Archive`. Selecting `Folder` and `Library Path` for those rows and replacing `5 Sales` should report 80 matches, two per row.

Mistakes: replacing a folder name without selecting the column first, which also changed `SSD Path`; pasting a note over 250 characters, which cut off the end; and trusting the replacement count alone, since it doesn't show which cells changed.

## Mistakes to avoid

- Reporting browser edits as done without clicking Save.
- Writing a presenter into `Notes` because the contact column rejected the value.
- Outdenting many rows in one call.
- Clicking toolbar positions without checking which view the sheet is in.
- Changing fields in a row's Edit form without checking that its title names the right row.

## Editing a text cell in the browser

Use this when Claude has to change a cell through the browser because the connector isn't available, for example rewriting a row's `AI Instructions` in Grid view. Only change cells the request covers. Observed 2026-12-17 on the Sprint Plans template and live sheets.

1. **Get to the row.** Add `&rowId=<row ID>` to the sheet's lettered URL (the masked row ID, not the numeric one) and Smartsheet scrolls to the row and highlights it. Otherwise use Find (Ctrl+F).
2. **Get to the column.** Click the row's `Task` cell, then press the Right arrow once for each column to the target (count from the column order). A screenshot confirms the right cell is outlined before you type.
3. **Edit.** Press **F2** to open the editor, **Ctrl+A** to select the old text, type the whole new value, then press **Tab** to commit.
4. **Save.** Click the Save icon at the top left of the toolbar. It's dark while there are unsaved changes and turns grey once saved. Leaving or reloading the page before that throws the edit away.
5. **Read it back.** Reload the sheet and check the cell's value before reporting it as done.

Mistakes: typing into a selected cell without F2, or pressing Enter in the editor. Both times the cell kept its old value and nothing was saved, with no error shown.

### Several cells on one row: the row's Edit form

Use this instead of the steps above when one update touches several columns of a row, for example marking a step done (`Done`, `Status`, `Date Completed`, `Date Log`, `Notes / Blocker`). Observed 2026-12-17 on the Sprint Plans live sheet.

1. **Open the form.** Get to the row as in step 1 above, right-click its row number and choose **Edit...**. The form lists every column in sheet order, hidden ones included, with dropdowns and date pickers for those column types. Formula columns (such as `Project`) show as read-only.
2. **Change the fields.** Tick checkboxes and pick dropdown values with clicks (click the dropdown's arrow to open the list). Click into an empty text field or a date field and type; dates use `MM/DD/YY`. Don't add a line to a text cell that already has text (such as `Date Log` or `Notes / Blocker`) in the form: on 2026-12-17 a click in a filled `Date Log` field didn't place a cursor, and the typed line was lost without an error. Add those lines in the grid in step 5.
3. **Check before applying.** Take a screenshot (or zoom on the field) to confirm each value, then click **OK**.
4. **Save.** Save the sheet as in step 4 above.
5. **Add lines to filled text cells in the grid.** Select the cell as in step 2 above, press **F2**, then **Ctrl+End** to go to the end of the text, **Alt+Enter** for a new line, type the new line and press **Tab**. Check in a screenshot that the editor shows the old lines plus the new one before pressing Tab. Never select and retype the old text. Save again.
6. **Read back.** Reload the sheet and check every changed cell.

If the browser pane is narrow, the form can open partly off screen and clicks miss their fields. Widen the view first (in Claude's browser, a viewport of about 1100 × 1000 worked), and take a new screenshot after the form scrolls, because field positions move.

**Check the form's title before changing anything.** It names the row it opened (`Row 224: <Task>`), and the `Task` field shows that row's text. After the grid scrolls, the row-number column can sit one row off from the cells beside it, so right-clicking a number can open the row above or below. On 2026-12-17 a right-click next to a task opened its project header row instead. If the title or `Task` is wrong, click **Cancel**. To avoid it, click the row's `Task` cell first and check the row number that lights up. If it still opens the wrong row, skip the form and edit in the grid: from the `Task` cell, use the Right arrow to reach each column, press Space to tick a checkbox, and type a date with F2 as in steps 2 and 3 above.

**Dropdown cells in the grid** (such as `Status`): click the arrow at the right of the cell and click the value. Don't type the value after F2: it didn't change the cell. On a row near the bottom of the screen the list opens below the visible area, so scroll the page until the list shows, then take a new screenshot before clicking a value.

### Adding a new task row under a project

Use this when the connector isn't available and a new task has to be added to a project on the sprint plan, for example from [sprint intake](../../../.agents/skills/lumenis-sprint-intake/SKILL.md). The intake rules for what goes in each column still apply. Observed 2026-12-17 on the Sprint Plans live sheet, adding two tasks under two projects.

1. **Find the project's last child row.** New tasks go last under their Project row. Use Find (Ctrl+F) on the text of a task in that project and scroll to the end of the project's rows. Check in a screenshot that the next row down belongs to another project or section.
2. **Insert the row.** Right-click that row's number and choose **Insert Below**. The blank row lands at the same indent, as a child of the same project. Never insert below the Project row itself or below a different project's row.
3. **Fill it in with the Edit form.** Right-click the new row's number, choose **Edit...** and fill the fields as in the section above: `Task`, `Status`, `Owner`, `Due Date`, `Original Due Date` (same date), `Sprint` (type part of the date, such as `12.28`, and pick the match), `Row Type`, `Workstream` and a dated `Notes / Blocker` line. Leave `Project` and `Times Rescheduled` alone; they're formulas. Click **OK**.
4. **Save and read back.** Save the sheet, reload it and check the new row's values and its `Project` column, which shows whether it landed under the right parent.

One row per insert. To add several tasks, repeat the steps for each, saving after each one.

### Deleting a task row

Use this when the connector isn't available and someone has asked for a task to be deleted from the sprint plan. A deleted row can't be undone, so confirm with the person first which row it is and that it has no child rows. Offer to set its `Status` to `Dropped` instead, which keeps the row and its history. Observed 2026-12-17 on the Sprint Plans live sheet, deleting one task.

1. **Find the row.** Click any cell in the grid first: Ctrl+F opens Smartsheet's Find box only while the grid has focus. Search for the task's text. Find scrolls to the match but doesn't say which row it is, so read the row number from the page and check the rows above and below.
2. **Right-click the right row number.** After Find scrolls, rows move under the cursor. Take a fresh screenshot and check the row number and task text before you right-click. One misplaced click selects a neighboring task.
3. **Delete.** Choose **Delete** from the menu. The rows below move up and are renumbered, so check that only the one task is gone.
4. **Save and read back.** Save the sheet as in step 4 above, then reload. Check that the task text no longer appears anywhere and that the rows around it are unchanged.

One row at a time. For a whole finished project, use the archive step in [sprint cleanup](../../../.agents/skills/lumenis-sprint-cleanup/SKILL.md), which copies the rows to Archive before deleting them.

## Sources and open items

Source: Vision Marketing Events agenda and Master Budget work, September and October 2026; treatment lane format set by Kaelyn Gray on the 2027 Vision Expo and Vision Source Exchange agendas, December 2026. Sheet names, IDs and links stay in the internal work system. Copying a template without the connector: done once, for six trade shows on the Sprint Plans live sheet, 2026-12-28; not tried with the Accelerate or Webinar templates. Find & Replace, fill down and linked-cell edits: seen during one content update on 2026-12-28. Open: whether the other tips hold for the Accelerate and Sprint Plans workspaces has not been checked.
