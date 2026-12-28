---
name: lumenis-accelerate-results-summary
description: After an Accelerate, verify what was sold and who attended, then build the results summary (Aesthetics, Vision and combined pages plus an appendix listing every deal and how it was counted) with leadership-reported versus attended sales, pipeline conversion, lift, ASP and products. Checks every deal against live Salesforce, sweeps every registered account for Won deals nobody reported, cross-checks rep or leadership claims, notes rep-reported attendance on the attendance sheet and drafts the reply to whoever sent the claims. Use about a week after the show and again whenever someone sends updated results. Reads Salesforce; writes only notes and rep-reported rows on the attendance Smartsheet.
---

# Accelerate results summary

Owner: Nicholas (marketing operations), for marketing leadership. Builds on EJ's one-week results report format.
Status: draft procedure, written 2026-12-14 from the Q4 Miami results audit (three rounds: the one-week report, a rep update email, and an account-level sweep). Review required.

A week after the show, leadership wants one number per division and to know how much of it came from people who actually came. The numbers arrive from several places that disagree: the sales floor tracker, the show's Salesforce campaigns, emails from reps or division marketing, and the check-in list. This agent treats **live Salesforce as the only source for deals and amounts** and **the check-in list as the source for attendance**, and says plainly where a claim doesn't match.

## Start by asking which event

If the request doesn't name the show, ask: **"Which Accelerate are the results for? (city and quarter)"**. One run covers one show.

## Inputs

