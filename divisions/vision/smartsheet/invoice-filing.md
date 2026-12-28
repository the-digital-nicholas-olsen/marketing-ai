# Invoice filing

- Division: US Vision Marketing only. Do not apply this procedure to Aesthetics or Hospital.
- Scope: one process for every Vision invoice: trade show vendor invoices, KOL and luminary honoraria (trade show, Accelerate or webinar) and Accelerate invoices. File it, log it on the event's Master Budget, and update actuals through to the Vision budget tracker.
- Systems: the Vision shared work folder, and Smartsheet in the Vision Marketing Events workspace (trade shows) or the Accelerate Marketing Events workspace (Accelerates). Sheet links, IDs and folder links remain in the internal work system.
- Subject owner: Kaelyn Gray; payment handled by Derek; maintainer: @the-digital-nicholas-olsen.
- Status: draft for review.
- Source and review: Kaelyn Gray's working procedure, submitted 2026-10-30, merged with the KOL invoice draft of 2026-10-27 on 2026-11-20 so trade show, KOL and Accelerate invoices follow the same steps. Accelerate Master Budget columns observed 2026-11-20; Accelerate Invoices folders and Notes links updated from filing three Accelerates on 2026-12-11. Combined, separate and replaced honorarium/T&E invoice handling added 2026-12-16 at the subject owner's request, from completed Accelerate KOL invoices of both kinds (one combined invoice, and one reissued as separate honorarium and T&E invoices). No finance email and the ask-before-closing rule for the KOL invoice task added 2026-12-17 at the subject owner's request; the sprint plan templates (Webinar P11, Accelerate P4, Tradeshow Tier 1 to 3 P9) were updated to match. Revalidate folder, sheet and column names before operational use.

## Use this when

Use when asked to file or "upload" an invoice or refund and update its budget. Mere receipt of an invoice is not authority to alter budgets; an audit request returns a proposed change set. Within authorized filing scope, complete the connected steps without asking again.

## Required inputs

- The invoice (or refund).
- For a KOL honorarium: the approved honorarium amount and the PR and PO numbers, from the event's Master Budget or the campaign's Smartsheet rows.

## Rules

1. **If the event or folder is unclear, stop and ask.** Don't guess.
2. **Never overwrite an existing file.**
3. **The PR tracking sheets are view only.** Don't change them, even to fix a mistake. Report the problem instead.
4. **Don't copy invoice details into this repository.** Invoices, amounts, payee details, PR and PO numbers stay in Smartsheet and the shared work folder.
5. **No finance email.** KOLs send their invoice to Kaelyn with Derek on CC, and Derek sends it to finance. Don't draft a finance email, and never mark a payment submitted.

## 1. Work out the event and its type

Read the invoice and find which event it belongs to, and which type that event is. The type decides only where the budget lives (step 5); every other step is the same.

| Event type | Master Budget |
|---|---|
| Trade show | **Vision Marketing Events > <Year> Trade Shows > <Month number> <Show> > Master Budget** |
| Accelerate | **Accelerate Marketing Events > <Year> Accelerates > <Month number> <City> > Master Budget** |
| Webinar | The budget line item for the KOL payment on the campaign's Smartsheet rows |

## 2. Check KOL invoices against the records

For a KOL or luminary honorarium, at any event type, check before filing:

| Check | Pass when |
|---|---|
| Payee | Matches the vendor on the purchase requisition (the KOL, or their practice) |
| Amount | Doesn't exceed the approved honorarium (plus T&E, where the PR covers both) on the requisition and PO. A lower amount is fine; mention it in the report back. |
| PO number | Not required on the invoice. If one is there, it matches the PO on the budget line. |
| Description | Names the event and date |
| Payment details | Present (remittance address or the details finance needs) |

A failed check stops filing (subject owner's rules, 2026-12-11: a missing PO or a lower amount is not a failure): draft a short reply to the KOL asking for a corrected invoice, for Kaelyn to send.

For any invoice, check existing files and budget records for the same vendor, invoice number, date and amount; report duplicates or corrections without counting them twice. Confirm the invoice doesn't exceed the approved PR/PO and remaining authorized amount, or hold the affected financial update for review.

## 3. Convert Word documents to PDF

If the invoice is a `.doc` or `.docx`, convert it to PDF and inspect the rendered PDF. Once the PDF checks out, delete the Word file from the Invoices folder, so only the PDF is filed and linked (subject owner's rule, 2026-11-20). If the PDF doesn't render correctly, keep the Word file and ask. On Windows, Word's `ExportAsFixedFormat` with format 17 does the conversion; it also converts an image invoice opened in Word. Existing invoices outside the request remain unchanged.

## 4. Save it to the event's Invoices folder

Copy the PDF to the event's **Invoices** folder in the shared work folder (for trade shows, **Campaigns > <Show> <Year> > Invoices**; for Accelerates, **<Year>/Campaigns > Accelerate <Year> > <Accelerate folder> > Invoices**; for webinars, the project folder's `Invoices/`). If the event's folder has no Invoices folder yet, create one named `Invoices` inside it without asking, for every event type (subject owner's rule: Accelerates 2026-12-11, all events 2026-12-17). If the event's own folder can't be found, ask where it goes.

