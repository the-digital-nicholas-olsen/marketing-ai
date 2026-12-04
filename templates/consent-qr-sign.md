# Consent QR signs (Vision and Aesthetics)

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-10-30 for Vision and extended 2026-12-01 to Aesthetics and the masters replaced on 2026-11-18. Review required.

Use this to make an event's consent signs: the Vision (OptiLIFT) sign, the Aesthetics sign, or both. Each sign sends patients to that division's informed consent form for the event. The design is fixed. The QR code is the only thing that changes.

Don't redesign a sign, rebuild it in another tool, or change the copy. Every version is made by editing the master PDF directly, so the fonts, spacing and sizes can't drift.

## Inputs

- **The master PDFs,** in the `Consent Forms` folder of the `Lumenis Vision US MKT - Graphic Templates` OneDrive folder:
  - Vision: `VIS Accelerate - Consent QR Sign.pdf`
  - Aesthetics: `AES Accelerate - Consent QR Sign.pdf`

  They stay outside Git because finished artwork doesn't belong in this repository and their QR codes open live forms. Always start from the master, never from a previous event's sign.
- **The new consent link for each division,** supplied by the team for that event. The form's title names the division and event, for example "VIS Accelerate Miami" or "AES Accelerate Miami". If a link is missing, stop for that division. Don't reuse the last event's link or guess one. If you're given links without being told which is which, open each one and read the form's title.
- **Node.js, the npm `qrcode` and `mupdf` packages, and `make-phone-ready.mjs`** from [Phone-ready QR signs](phone-ready-sign.md#script), to run the script below.

Encode each link exactly as supplied. Don't add UTM tags or shorten it unless the person who supplied it asks. Keep the links and finished PDFs in the event's work folder, not in Git.

## Accelerate or trade show

The Vision sign has no event line, so the same sign works for an Accelerate and a trade show. Don't add "VISION ACCELERATE BY LUMENIS" back (Kaelyn, 2026-12-01). The Aesthetics master carries the eyebrow "AESTHETICS ACCELERATE BY LUMENIS". It's for an Accelerate only; for a trade show, ask Kaelyn before building it.

## Release checks

The specification below describes the masters observed on 2026-12-01. Confirm current artwork clearance, brand approval and licensed embedded fonts before print release. No graphic shows a year, including the copyright line. Unresolved Trial-font licensing or an unapproved brand exception blocks release. Drafting can continue with those blockers reported.

## Locked specification

Check any finished sign against these. All measurements are from the top-left corner of the page.

| Item | Vision | Aesthetics |
|---|---|---|
| Page | One page, US Letter portrait, 612 x 792 pt | Same |
| QR code position | Left 90.12 pt, top 443.37 pt | Left 93.03 pt, top 382.53 pt |
| QR code size | 168.05 pt square (2.33 in) | 161.10 pt square (2.24 in) |
| QR style | Black on white, no logo, colors or rounded modules | Same |
| Decorative circles | None | Three outlined circles right of the subhead, top 194.6 pt, bottom 317.8 pt. They must not touch the headline or the pink panel |
| QR encoding | Error correction H. The master is 33 x 33 modules | Same |

The Vision sign's copy must stay exactly as follows:

- Logo: OptiLIFT by Lumenis. No eyebrow line.
- Headline: BEFORE YOUR TREATMENT, COMPLETE YOUR CONSENT.
- Subhead: Scan the code to fill out your informed consent form. It takes just a few minutes.
- Step 1: Scan the code. Open your phone camera and tap the link that appears.
- Step 2: Answer honestly. Answer each health screening question so your provider can confirm you are a candidate.
- Step 3: Sign and submit. Sign the form, then check in with your Lumenis provider.
- Labels: Point your phone camera here. Scan to begin.
- Legal: For internal event use only. Complete one form per person before any treatment. Tell your provider about any change in your health, and ask any questions before you sign.
- Footer: OptiLIFT by Lumenis. © Lumenis. No year.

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

1. **Set up once.** In an empty folder, save the script below as `swap-consent-qr.mjs` and [`make-phone-ready.mjs`](phone-ready-sign.md#script), then run `npm install qrcode mupdf`. Copy the masters into the same folder.
2. **Build each sign.** The script recognizes which master it was given and prints its name.

   ```bash
   node swap-consent-qr.mjs "VIS Accelerate - Consent QR Sign.pdf" "<city>-vis-consent-qr-sign.pdf" "<Vision consent link>"
   node swap-consent-qr.mjs "AES Accelerate - Consent QR Sign.pdf" "<city>-aes-consent-qr-sign.pdf" "<Aesthetics consent link>"
   ```

3. **Check the module size.** The script prints it. The QR code stays the same overall size, so a longer link means smaller modules. Below 3 pt per module (57 x 57 modules or more), ask for a shorter link.
4. **Compare with the master.** Render each sign and its master at 300 dpi and compare them. Only the QR area may differ.
5. **Decode it.** Decode the QR code on each finished sign. It must be that division's link exactly. A Vision link on the Aesthetics sign looks correct, so only this check catches it.
6. **Scan it.** Scan the QR code on the proof with a phone. It must open this event's consent form for the division on the sign. A person does this; a successful build doesn't prove the link is right.
7. **Send it.** The script saves each sign [phone-ready](phone-ready-sign.md): one PDF per sign that works on phones and is also the print file. Send only those PDFs, one per sign. Don't make or send a second version.

Stop if the script reports `QR block not found`. The input isn't a consent master.

Printing is a separate step. See the [Accelerate print kit](../.agents/skills/lumenis-accelerate-print-kit/SKILL.md). This procedure doesn't authorize a print order.

## Script

```js
// Usage: node swap-consent-qr.mjs <master.pdf> <output.pdf> "<consent link>"
// Works on either consent master (Vision or Aesthetics). Saves the sign phone-ready.
// Needs make-phone-ready.mjs in the same folder and: npm install qrcode mupdf
import {readFileSync, writeFileSync} from 'node:fs';
import {deflateSync, inflateSync} from 'node:zlib';
import QRCode from 'qrcode';
import {makePhoneReady} from './make-phone-ready.mjs';

// Where each master draws its 33 x 33 QR code, in the page's own units (1 unit = 0.24 pt).
const MASTERS = {
  Vision: {module: '21.218798', origin: '375.50018 1847.3752', emc: true},
  Aesthetics: {module: '20.341082', origin: '387.61432 1593.86438', emc: false},
};

const [master, output, link] = process.argv.slice(2);
if (!link) throw new Error('Consent link missing');
const pdf = readFileSync(master);
const text = pdf.toString('latin1');

// Locate the page content stream.
const contents = text.match(/\/Contents (\d+) 0 R/)?.[1];
if (!contents) throw new Error('QR block not found: this is not a consent master');
const obj = text.indexOf(`\n${contents} 0 obj`) + 1;
const open = text.indexOf('stream\n', obj) + 'stream\n'.length;
const close = text.indexOf('endstream', open);
const dictOld = text.slice(obj, open);
const raw = pdf.subarray(open, close);
let page = inflateSync(raw).toString('latin1');

// Find which master this is from its QR block.
const esc = s => s.replace(/\./g, '\\.');
const found = Object.entries(MASTERS).map(([name, m]) => ({name, ...m,
  block: new RegExp(`${esc(m.module)} 0 0 ${esc(m.module)} ${esc(m.origin)} cm\\n[\\s\\S]*?\\n0 0 0 RG 0 0 0 rg\\n(?:[-\\d. ]+ [mlh]\\n|h\\n)+f`)}))
  .find(m => m.block.test(page));
if (!found) throw new Error('QR block not found: this is not a consent master');

// Build the new QR at the master's exact top-left corner and overall size.
const qr = QRCode.create(link, {errorCorrectionLevel: 'H'}).modules;
const n = qr.size;
const scale = Number(found.module) * 33 / n;
const paths = [];
for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (qr.get(x, y))
  paths.push(`${x} ${y} m`, `${x + 1} ${y} l`, `${x + 1} ${y + 1} l`, `${x} ${y + 1} l`, `${x} ${y} l`, 'h');
const quiet = 4 * Number(found.module) / scale;
page = page.replace(found.block, [`${scale.toFixed(6)} 0 0 ${scale.toFixed(6)} ${found.origin} cm`, '1 1 1 RG 1 1 1 rg', '/G3 gs',
  ...(found.emc ? ['EMC'] : []), `${-quiet} ${-quiet} ${n + 2 * quiet} ${n + 2 * quiet} re`, 'f', '0 0 0 RG 0 0 0 rg', ...paths, 'f'].join('\n'));

// Write the new stream and shift every later object's cross-reference offset.
const body = deflateSync(Buffer.from(page, 'latin1'));
const dictNew = dictOld.replace(/\/Length \d+/, `/Length ${body.length}`);
const delta = body.length - raw.length + dictNew.length - dictOld.length;
let out = Buffer.concat([pdf.subarray(0, obj), Buffer.from(dictNew, 'latin1'), body, pdf.subarray(close)]).toString('latin1');
const xref = out.lastIndexOf('\nxref\n') + 1;
out = out.slice(0, xref) + out.slice(xref).replace(/^(\d{10}) (\d{5}) n/gm, (m, off, gen) =>
  `${String(+off > obj ? +off + delta : +off).padStart(10, '0')} ${gen} n`);
out = out.replace(/startxref\n\d+/, `startxref\n${xref}`);
writeFileSync(output, out, 'latin1');
console.log(`${found.name} master, ${n}x${n} modules, ${(scale * 0.24).toFixed(3)} pt per module: ${output}`);
console.log(makePhoneReady(output));
```

## Good result and common mistake

Good: a pair of signs where a 300 dpi comparison with each master shows changes only in the QR area, each QR decodes to its own division's link, and phone scans open the right forms.

Mistake: swapping the two links, which puts the Vision form on the Aesthetics sign. Mistake: rebuilding a sign in Canva, InDesign or HTML to change the QR code. It may look the same, but sizes and fonts will shift. Mistake: pasting a QR image over the old one, which leaves the old code in the file.

## Source and review

Source: the approved Vision master, reviewed 2026-10-30, and both masters as replaced in OneDrive on 2026-11-18. The 2026-11-18 Vision master dropped the "VISION ACCELERATE BY LUMENIS" eyebrow and the year in the footer, and both masters encode at error correction H. On 2026-12-01 Kaelyn confirmed both changes: the Vision sign serves Accelerates and trade shows, and no graphic shows a year. The same day, at her request, the Aesthetics master's three circles were moved down 8.25 pt so they no longer touch the "T" of CONSENT; a 300 dpi comparison showed nothing else changed and the QR block is unaffected. On 2026-12-01 the script built the Miami Vision and Aesthetics signs from these masters. Each was 33 x 33 modules (5.093 pt per module Vision, 4.882 pt Aesthetics), a 300 dpi comparison with its master differed only inside the QR area, and each decoded to its own form's link. Given a raffle or OneTap master, or no link, it stopped. Proposed subject reviewer: Kaelyn. The 3 pt module limit is proposed guidance, not a brand or vendor rule. GitHub approval isn't clinical or regulatory approval of the signs or the consent forms; clinical owns the forms.
