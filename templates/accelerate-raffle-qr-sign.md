# Accelerate raffle QR sign

Owner: Kaelyn (event logistics).
Status: **not part of the standard Accelerate process since 2026-12-29.** Vonazon now makes the raffle waiver graphic from the form's link, and the production company prints it (Kaelyn, 2026-12-29). Don't build this sign unless Kaelyn asks for it. For the waiver form and its link, use [Accelerate raffle waiver clone](accelerate-raffle-waiver-clone.md). The procedure below is kept for reference.

Use this to make the raffle waiver sign for an upcoming event. The QR code is the only thing that ever changes. The link comes from that event's new raffle waiver form: [Accelerate raffle waiver clone](accelerate-raffle-waiver-clone.md). That procedure no longer runs this one.

Don't redesign the sign, rebuild it in another tool, or change the copy. Every version is made by filling the master PDF's QR placeholder with a script, so the fonts, spacing and sizes can't drift.

## Inputs

- **The master PDF:** `Accelerate - Raffle Waiver QR Sign - Current Customers.pdf`, in the `Lumenis Vision US MKT - Graphic Templates` OneDrive folder with the other master graphics. This is the current customers version of the sign, headed "For current customers", and it replaces the earlier `Accelerate - Raffle Waiver QR Sign.pdf`. It's a [QR placeholder master](qr-placeholder-masters.md): where the code goes, it shows a dashed box marked "PLACE QR CODE HERE". It stays outside Git because finished artwork doesn't belong in this repository. Always start from the master, never from a previous event's sign.
- **The new raffle waiver link:** the public link of the event's new waiver form (`https://form.jotform.com/<form ID>`), taken from the form as soon as it passes the clone procedure's read-back, or supplied by the team. If there's no link, stop. Don't reuse the last event's link or guess one. To make the form, follow [Accelerate raffle waiver clone](accelerate-raffle-waiver-clone.md).
- **Node.js, the npm `qrcode` and `mupdf` packages, [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) and [`make-phone-ready.mjs`](phone-ready-sign.md#script).**

Encode the link exactly as supplied. Don't add UTM tags or shorten it unless the person who supplied it asks. Keep the link and finished PDFs in the event's work folder, not in Git.

## Release checks

The specification below describes one observed master. Confirm current artwork clearance, brand approval and licensed embedded fonts before print release. No graphic shows a year, including the copyright line. Unresolved Trial-font licensing or an unapproved brand exception blocks release. Drafting can continue with those blockers reported.

Until 2026-12-01 the current customers master's added font (ABC Arizona Sans, used for "For current customers") had an invalid header value, so some PDF readers, including phone previewers, drew that line in a substitute font. The master in OneDrive was repaired that day, and the faulty original was removed. On the printer's proof, check that "For current customers" is in the same font family as the rest of the sign's sans-serif text. If it isn't, stop and tell Kaelyn.

## Locked specification

Check any finished sign against these. All measurements are from the top-left corner of the page.

| Item | Value |
|---|---|
| Page | One page, US Letter portrait, 612 x 792 pt |
| QR code position | Left 99.28 pt, top 423.66 pt |
| QR code size | 175.59 x 175.59 pt (2.44 in square), black on white, no logo or styling |
| QR encoding | Error correction H. The module count depends on the link; the 2026-11-10 link gave 33 x 33 |
| Master | Shows a dashed "PLACE QR CODE HERE" box on the white tile instead of a QR code |

Measured on the current customers master on 2026-11-10. Its QR sits 4.87 pt lower than on the earlier master, below the added heading. The placeholder master keeps this position and size.

The sign's copy must stay exactly as follows:

- Eyebrow: ACCELERATE BY LUMENIS
- Heading: FOR CURRENT CUSTOMERS
- Headline: ENTER THE PRIZE DRAWING.
- Subhead: Scan the code to complete your entry, release and consent form. It takes about two minutes.
- Step 01: Scan. Open your phone camera and scan the code.
- Step 02: Review. Read the eligibility and compliance terms.
- Step 03: Submit. Add your details and sign to confirm your entry.
- Labels: Point your phone camera here. Scan to enter.
- Legal: No purchase or payment of any kind is necessary to enter or win. A purchase will not increase your chances of winning. Entrants must be 18 or older. Winners are selected at random in accordance with the Official Rules and are subject to eligibility and compliance review. Void where prohibited by law.
- Footer: LUMENIS wordmark. © Lumenis. No year.

This procedure can't change anything but the QR code. If anything else needs to change, stop and ask Kaelyn, because that needs a new approved master.

## Procedure

1. **Set up once.** In an empty folder, save [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) and [`make-phone-ready.mjs`](phone-ready-sign.md#script), then install the libraries:

   ```bash
   npm install qrcode mupdf
   ```

2. **Build the sign.** Copy the master into the same folder, then run:

   ```bash
   node fill-qr-placeholders.mjs "Accelerate - Raffle Waiver QR Sign - Current Customers.pdf" "<city>-raffle-qr-sign.pdf" "<link>"
   ```

3. **Check the module size.** The script prints it. The QR code stays the same overall size, so a longer link means smaller modules. Below 3 pt per module (more than 57 x 57), ask for a shorter link.
4. **Compare with the master.** Render both PDFs at 300 dpi and compare them. Only the QR area may differ: x 78-297 pt, y 402-621 pt. There, the dashed box and its label are gone and the QR code is in their place.
5. **Scan it.** Scan the QR code on the proof with a phone. It must open this event's raffle waiver form. A person does this; a successful build doesn't prove the link is right.
6. **Send it.** The script saves the sign [phone-ready](phone-ready-sign.md): one PDF that works on phones and is also the print file. Send only that PDF. Don't make or send a second version.

Stop if the script reports `Placeholder not found`. The input isn't the placeholder master, for example a previous event's finished sign.

Printing is a separate step. See the [Accelerate print kit](../.agents/skills/lumenis-accelerate-print-kit/SKILL.md). This procedure doesn't authorize a print order.

## Script

Use the shared [fill-qr-placeholders.mjs](qr-placeholder-masters.md#script). It reads the QR position, size and style from the master, so this procedure has no script of its own.

## Good result and common mistake

Good: a sign where a 300 dpi comparison with the master shows changes only in the QR area, and a phone scan opens this event's raffle waiver form.

Mistake: rebuilding the sign in Canva, InDesign or HTML to change the QR code. It may look the same, but sizes and fonts will shift. Mistake: pasting a QR image over the placeholder, which leaves the dashed box in the file underneath.

## Source and review

Source: the approved master PDF, reviewed 2026-10-30. The current customers master replaced it on 2026-11-09. On 2026-11-10 the script was rebuilt for that master and tested with a test link. On 2026-12-01 the master's QR code was replaced with a placeholder and the sign moved to the [shared script](qr-placeholder-masters.md). A test sign built that day decoded to its test link, sat within 0.1 pt of the position and size above, and a 300 dpi comparison with the master differed only inside the QR tile. Proposed subject reviewer: Kaelyn. The 3 pt module limit is proposed guidance, not a brand or vendor rule. GitHub approval isn't legal approval of the sign, the Official Rules or the waiver form.
