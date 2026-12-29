# Consent QR signs (Vision and Aesthetics)

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-10-30 for Vision and extended 2026-12-01 to Aesthetics and the masters replaced on 2026-11-18. Vision TriLIFT and OptiLIGHT masters added 2026-12-09. Review required.

**Accelerates, since 2026-12-29:** Vonazon makes the clinical consent forms with the event's QR codes, and the production company prints them (Kaelyn). Christian sends Vonazon the QR codes for each show. Don't build these signs for an Accelerate unless Kaelyn asks. Trade shows are unchanged.

Use this to make an event's consent signs: a Vision sign (OptiLIFT, TriLIFT or OptiLIGHT), the Aesthetics sign, or both. Each sign sends patients to that division's informed consent form for the event. The design is fixed. The QR code is the only thing that changes.

Don't redesign a sign, rebuild it in another tool, or change the copy. Every version is made by filling the master PDF's QR placeholder with a script, so the fonts, spacing and sizes can't drift.

## Inputs

- **The master PDFs,** in the `Consent Forms` folder of the `Lumenis Vision US MKT - Graphic Templates` OneDrive folder:
  - Vision, OptiLIFT: `VIS Accelerate - Consent QR Sign.pdf`
  - Vision, TriLIFT: `VIS TriLIFT - Consent QR Sign.pdf`
  - Vision, OptiLIGHT: `VIS OptiLIGHT - Consent QR Sign.pdf`
  - Aesthetics: `AES Accelerate - Consent QR Sign.pdf`

  All are [QR placeholder masters](qr-placeholder-masters.md): where the code goes, each shows a dashed box marked "PLACE QR CODE HERE". They stay outside Git because finished artwork doesn't belong in this repository. Always start from the master, never from a previous event's sign.