Accelerate folder names are not uniform: some are `Accelerate - Q<n> <City> - <Year>`, others `Q<n> <City>`. Use the folder that already exists for that Accelerate; don't create a second one. For an Accelerate, `<EVENT>` in the file name is `Accelerate <City>`.

KOL and luminary invoices, at every event type, are named `YYYY.MM.DD - <Name> Luminary Invoice <EVENT>.pdf`, using the invoice date. Add `-2` before `.pdf` for a corrected invoice. Other invoices copy the style of the files already in the folder, for example `<Line Item> - <invoice number>.pdf` for vendor installments, or `<Line Item> Receipt.pdf` for a card payment receipt.

**KOL honorarium and T&E (travel and expenses).** A KOL PR usually covers both, and the Master Budget lists them as two lines (Honorarium and T&E). KOLs bill them either way, and both are fine:

- **One combined invoice** (one file for honorarium and T&E together): file it once, under the standard name above, and link that one file in the Notes of both the Honorarium line and the T&E line. Split the amount between the two lines in step 5 using the invoice's own line items if it breaks them out. If it shows one total, give the Honorarium line its budgeted amount and the T&E line the rest. If the total is below the honorarium budget, or the split is otherwise unclear, ask instead of guessing.
- **Separate invoices** (one for the honorarium, one for T&E): file both. The honorarium invoice takes the standard name; name the T&E invoice `YYYY.MM.DD - <Name> Luminary T&E Invoice <EVENT>.pdf`. Link each file only on the line it pays for, and enter each invoice's total as that line's actual.

Either way, the PR's actual on the tracker (step 7) is the total of everything invoiced under it, and the combined total must not exceed the PR. If only one of the two has arrived so far (for example the honorarium invoice, with T&E still to come), file and link what's there, leave the other line as it is, and say in the report back that it's outstanding.

**Replaced invoices.** A KOL sometimes reissues an invoice that's already filed, for example replacing one combined invoice with separate honorarium and T&E invoices, or the reverse. Then:

- Name a corrected invoice with `-2` before `.pdf`, as above; a separate T&E invoice takes the T&E name.
- Re-link Notes on the Honorarium and T&E lines to the new file or files, following the combined or separate rule above.
- Once the new files are saved and linked, remove the invoice they replace from the Invoices folder (send it to the Recycle Bin, so it can be restored), so only current invoices are filed (subject owner's rule, 2026-12-16). Remove only the file that is actually superseded; if it's unclear which file a new invoice replaces, ask.
- The replacement amounts replace the old ones in steps 5 and 7. A reissued invoice is not an additional cost, so don't add it on top of the superseded amount.
- Make sure Derek knows which invoice the new ones replace, so the old one isn't paid too: say so in the report back, so Kaelyn can tell him if he wasn't on CC.

**Year folders differ.** In the shared Vision library, 2026 campaigns sit under `<Year>/Campaigns/`, but 2027 campaigns sit under `2027/2027 Campaigns/<Show> 2027/`. A `2027/Campaigns` folder also exists but is empty; don't file there. Check the current folder name before saving, because show folders get renamed (which also breaks existing links; re-point them when that happens).

If the year's library isn't synced to the computer, stage the renamed PDF locally and ask the person to drag it into the SharePoint folder, then continue once it's there.

## 5. Log it on the Master Budget

Find the existing matching line item on the budget from step 1. If multiple lines could match or none does, hold the budget writes and ask; do not add a line or choose the first match.

**Trade shows and webinars:**

| Column | Enter |
|---|---|
| **Notes** | The file name as text, hyperlinked to the file in SharePoint. The link must point to the PDF. If Notes says "Invoice Requested", replace that placeholder with the link; preserve other notes and earlier invoice links. Before linking, confirm the file exists at that URL. URL-encode spaces and `#` (`%23`). When two or more files back one line, link the Invoices folder instead. |
| **Actual Cost** | Reconciled cumulative invoiced cost for this line, including prior distinct invoices and credits once. Do not overwrite prior actuals with the latest invoice alone. Flag ambiguous allocations. Vendors such as exhibition organizers bill in installments (downpayment, deposit, remainder), so a repeat amount is usually the next scheduled installment, not a duplicate: check the budget's installment lines first. A card payment's convenience fee is part of the actual cost. |

**Show services paid by card** (trade shows). Venue or contractor orders such as electrical are often paid by card and have no PR of their own. Treat them as part of the show's general operations PO, the one on the Show Services / Material Handling line, and keep each one itemized on its own line so the budget shows what was paid for it (subject owner's rule, 2026-12-17):