- **Salesforce:** Claude in Chrome with the user's Lightning session. Read only. Read [Salesforce reading](../lumenis-accelerate-pipeline-sync/references/salesforce-reading.md) first; the account sweep and field history sections are required for this agent.
- **Smartsheet** (the show's folder): AES and VIS Rep Approval, Flight Registration, Non-Flight Registration, and the final attendance sheet built from the OneTap export.
- **The show's two Salesforce campaigns** (AES and VIS). Ask for the names or IDs if they aren't in the show's Key Info.
- **The sales floor tracker** (spreadsheet from the RSM or sales director), if there is one.
- **Pipeline and expected value going into the show**, from the last [VP update](../lumenis-accelerate-vp-update/SKILL.md). If it can't be found, use the figures in the report being checked and say they weren't verified.
- **Anything being checked:** a previous results report, an email from a rep or division marketing, a leadership list. Treat every figure in it as a claim to verify, not a source.
- **A comparison show** (optional): capital Won deals and amounts per division for the previous Accelerate.

## Procedure

### 1. Build the candidate deal list from every source

Collect every opportunity anyone connects to the show, then de-duplicate by opportunity ID:

1. Every opportunity linked on the floor tracker.
2. Every Won opportunity on either show campaign (campaign rollup fields give the count and total; use them as a check, not a list).
3. Every deal named in a report or email being checked, found by link or by lookup search.
4. **The account-level sweep (required, never skip it).** For every practice on the rep approval sheets, the registration sheets and the attendance sheet, find the Salesforce account and list its opportunities ([account sweep](../lumenis-accelerate-pipeline-sync/references/salesforce-reading.md#account-level-sweep)). Keep any opportunity that is Won with a close date from show day through today, or open at stage 5 or 6. For names the account lookup can't match, fall back to opportunity lookup search.

The sweep is what catches the deals the other three miss: a rep who opens a **new opportunity at the show** instead of advancing the one on the rep sheet, a deal never put on the tracker, or a deal on the wrong campaign or none. Each of those happened at Q4 Miami.

### 2. Verify each deal in Salesforce

Read each candidate's Stage, Amount, Close Date, Account, CampaignId, record type and product (name). Then:

- **Counts:** Stage is `Won` and Close Date is on or after show day. Report deals that closed before the show separately; they aren't show deals.
- **Amount:** always the Salesforce amount. The tracker and emails often carry list price, a rounded figure or a "net" figure; note the difference, don't use it.
- **Superseded deals:** if the linked opportunity is Abandon or still open, check the account for a newer Won opportunity (different product or a new record). Count the Won one.
- **Wrong name matches:** a lookup can return a different practice with a similar name (another state, another division). Confirm the account against the attendee's company and state before counting.
- **Division:** by product (Aesthetics devices versus Vision devices), not by which campaign the deal sits on.
- **Service contracts:** service-contract record types count as service, on their own line.
- **When did it go Won:** if a deal might have been missed by an earlier report, read its field history and note the date it changed to Won.
- **Still open:** list deals someone said would close (stage and amount from Salesforce) but don't count them.

### 3. Decide attendance for each deal's account

- **Checked in:** anyone from the account is on the check-in list. Match by email, then company (allow legal names, sister practices and spelling variants), and list each match you made.
- **Rep-reported:** the rep says the customer was there but nobody from the account checked in. Check the flight and non-flight registration sheets and when the account was added to the rep approval sheet (cell history), and tell the user what you find. **Whether to count rep-reported deals as attended is the user's decision.** Ask once; the report labels them either way.
- **Not attended:** neither.

Also check the check-in list itself: if a show day has no check-ins at all, the desk may not have run that day, and a claim about that day can't be verified either way.

### 4. Update the attendance sheet

Only on the final attendance Smartsheet, and only with the user's go-ahead for this run:

- Never change a OneTap value (Checked In, Check-in Date).
- Add a dated note to an existing row when a rep reports something the export doesn't show (for example "attended but not checked in properly"), with the Salesforce stage and amount.
- Add a row for a rep-reported attendee who isn't on the sheet: Checked In `No`, Attendee Type `Rep-reported (not in OneTap)`, a note naming who reported it and when, and the Salesforce result. If the name comes from the Salesforce contact rather than the rep, say so in the note.
- Fill an obviously missing company on a walk-in row only when the person clearly matches another row.

Read each change back.

### 5. Count attendance

People and accounts per division: prospect registered (filled in a form), rep registered only (on the rep sheet, no form), total, checked in and percentage. Leave out cancellations and HubSpot-form-only sign-ups. Normalize practice names before counting accounts so spelling variants don't double-count.

### 6. Build the report

Write the show file (format below) in the show's project folder, never in this repository. Then:

```
python3 scripts/build-accelerate-results-summary.py <show>-results.json <show>-results.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --print-to-pdf=<show>-results.pdf <show>-results.html
```

On Windows use `msedge --headless --print-to-pdf=...`. The script prints each division's leadership and attended totals; compare them with your own count from step 2.

**The PDF must be exactly four pages:** Aesthetics, Vision, combined, and the deal appendix. Count `/Type /Page` objects in the file. If it runs over, shorten the division notes, takeaways, footnote or the appendix `note` text; don't shrink the type.

Look at each page before sending it: KPI blocks, the products table, on page 3 the leadership-versus-attended table, comparison and takeaways, and on page 4 that every counted deal is listed with its checks.

**The appendix** lists every counted deal by division: account, rep, product, close date, Salesforce amount, a ✓ for leadership reported, a ✓ for attended (✓* when only the rep reports attendance) and how it was counted (where it was found, then the attendance basis). Division totals at the bottom must equal pages 1 and 2. Use `appendix_note` to list deals that were claimed but not counted (still open, closed before the show), with their Salesforce stage and amount, so a reader can see what was left out and why.

### 7. Report back and draft the reply

Give the user the PDF and the show file (keep the show file next to the PDF so the next update starts from it) and, in a short table, each place a claim and Salesforce differ (claim, Salesforce, what the report uses and why). Then list:

- Deals found only by the sweep.
- Campaign gaps (a Won deal on no show campaign or on the other division's campaign). The fix is in [tradeshow deal attribution](../lumenis-tradeshow-deal-attribution/SKILL.md); this agent doesn't change Salesforce.
- What wasn't verified (for example, pipeline figures with no source).

If the run started from someone's email, draft a reply in the user's voice: Salesforce figures for each deal they named, which are counted, which are still open (with stage), and the campaign fixes to ask the reps for. Leave out anything the user tells you to leave out (for example, questioning a rep's attendance claim). Drafting doesn't authorize sending.

## Definitions

| Term | Meaning |
|---|---|
| Leadership reported | Every Won show deal, including buyers who didn't attend |
| Attended | Won deals from accounts that checked in, plus rep-reported accounts when the user accepts them (footnoted) |
| Pipeline conversion | Sales ÷ open pipeline (stages 1-6) going into the show |
| Lift vs. expected value | Sales ÷ expected value − 1 |
| Incremental value | Sales − expected value |
| ASP | Sales ÷ number of purchases |

## Show file

An invented example: [references/results-example.json](references/results-example.json).

- `deals`: one entry per Won opportunity. `division` is `Aesthetics` or `Vision`; `kind` is `capital` or `service`; `amount` is a number (Salesforce amount); `attended` is `checked-in`, `rep-reported` or `no`; `product` is the products-table line the deal belongs to (deals with the same text are grouped).
- Appendix fields on each deal: `rep`, `product_detail` (the specific product, if different from `product`), `close_date` (for example `Dec 8`), `found_in` (list: `Tracker`, `AES campaign`, `VIS campaign (wrong division)`, `Rep email`, `Account sweep only`, `no campaign`...) and `note` (the attendance basis, for example `Checked in Dec 5 (4 people)`; defaults to checked in / rep-reported / did not check in).
- `appendix_note`: deals claimed but not counted, with Salesforce stage and amount.
- `pipeline`: open pipeline and expected value per division; `pipeline_source` names where they came from.
- `attendance`: per division, `people` and `accounts`, each with `prospect`, `rep_only` and `checked_in`.
- `attendance_note`, `division_notes`, `footnote`: plain text. `division_notes` carries the Salesforce-versus-claim corrections for that division.
- `takeaways`: short sentences; may use `<b>` for the lead-in.
- `comparison` (optional): the previous show's name, a window note and capital deals and amounts per division.

## Mistakes to avoid

- Trusting the tracker or an email for amounts. Use Salesforce, every time.
- Treating "no more deals on the campaign" as "no more deals". Campaign attribution is often missing or wrong; the sweep decides.
- Checking only the opportunity linked on the rep sheet. A Won deal can be a newer opportunity on the same account.
- Counting a deal that closed before the show, or a similar-named practice in another state.
- Overwriting check-in data to match a rep's account. Notes and labeled rows only.

## Boundaries

- Salesforce is read-only. Campaign fixes go to the reps or the Salesforce admin.
- The show file, PDF, attendance data and reply draft contain practice names and deal values. They stay in the project folder or the conversation, never in this repository or a public pull request.
- Don't send the report or the reply; the user does.
