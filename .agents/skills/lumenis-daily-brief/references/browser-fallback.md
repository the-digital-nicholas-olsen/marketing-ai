# Browser fallback for the daily brief snapshot

Use this only when the Smartsheet connector isn't available to the person's Claude (for example while their company is still approving it) and they want their own copy of the brief page refreshed. It produces the same four read files the [refresh steps](../SKILL.md#team-brief-page) expect, so the rest of the procedure doesn't change.

Added 2026-12-17 from a live run on Kaelyn's copy of the brief. Draft: review required.

## What it gives and what it doesn't

- **Gives:** a full, unsampled snapshot of the live sprint plan baked into the page, the same as a connector read.
- **Doesn't give:** live refresh, tick boxes, the Status menu, Add note or the "Add to the plan" box. Those run through the viewer's Smartsheet connector inside the page. Say so when handing over the link, and offer to rebuild the snapshot on request.
- **Read only.** Nothing is written to Smartsheet. Don't use this route to change rows.

## Steps

1. **Open the sheet in a browser Claude can drive** (the Claude desktop app's built-in browser, or Claude in Chrome). The person signs in themselves; Claude never types their password.
   - Open it from **Browse → Workspaces → the sprint plan workspace → the live sheet**. A URL built from the numeric sheet ID (`/sheets/<number>`) opens a "You need access" page; the web app uses a different, lettered sheet ID in its URLs. Note that lettered link: it's the `--sheet-url` for the build.
2. **Wait for the grid to load**, then read every row the page loaded. The grid only draws the rows on screen, so don't scrape the visible text. Run the snippet below in the page (Claude's page-inspection tool). It reads the sheet data the page already holds and returns the four reads as connector-shaped JSON.
3. **Check the read is complete.** The snippet returns `complete` (every row's data is loaded and no filter is hiding rows) and `loaded` (rows with data). If `complete` is false, clear any filter, reload the sheet and run it again. If you can see the sheet's own row count (for example `gridRowCount` in the sheet-load response), it should equal `loaded`. Never build from a partial read, for the same reason the skill refuses a sampled one.
4. **Save the four parts** as `window.json`, `undated.json`, `waiting.json` and `notes.json`, then follow refresh steps 2–4 in the [skill](../SKILL.md) (build, then republish to the person's existing copy).

## Snippet

Set `TODAY` to today's date in the team's time zone. It applies the same filters as the four reads in the skill.

```js
(() => {
  const TODAY = "YYYY-MM-DD";                       // team time zone
  const addDays = (d, n) => { const x = new Date(d + "T12:00:00Z"); x.setUTCDate(x.getUTCDate() + n); return x.toISOString().slice(0, 10); };
  const CUTOFF = addDays(TODAY, 14);
  const tables = Object.values(jsdSchema.tableSet).filter(Boolean);
  const table = n => tables.find(t => t.tableName === n);
  const recs = t => Object.values(t.recordSet).map(r => Object.fromEntries(t.columnSet.map(c => [c.columnName, r.dataSet_currentValue[c.columnIndex]])));
  const colName = Object.fromEntries(recs(table("gridColumnDef")).map(c => [c.columnDefID, c.displayName]));
  const byRow = {};
  for (const d of recs(table("gridData"))) {
    const n = colName[d.columnDefID]; if (!n) continue;
    let v = d.dataType === 3 && d.dataNumeric != null ? new Date(d.dataNumeric).toISOString().slice(0, 10)   // dates
          : d.dataType === 1 ? !!d.dataNumeric                                                             // checkboxes
          : d.dataString != null ? d.dataString : d.dataNumeric;
    if (typeof v === "string" && v.startsWith("[")) { try { v = JSON.parse(v).join(", "); } catch (e) {} } // multi-select owners
    (byRow[d.gridRowID] = byRow[d.gridRowID] || {})[n] = v;
  }
  const gridRows = recs(table("gridRow"));
  const rows = gridRows.filter(r => byRow[r.gridRowID]).map(r => ({ id: String(r.gridRowID), v: byRow[r.gridRowID] }));
  const open = v => v.Status !== "Complete" && v.Status !== "Dropped";
  const read = (list, cols) => ({ metadata: { isSampled: false }, availableColumns: cols.map((title, index) => ({ index, title })),
    rows: list.map(r => ({ rowId: r.id, cells: cols.map((t, i) => ({ columnIndex: i, value: r.v[t] })).filter(c => c.value !== undefined && c.value !== null && c.value !== "") })) });
  return {
    loaded: rows.length,                                           // rows with data
    complete: gridRows.every(r => r.isDataLoaded) && !gridRows.some(r => r.isFilteredOut),
    window: read(rows.filter(r => open(r.v) && /^(Task|Subtask)$/.test(r.v["Row Type"]) && r.v["Due Date"] && r.v["Due Date"] <= CUTOFF),
      ["Task", "Step", "Status", "Owner", "Due Date", "Row Type", "Project", "AI Mode", "Agent (GitHub)", "Depends On"]),
    undated: read(rows.filter(r => open(r.v) && /^(Task|Subtask)$/.test(r.v["Row Type"]) && !r.v["Due Date"]),
      ["Task", "Step", "Status", "Owner", "Due Date", "Row Type", "Project", "AI Mode", "Agent (GitHub)", "Depends On"]),
    waiting: read(rows.filter(r => r.v.Status === "Blocked" || r.v.Status === "Waiting on Someone"),
      ["Task", "Step", "Status", "Owner", "Due Date", "Project", "Notes / Blocker"]),
    notes: read(rows.filter(r => open(r.v) && r.v["Notes / Blocker"]), ["Task", "Notes / Blocker"]),
  };
})()
```

The result is large (well over 100 KB on a busy plan). If the tool saves it to a file instead of returning it, split that file into the four JSON files with a short script rather than copying it by hand.

## If it doesn't work

- **`jsdSchema` is undefined, or a table is missing:** Smartsheet has changed its web app. Stop and say the browser fallback no longer works; don't scrape the visible grid instead (it only holds the rows on screen and silently drops the rest).
- **`complete` is false, or `loaded` doesn't match the sheet's row count:** clear filters, reload and rerun; if it still fails, stop.
- **No Python on the computer:** `build_brief.py` needs Python 3. Install it, or ask the maintainer; don't hand-edit the snapshot into the page.

## Mistakes to avoid

- Telling the person the page is live. A browser-built page is a snapshot until the connector is connected.
- Using the numeric sheet ID in a browser URL.
- Changing Smartsheet rows from the browser as part of a refresh.
