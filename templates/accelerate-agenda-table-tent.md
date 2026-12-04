# Accelerate agenda table tent

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-10-30 from the approved 5 x 7 table tent. QR positions updated 2026-11-05 for the revised master. Review required.

**Out of scope for Vision Marketing since 2026-11-19.** The marketing team no longer makes Accelerate table tents or swaps agenda QR codes (see the [Accelerate print kit](../.agents/skills/lumenis-accelerate-print-kit/SKILL.md)). Don't offer or start this unless the subject owner asks for it. The method below is kept for reference.

Use this to make the 5 x 7 in "Accelerate Agenda" table tent for an upcoming Accelerate. The design is fixed. The only per-event change is the two QR codes: one for the Aesthetics agenda and one for the Eye Care agenda.

Don't redesign the table tent, rebuild it in another tool, or change the copy, photos or sizes. Every version is made by filling the master PDF's two QR placeholders with a script, so the fonts, spacing and sizes can't drift.

## Inputs

- **The master PDF:** `LMAES-Scan-for-Schedule-5x7-TableTentCard.pdf`, in the `Lumenis Vision US MKT - Graphic Templates` OneDrive folder with the other master graphics. It's a [QR placeholder master](qr-placeholder-masters.md): where each code goes, it shows a dashed box marked "PLACE QR CODE HERE". It stays outside Git because finished artwork doesn't belong in this repository.
- **Two final agenda links:** one for Aesthetics and one for Eye Care, each with its tracking tag from [lumenis-utm-links](../.agents/skills/lumenis-utm-links/SKILL.md). If either link is missing or not final, stop. Don't reuse the last event's link or guess one.
- **Node.js, the npm `qrcode` and `mupdf` packages, and [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script).** The table tent isn't saved phone-ready, so `make-phone-ready.mjs` isn't needed.

Encode each link exactly as supplied. Keep the links and finished PDFs in the event's work folder, not in Git.

## Release checks

The specification below describes one observed master. Confirm current artwork clearance, brand approval and licensed embedded fonts before print release. No graphic shows a year, including the copyright line. Unresolved Trial-font licensing or an unapproved brand exception blocks release. Drafting can continue with those blockers reported.

## Locked specification

Check any finished table tent against these. All measurements are from the top-left corner of the PDF page.

The master moves each photo and QR group with its own offset, so the QR coordinates written in the artwork don't show where the code lands on the page. Measure positions on the rendered page.

| Item | Value |
|---|---|
| Page | One page, 393.84 x 521.28 pt (5.47 x 7.24 in, 139 x 184 mm), including bleed |
| Trim | 5 x 7.01 in (127 x 178 mm), set as the PDF trim box |
| Safe area | 4.53 x 6.77 in, centered |
| Aesthetics QR code | Left 233.01 pt, top 195.95 pt, 49.51 pt square (0.69 in), upper right of the table tent |
| Eye Care QR code | Left 104.86 pt, top 360.80 pt, 48.47 pt square (0.67 in), lower left of the table tent |
| QR encoding | Error correction M, 100% K black on white, no logo or styling |
| Master | Shows a dashed "PLACE QR CODE HERE" box on each white QR backing instead of a QR code |
| Edges | White. The table tent has no color strip, unlike the 24 x 36 in poster |
| Overprint | Off for every white element: both QR backings and the AESTHETICS and EYE CARE label text. White set to overprint disappears in print |

The table tent's copy must stay exactly as follows:

- Logo: Lumenis wordmark.
- Title: ACCELERATE AGENDA, with the Lumenis Hero L as the L in ACCELERATE.
- Subhead: Scan for your weekend schedule
- Labels: AESTHETICS. EYE CARE.

This procedure can't change the copy, photos or sizes. If any of them needs to change, stop and ask Kaelyn, because that needs a new approved master.

## Procedure

1. **Set up.** Put a copy of the master PDF and [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) in the event's work folder. In that folder, run:

   ```bash
   npm install mupdf qrcode
   ```

2. **Build the table tent.** Put the Aesthetics link first and the Eye Care link second. The script prints "Aesthetics agenda" and "Eye Care agenda" for the two codes, in that order:

   ```bash
   node fill-qr-placeholders.mjs "LMAES-Scan-for-Schedule-5x7-TableTentCard.pdf" "<city>-agenda-table-tent-bleed.pdf" "<aesthetics-link>" "<eye-care-link>"
   ```

3. **Check the module size.** The script prints it for each QR code. The QR codes stay the same overall size, so a longer link means smaller modules. Below 1 pt per module, ask for a shorter link.
4. **Compare with the master.** Render both PDFs at 300 dpi and compare them. Only the two white QR backings may differ: the dashed boxes and labels are gone and the QR codes are in their place. Then check the new PDF with overprint shown: in Acrobat, set Preferences > Page Display > Use Overprint Preview to Always, or use the printer's online preview. Both white QR backings and the white AESTHETICS and EYE CARE text must show. A normal screen view and the 300 dpi comparison don't show overprint problems.
5. **Scan it.** On the printer's proof, scan each QR code with a phone. Each must open this event's agenda page for the division printed beside it. A person does this; a successful build doesn't prove the links are right.

Stop if the script reports `Placeholder not found`. The input isn't the placeholder master, for example a previous event's finished table tent.

Printing is a separate step. See the [Accelerate print kit](../.agents/skills/lumenis-accelerate-print-kit/SKILL.md). This procedure doesn't authorize a print order.

## Script

Use the shared [fill-qr-placeholders.mjs](qr-placeholder-masters.md#script). It reads the QR position, size and style from the master, so this procedure has no script of its own.

## Good result and common mistake

Good: a table tent where a 300 dpi comparison with the master shows changes only in the two QR codes, and phone scans of the proof open the right agenda page for each division.

Mistake: entering the links in the wrong order, which puts each division's QR code beside the other's label. The file looks correct, so only the phone scan catches it. Mistake: pasting a QR image over a placeholder, which leaves the dashed box in the file underneath.

## Source and review

Source: the approved master PDF, reviewed 2026-10-30. QR positions re-measured 2026-11-05 from the revised master saved that day. The same day, overprint was turned off for the Aesthetics group in the master after its white areas dropped out of a print preview. On 2026-12-01 both QR codes were replaced with placeholders and the table tent moved to the [shared script](qr-placeholder-masters.md); the white backings and their overprint settings weren't touched. A test table tent built that day decoded to both test links in the right places, sat within 0.1 pt of the positions and sizes above, and a comparison with the master differed only inside the two QR backings. Overprint preview of a filled table tent wasn't checked in Acrobat; step 4 still applies. Proposed subject reviewer: Kaelyn. The 1 pt module limit is proposed guidance, not a brand or vendor rule. GitHub approval doesn't authorize a print order.
