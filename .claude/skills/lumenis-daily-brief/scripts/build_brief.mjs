#!/usr/bin/env node
/*
Bake a Smartsheet snapshot into the team daily brief page (Node version of
build_brief.py, for computers without Python). Same options, checks and page;
if you change one script, change the other.

Usage:
  node build_brief.mjs --rows window.json --undated undated.json \
      --blockers waiting.json [--notes notes.json] --sheet-id 123 \
      [--sheet-url https://app.smartsheet.com/sheets/...] --out brief.html

The JSON files are the raw results of the reads described in SKILL.md. --undated is
required because the window read leaves out steps with no due date.
*/
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const TEMPLATE = fileURLToPath(new URL("../assets/team-brief.html", import.meta.url));
const MARK_START = "/*SNAPSHOT*/", MARK_END = "/*END*/";

function fail(message) {
  console.error(message);
  process.exit(1);
}

function flatten(path) {
  const result = JSON.parse(readFileSync(path, "utf8").replace(/^\uFEFF/, ""));
  const cols = new Map((result.availableColumns ?? []).map((c) => [c.index, c.title]));
  const rows = (result.rows ?? []).map((row) => ({
    id: String(row.rowId),
    v: Object.fromEntries((row.cells ?? []).filter((c) => cols.has(c.columnIndex)).map((c) => [cols.get(c.columnIndex), c.value ?? null])),
  }));
  return { rows, sampled: Boolean(result.metadata?.isSampled) };
}

const options = Object.fromEntries(["rows", "undated", "blockers", "notes", "sheet-id", "sheet-url", "out"].map((name) => [name, { type: "string" }]));
let args;
try {
  args = parseArgs({ options }).values;
} catch (error) {
  fail(error.message);
}
const missing = ["rows", "undated", "blockers", "sheet-id", "out"].filter((name) => !args[name]);
if (missing.length) fail(`Missing required: ${missing.map((name) => `--${name}`).join(", ")}`);

const window = flatten(args.rows);
const undated = flatten(args.undated);
const seen = new Set(window.rows.map((r) => r.id));
window.rows.push(...undated.rows.filter((r) => !seen.has(r.id)));
const blockers = flatten(args.blockers);
const notes = args.notes ? flatten(args.notes) : { rows: [], sampled: false };
if (window.sampled || undated.sampled || blockers.sampled) {
  fail("A read came back sampled. Narrow it (fewer columns or a shorter window) and rerun; a partial brief hides work.");
}
if (notes.sampled) {
  console.log("Note: the notes read came back sampled, so some notes are missing from the snapshot (live view still loads them).");
}

const generatedAt = new Date().toISOString().replace(/\.\d+Z$/, "+00:00");
const data = JSON.stringify({ generatedAt, rows: window.rows, blockers: blockers.rows, notes: notes.rows }).replaceAll("</", "<\\/");

let html = readFileSync(TEMPLATE, "utf8");
const start = html.indexOf(MARK_START);
const end = html.indexOf(MARK_END, start);
if (start < 0 || end < 0) fail("The page template has no snapshot markers; pull the latest repo and rerun.");
html = html.slice(0, start) + data + html.slice(end + MARK_END.length);
html = html.replaceAll("__SHEET_ID__", () => args["sheet-id"]).replaceAll("__SHEET_URL__", () => args["sheet-url"] ?? "");
writeFileSync(args.out, html);
console.log(`Wrote ${args.out}: ${window.rows.length} steps in the window or undated, ${blockers.rows.length} waiting or blocked.`);