- **The new consent link for each division,** supplied by the team for that event. The form's title names the division and event, for example "VIS Accelerate Miami" or "AES Accelerate Miami". If a link is missing, stop for that division. Don't reuse the last event's link or guess one. If you're given links without being told which is which, open each one and read the form's title.
- **Node.js, the npm `qrcode` and `mupdf` packages, [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) and [`make-phone-ready.mjs`](phone-ready-sign.md#script).**

Encode each link exactly as supplied. Don't add UTM tags or shorten it unless the person who supplied it asks. Keep the links and finished PDFs in the event's work folder, not in Git.

## Accelerate or trade show

The Vision sign has no event line, so the same sign works for an Accelerate and a trade show. Don't add "VISION ACCELERATE BY LUMENIS" back (Kaelyn, 2026-12-01). The Aesthetics master carries the eyebrow "AESTHETICS ACCELERATE BY LUMENIS". It's for an Accelerate only; for a trade show, ask Kaelyn before building it.

## Vision product signs

Vision has one consent master per device treated. Use the master for the device on that treatment line: OptiLIFT, TriLIFT (TriLIFT 2.0) or OptiLIGHT. If a show treats with more than one device, build one sign per device, each with the consent link clinical gave for it. If you're not sure which device a link is for, open it and read the form's title. If clinical gives one form for every device, ask Kaelyn which sign to use.

The TriLIFT and OptiLIGHT masters are the OptiLIFT master with only the brand changed. Layout, fonts, copy and the QR block are the same. Each uses the logo and graphic from that product's [Treatment sign-up sign](qr-placeholder-masters.md#treatment-sign-up-signs):

| | OptiLIFT | TriLIFT | OptiLIGHT |
|---|---|---|---|
| Logo | OptiLIFT by Lumenis | triLIFT 2.0 by Lumenis | OptiLIGHT by Lumenis |
| Top-right graphic | Purple sun rays | Rose Gold inverted triangle | OptiLIGHT Blue rays from the top-right corner, clear of all text |
| Headline second half | Purple | Ink, same as the first half (Rose Gold is too light for text on white) | OptiLIGHT Blue `#578FFF` |
| Panel | White with a light border | Rose Gold `#FABCAD`, the QR on a white tile (left 69.75 pt, top 423 pt, 209.25 pt square) | White with a light border |
| Step numbers, "Point your phone camera here" | Purple | Ink | OptiLIGHT Deep Blue `#2F63D6` (outline in `#578FFF`) |
| "Scan to begin" button | Purple, white text | Black, white text | OptiLIGHT Blue, white text |
| Footer name | OptiLIFT by Lumenis | TriLIFT 2.0 by Lumenis | OptiLIGHT by Lumenis |
| Script label | Vision consent | Vision TriLIFT consent | Vision OptiLIGHT consent |

All three Vision masters follow the Vision column of the locked specification below, and the Vision copy except the logo and footer name.

## Release checks

The specification below describes the masters observed on 2026-12-01. Confirm current artwork clearance, brand approval and licensed embedded fonts before print release. No graphic shows a year, including the copyright line. Unresolved Trial-font licensing or an unapproved brand exception blocks release. Drafting can continue with those blockers reported.

## Locked specification

Check any finished sign against these. All measurements are from the top-left corner of the page.

| Item | Vision (all three masters) | Aesthetics |
|---|---|---|
| Page | One page, US Letter portrait, 612 x 792 pt | Same |
| QR code position | Left 90.12 pt, top 443.37 pt | Left 93.03 pt, top 382.53 pt |
| QR code size | 168.05 pt square (2.33 in) | 161.10 pt square (2.24 in) |
| QR style | Black on white, no logo, colors or rounded modules | Same |
| Decorative circles | None | Three outlined circles right of the subhead, top 194.6 pt, bottom 317.8 pt. They must not touch the headline or the pink panel |
| QR encoding | Error correction H. The module count depends on the link; the Miami links gave 33 x 33 | Same |
| Master | Shows a dashed "PLACE QR CODE HERE" box on the white tile instead of a QR code | Same |

The Vision sign's copy must stay exactly as follows:

- Logo: OptiLIFT by Lumenis. No eyebrow line.
- Headline: BEFORE YOUR TREATMENT, COMPLETE YOUR CONSENT.
- Subhead: Scan the code to fill out your informed consent form. It takes just a few minutes.
- Step 1: Scan the code. Open your phone camera and tap the link that appears.
- Step 2: Answer honestly. Answer each health screening question so your provider can confirm you are a candidate.
- Step 3: Sign and submit. Sign the form, then check in with your Lumenis provider.
- Labels: Point your phone camera here. Scan to begin.
- Legal: For internal event use only. Complete one form per person before any treatment. Tell your provider about any change in your health, and ask any questions before you sign.
- Footer: OptiLIFT by Lumenis. © Lumenis. No year. On the TriLIFT and OptiLIGHT masters the logo and footer name are that product's instead (see [Vision product signs](#vision-product-signs)).

The Aesthetics sign's copy must stay exactly as follows:

- Eyebrow: AESTHETICS ACCELERATE BY LUMENIS
- Headline: COMPLETE YOUR CONSENT FORM.
- Subhead: Scan the code to complete your informed consent before your treatment.
- Step 01, Scan: Open your phone camera and scan the code.
- Step 02, Answer: Answer each health screening question honestly.
- Step 03, Sign: Sign and submit, then check in with your Lumenis provider.
- Before you begin: Tell your provider about any change in your health or any treatment you received today.
- Labels: Point your phone camera here. Scan to begin.
- Legal: For internal event use only. Complete one form per person before any treatment. Your provider will review your answers with you and answer any questions.
- Footer: Lumenis wordmark. © Lumenis. No year.

This procedure can't change the copy. If the copy needs to change, stop and ask Kaelyn, because that needs a new approved master.

## Procedure

1. **Set up once.** In an empty folder, save [`fill-qr-placeholders.mjs`](qr-placeholder-masters.md#script) and [`make-phone-ready.mjs`](phone-ready-sign.md#script), then run `npm install qrcode mupdf`. Copy the masters into the same folder.
2. **Build each sign.** The script prints which master it was given: "Vision consent" (OptiLIFT), "Vision TriLIFT consent", "Vision OptiLIGHT consent" or "Aesthetics consent".

   ```bash
   node fill-qr-placeholders.mjs "VIS Accelerate - Consent QR Sign.pdf" "<city>-vis-consent-qr-sign.pdf" "<Vision consent link>"
   node fill-qr-placeholders.mjs "VIS TriLIFT - Consent QR Sign.pdf" "<city>-vis-trilift-consent-qr-sign.pdf" "<TriLIFT consent link>"
   node fill-qr-placeholders.mjs "VIS OptiLIGHT - Consent QR Sign.pdf" "<city>-vis-optilight-consent-qr-sign.pdf" "<OptiLIGHT consent link>"
   node fill-qr-placeholders.mjs "AES Accelerate - Consent QR Sign.pdf" "<city>-aes-consent-qr-sign.pdf" "<Aesthetics consent link>"
   ```

3. **Check the module size.** The script prints it. The QR code stays the same overall size, so a longer link means smaller modules. Below 3 pt per module (57 x 57 modules or more), ask for a shorter link.
4. **Compare with the master.** Render each sign and its master at 300 dpi and compare them. Only the white QR tile may differ: the dashed box and its label are gone and the QR code is in their place.
5. **Decode it.** Decode the QR code on each finished sign. It must be that division's link exactly. A Vision link on the Aesthetics sign looks correct, so only this check catches it.
6. **Scan it.** Scan the QR code on the proof with a phone. It must open this event's consent form for the division on the sign. A person does this; a successful build doesn't prove the link is right.
7. **Send it.** The script saves each sign [phone-ready](phone-ready-sign.md): one PDF per sign that works on phones and is also the print file. Send only those PDFs, one per sign. Don't make or send a second version.

Stop if the script reports `Placeholder not found`. The input isn't a placeholder master, for example a previous event's finished sign.

Printing is a separate step. See the [Accelerate print kit](../.agents/skills/lumenis-accelerate-print-kit/SKILL.md). This procedure doesn't authorize a print order.

## Script

Use the shared [fill-qr-placeholders.mjs](qr-placeholder-masters.md#script). It reads the QR position, size and style from the master, so this procedure has no script of its own.

## Good result and common mistake

Good: a pair of signs where a 300 dpi comparison with each master shows changes only in the QR area, each QR decodes to its own division's link, and phone scans open the right forms.

Mistake: swapping the links, which puts the Vision form on the Aesthetics sign, or the OptiLIFT form on the TriLIFT sign. Mistake: rebuilding a sign in Canva, InDesign or HTML to change the QR code. It may look the same, but sizes and fonts will shift. Mistake: pasting a QR image over the placeholder, which leaves the dashed box in the file underneath.

## Source and review

Source: the approved Vision master, reviewed 2026-10-30, and both masters as replaced in OneDrive on 2026-11-18. The 2026-11-18 Vision master dropped the "VISION ACCELERATE BY LUMENIS" eyebrow and the year in the footer, and both masters encode at error correction H. On 2026-12-01 Kaelyn confirmed both changes: the Vision sign serves Accelerates and trade shows, and no graphic shows a year. The same day, at her request, the Aesthetics master's three circles were moved down 8.25 pt so they no longer touch the "T" of CONSENT; a 300 dpi comparison showed nothing else changed and the QR block is unaffected. On 2026-12-01 the script built the Miami Vision and Aesthetics signs from these masters. Each was 33 x 33 modules (5.093 pt per module Vision, 4.882 pt Aesthetics), a 300 dpi comparison with its master differed only inside the QR area, and each decoded to its own form's link. Given a raffle or OneTap master, or no link, it stopped. Later on 2026-12-01 both masters' QR codes were replaced with placeholders and the signs moved to the [shared script](qr-placeholder-masters.md). Test signs built that day decoded to their test links and sat within 0.2 pt of the positions and sizes above, and a 300 dpi comparison with each master differed only inside the QR tile. On 2026-12-09, at Kaelyn's request, the TriLIFT and OptiLIGHT masters were made from the Vision master for trade-show use. Only the brand changed: logos and graphics were taken from the matching Treatments masters, colors follow the [OptiLIGHT system](../assets/design-system/optilight/guidance.md) and the [triLift 2.0 module](../assets/design-system/lumenis-aesthetics/products/trilift-2.0/product.md), and the footer name was set in ABC Arizona Sans. Each kept the placeholder record. Filled with a public test link, each gave 37 x 37 modules at 4.54 pt and decoded to its link, and with no link the script stopped. Brand approval of the two new masters is pending. Proposed subject reviewer: Kaelyn. The 3 pt module limit is proposed guidance, not a brand or vendor rule. GitHub approval isn't clinical or regulatory approval of the signs or the consent forms; clinical owns the forms.