1. On the matching line (for example **Electricity**), enter the receipt total, tax and fees included, as both **Projected Cost** and **Actual Cost**, link the receipt in **Notes**, and put that PO in **PR/PO**.
2. Lower the **Projected Cost** of the Material Handling line on the same PO by the same amount, so what's left on the PO stays visible and the projected total doesn't change.
3. In step 7, count the amount as actual on the tracker PR row for that PO (the show's Show Services PR) as well as on the Budget Line row.

If it's unclear which PO covers show services, or Material Handling's projected cost is less than the charge, hold the budget writes and ask.

**Accelerates:** most Accelerate Master Budgets have Line Item, Rate, PR/PO Number and Notes, and none seen so far has an Actual Cost column. Some also have Budget and Actual columns; leave them as they are. Columns vary: the 2027 Charlotte Accelerate's budget has no PR/PO Number or Rate column (see [No PR/PO column](purchase-requisition-form.md#right-after-you-submit)). If the budget has no Rate column, link the invoice in Notes, leave Budget and Actual alone, and ask Kaelyn where the invoiced amount goes. In **Notes**, put the file name hyperlinked to the PDF in SharePoint. Link combined or separate honorarium and T&E invoices as step 4 describes; a line with nothing invoiced (for example a $0 T&E) keeps its Notes. A Smartsheet cell holds one hyperlink over its whole text, so the link text replaces what Notes held, including the division tag (for example "Vision"). The division is kept in the **Line Item** instead: every Vision line on an Accelerate Master Budget starts with `VIS: `, for example `VIS: Dr. Example, OD - Honorarium` (subject owner's decision, 2026-12-11, applied to all Vision lines on the Miami, Scottsdale and Nashville budgets). If an invoiced Vision line doesn't have the prefix yet, add it. Lines shared with another division (for example "Vis + Aes") and other divisions' lines keep their names. When the invoice arrives, enter the invoiced amount in **Rate** on each invoiced line (honorarium and T&E split as in step 4), so the Grand Total reflects actuals (subject owner's decision, 2026-12-11). If Rate already holds that amount, leave it. Leave PR/PO Number as it is, and don't add columns. If the invoiced amount differs from the budgeted amount, say so in the report back. Then check that the Grand Total's Rate formula range covers the line (the same check as step 6).

**Accelerate actuals come from Vision's own PRs, not the Master Budget total.** Aesthetics and Vision split an Accelerate's costs with separate PRs on separate cost centers; they never share a PR or PO. The Master Budget Grand Total covers both divisions, so don't copy it to the tracker. Instead, set the tracker's Budget Line `_Master Budget Actual` to the sum of the Actuals on that Budget Line's Vision PR rows: each KOL PR's invoiced amount (its `_Master Budget Actual`), plus the invoiced or paid amount of every other Vision PR, such as AV, hotel or spend PRs (subject owner's rule, 2026-12-11). This applies to every fiscal year's tracker (FY26 and FY27).

When the Budget Line's `_Master Budget Actual` is blank, the tracker already sums the Budget Line's invoiced or paid Vision PRs. Leave it blank while that sum is right, including when an Accelerate has no Vision PRs yet (as with the FY27 Accelerates on 2026-12-11), so it keeps updating as PRs are added and invoiced. Type the Vision PR total only when a PR row carries an invoiced actual that its PR Status doesn't count yet (for example a KOL invoice received while the PR is still pending approval). A typed total doesn't update on its own: recalculate it whenever a PR row's actual or status changes, and clear it once the formula's sum matches again.

## 6. Check the total updated (trade shows)

The Actual Cost on the **Estimated Total** row (titled `Total` on some Master Budgets) is a formula over a fixed range of rows, such as `=SUM([Actual Cost]1:[Actual Cost]8)`. A line item below that range isn't counted. If the row falls outside the range, hold the affected tracker sync and ask the subject owner before widening it; do not copy an incomplete total to the dashboard.

## 7. Sync the Vision budget tracker

The budget dashboard reads from the tracker's **`_Master Budget Actual`** column, which is typed in rather than calculated. It's a hidden column; to edit it in the browser, see [Smartsheet working tips](smartsheet-working-tips.md). Update it in the same task:

- **Budget Line row** (trade shows; for Accelerates, use the Vision PR rule in step 5): the show's Estimated Total Actual Cost from the Master Budget. Find the row by Budget Line, not by name, because Budget Item is a formula.
- **PR rows** (every event type): the invoiced actual for the line items with that PO number. Use a confirmed actual-cost allocation across POs; do not charge the full invoice to each PR. A shared PO across events must retain other events' allocations rather than being overwritten by this event. Flag an unconfirmed split and hold the affected tracker write.

Read back each changed cell. Then confirm the tracker's Actuals column and the dashboard reports recalculated. Use existing confirmed Budget Line and PR rows only. If a row is missing, propose it and obtain the budget owner's authorization; never invent a budget line or change formulas to force a match.

### Events with no Master Budget

Some events, such as a users meeting or a webinar, have no Master Budget. Don't create one (subject owner's instruction, 2026-12-11; confirmed 2026-12-17). File the invoice (steps 1 to 4), skip steps 5 and 6, and then update the tracker:

- **PR row:** set `_Master Budget Actual` to the invoiced amount for that PR, so the row's Actuals shows it. This is how Accelerate KOL invoices are already recorded on the tracker.
- **Budget Line row:** while `_Master Budget Actual` is blank, the line's Actuals adds up its PR rows whose PR Status says the invoice was received or paid. Leave it blank while that sum is right. When a KOL invoice arrives before the PR Status snapshot shows it as received (for example the PR row still says "PO Created, Pending Invoice"), type the line's total into `_Master Budget Actual` instead: the invoiced actuals of all the line's PR rows, counted once (subject owner's rule, 2026-12-17). This is the same rule as for Accelerate Budget Lines. Don't change PR Status from the invoice to make the line update sooner.
- **Clearing the typed total:** a typed total doesn't update on its own. Recalculate it whenever a PR row on that line changes, and clear it once the PR Status refresh counts the invoice and the formula's sum matches again.

