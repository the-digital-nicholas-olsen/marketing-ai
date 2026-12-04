# OneTap registration QR sign

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-10-30 from the approved sign. Review required.

**Not a per-show step.** Since 2026-12-02 every Accelerate uses the same OneTap sign-up link, QR code and sign (agreed by EJ and Kaelyn). For a normal show, reuse the existing sign and make sure it's displayed at front desk check-in (sprint step L7). Use this procedure only when the standing link changes or the sign has to be rebuilt.

Use this to make the walk-up registration sign ("NOT ON THE LIST? REGISTER HERE.") for an upcoming Accelerate. The design is fixed. The QR code is the only thing that ever changes.

Don't redesign the sign, rebuild it in another tool, or change the copy. Every version is made by filling the master PDF's QR placeholder with a script, so the fonts, spacing and sizes can't drift.

## Inputs

- **The master PDF:** `Accelerate - OneTap Registration QR Sign.pdf`, in the `Lumenis Vision US MKT - Graphic Templates` OneDrive folder with the other master graphics. It's a [QR placeholder master](qr-placeholder-masters.md): where the code goes, it shows a dashed box marked "PLACE QR CODE HERE". It stays outside Git because finished artwork doesn't belong in this repository. Always start from the master, never from a previous event's sign.
- **The registration link:** the standing OneTap sign-up link, supplied by EJ. If there's no link, stop. Don't guess one.
- **Node.js, the npm `qrcode` and `mupdf` packages, [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) and [`make-phone-ready.mjs`](phone-ready-sign.md#script).**

Encode the link exactly as supplied. Don't add UTM tags or shorten it unless the person who supplied it asks. Keep the link and finished PDFs in the event's work folder, not in Git.

## Release checks

The specification below describes one observed master. Confirm current artwork clearance, brand approval and licensed embedded fonts before print release. No graphic shows a year, including the copyright line. Unresolved Trial-font licensing or an unapproved brand exception blocks release. Drafting can continue with those blockers reported.

## Locked specification

Check any finished sign against these. All measurements are from the top-left corner of the page.

| Item | Value |
|---|---|
| Page | One page, US Letter portrait, 612 x 792 pt |
| QR image | Left 78 pt, top 417 pt, 218.25 x 217.5 pt, 2265 x 2265 px |
| QR code | About 198 pt square inside that image (left 85.6 pt, top 426 pt), rounded black modules on white, blue OneTap icon in the center |
| QR encoding | Error correction Q. The module count depends on the link; the approved 2026 link gave 45 x 45 |
| Master | Shows a dashed "PLACE QR CODE HERE" box on the white tile instead of a QR code |

The sign's copy must stay exactly as follows:

- Eyebrow: ACCELERATE BY LUMENIS
- Headline: NOT ON THE LIST? REGISTER HERE.
- Subhead: Scan the code to register for the event. It takes less than a minute.
- Step 01, Scan: Open your phone camera and scan the code.
- Step 02, Fill in: Enter your name, email, phone and address.
- Step 03, Register: Tap Register to complete your registration.
- Labels: Point your phone camera here. Scan to register.
- Legal: Register once per person. Already registered? See a Lumenis team member to check in.
- Footer: Lumenis wordmark. © Lumenis. No year.

This procedure can't change the copy. If the copy needs to change, stop and ask Kaelyn, because that needs a new approved master.

## Procedure

1. **Set up once.** In an empty folder, save [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) and [`make-phone-ready.mjs`](phone-ready-sign.md#script), then run `npm install qrcode mupdf` there. Copy the master into the same folder.
2. **Build the sign.**

   ```bash
   node fill-qr-placeholders.mjs "Accelerate - OneTap Registration QR Sign.pdf" "<city>-onetap-registration-qr-sign.pdf" "<registration link>"
   ```

3. **Check the module size.** The script prints it. The QR code stays the same overall size, so a longer link means smaller modules. Below 3 pt per module (more than 66 x 66), ask for a shorter link.
4. **Compare with the master.** Render both PDFs at 300 dpi and compare them. Only the white QR tile may differ: the dashed box and its label are gone and the QR code is in their place.
5. **Scan it.** Scan the QR code on the proof with a phone. It must open this event's OneTap registration page. A person does this; a successful build doesn't prove the link is right.
6. **Send it.** The script saves the sign [phone-ready](phone-ready-sign.md): one PDF that works on phones and is also the print file. Send only that PDF. Don't make or send a second version.

Stop if the script reports `Placeholder not found`. The input isn't the placeholder master, for example a previous event's finished sign.

Printing is a separate step. See the [Accelerate print kit](../.agents/skills/lumenis-accelerate-print-kit/SKILL.md). This procedure doesn't authorize a print order.

## Script

Use the shared [fill-qr-placeholders.mjs](qr-placeholder-masters.md#script). It reads the QR position, size and style from the master, so this procedure has no script of its own.

## Good result and common mistake

Good: a 300 dpi comparison with the master shows changes only in the QR area, and a phone scan opens this event's registration page.

Mistake: rebuilding the sign in Canva, InDesign or HTML to change the QR code. It may look the same, but sizes and fonts will shift. Mistake: pasting a QR image over the placeholder, which leaves the dashed box in the file underneath.

## Source and review

Source: the approved master PDF, reviewed 2026-10-30. On 2026-12-01 the master's QR code was replaced with a placeholder, and the approved sign's QR position, size, style and icon moved into the master and the [shared script](qr-placeholder-masters.md). A test sign built that day decoded to its test link and matched the approved sign's QR position and size within 0.3 pt. Proposed subject reviewer: Kaelyn. The 3 pt module limit is proposed guidance, not a brand or vendor rule. GitHub approval doesn't authorize a print order.