In the report back, give the typed total and say it should be cleared after the next PR status refresh.

## 8. Hand-off and the KOL invoice task (every event type)

This applies the same way to trade shows, Accelerates, webinars and every other event (subject owner's rule, 2026-12-17).

- **Derek takes it from here.** KOLs send their invoice to Kaelyn with Derek on CC; if he isn't, Kaelyn forwards it to him. Derek sends it to finance and raises any problem with the invoice. Once the invoice is filed, logged on the budget and synced to the tracker, Kaelyn's part is complete: no finance email, and no follow-up on payment. If a corrected invoice is needed, it comes back through Kaelyn (still on CC) or Derek, and is filed as a new invoice.
- **Ask before closing the task.** When every KOL invoice expected for the event is filed and logged, ask Kaelyn whether to mark the event's "KOL invoice(s) are filed" task Complete on the sprint plan (for webinars, P11). Mark it only on her yes. While invoices are still outstanding, leave the task open and list who hasn't invoiced in Notes / Blocker.
- **Webinars:** also put the file link in the task's Deliverable Link.

## 9. Report back

Say which event the invoice went to, the file name and folder, the line item updated, the new totals and tracker actuals, and which expected KOL invoices are still outstanding. Mention anything that didn't update. When none are outstanding, end with the question from step 8.

## Preferred example (fictional)

An invoice from Dr. Example, dated 2027-02-14, arrives for the Example Eye Expo as a Word document. Payee, amount and PO match the requisition. It's converted to PDF and saved as `2027.02.14 - Example Luminary Invoice EEE.pdf` in the show's Invoices folder. The Dr. Example line on the Master Budget says "Invoice Requested", so Notes is replaced with the linked file name and Actual Cost is set to the invoice total. The Estimated Total updates, the same figures go on the tracker's Budget Line row and PR row. Dr. Example was the show's only KOL, so Kaelyn is asked whether to mark the show's "KOL invoice(s) are filed" task Complete. No email goes to finance: Derek was on CC of the invoice.

Had Dr. Example spoken at the Example City Accelerate instead, the same file would go to that Accelerate's Invoices folder and be linked in the Notes of the Dr. Example Honorarium and T&E lines on its Master Budget in Accelerate Marketing Events, and those lines renamed `VIS: Dr. Example, OD - Honorarium` and `VIS: Dr. Example, OD - T&E`.

## Avoid

- Filing an invoice under a guessed event.
- Filing a KOL invoice whose amount exceeds the requisition and PO, or whose payee doesn't match. Ask for a corrected invoice instead.
- Holding a KOL invoice only because it has no PO number or is below the approved amount.
- Linking the Master Budget to a Word file. The link text and URL both point to the PDF.
- Stopping at the Master Budget. The dashboard stays out of date until the tracker is synced.
- Widening the Estimated Total formula without asking.
- Adding an Actual Cost column on an Accelerate Master Budget, or changing Rate before the invoice arrives.

## Missing information and decisions

- Whether Accelerate actuals should be recorded anywhere on the Master Budget beyond the linked Notes.
- After Derek, where the invoice goes in finance, and how long payment usually takes.
- A naming pattern for invoices that aren't from KOLs or luminaries. Until one is agreed, copy the style of the files already in the folder, or ask.

Related: [trade show PO-to-budget reconciliation](po-budget-reconciliation.md) audits trade show budgets; this procedure files a single invoice.
