# QR placeholder masters

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-12-01 when the QR sign masters switched to placeholders. Review required.

Every master graphic that carries a QR code now shows a gray dashed box marked "PLACE QR CODE HERE" where the code goes, in the same style as the Treatments signs. A master holds no live QR code, so an old event's link can't be printed or scanned by mistake. One shared script, below, swaps each box for a real QR code.

This covers these masters in the `Lumenis Vision US MKT - Graphic Templates` OneDrive folder:

| Master | Procedure | Links, in this order |
|---|---|---|
| `Accelerate - OneTap Registration QR Sign.pdf` | [OneTap registration QR sign](onetap-registration-qr-sign.md) | Registration |
| `Accelerate - Raffle Waiver QR Sign - Current Customers.pdf` | [Accelerate raffle QR sign](accelerate-raffle-qr-sign.md) (only on request; Vonazon makes the raffle graphic since 2026-12-29) | Raffle waiver |
| `Consent Forms/VIS Accelerate - Consent QR Sign.pdf` | [Consent QR signs](consent-qr-sign.md) | Vision consent |
| `Consent Forms/VIS TriLIFT - Consent QR Sign.pdf` | [Consent QR signs](consent-qr-sign.md) | Vision TriLIFT consent |
| `Consent Forms/VIS OptiLIGHT - Consent QR Sign.pdf` | [Consent QR signs](consent-qr-sign.md) | Vision OptiLIGHT consent |
| `Consent Forms/AES Accelerate - Consent QR Sign.pdf` | [Consent QR signs](consent-qr-sign.md) | Aesthetics consent |
| `Agendas/LMAES-Scan-for-Schedule-5x7-TableTentCard.pdf` | [Accelerate agenda table tent](accelerate-agenda-table-tent.md) | Aesthetics agenda, Eye Care agenda |
| `Agendas/LMAES-Poster-Scan-for-Schedule-24x36-V2-OPT2-BLEED.pdf` | [Assets and flyers](../.agents/skills/lumenis-accelerate-campaign/references/assets-and-flyers.md) | Aesthetics agenda, Eye Care agenda |
| `Treatments/Lumenis - Treatment Scheduling QR Sign.pdf` | [Treatment sign-up signs](#treatment-sign-up-signs), below | Treatment sign-up |
| `Treatments/OptiLIFT - Scan for Treatment QR Sign.pdf` | [Treatment sign-up signs](#treatment-sign-up-signs), below | Treatment sign-up |
| `Treatments/OptiLIGHT - Scan for Treatment QR Sign.pdf` | [Treatment sign-up signs](#treatment-sign-up-signs), below | Treatment sign-up |
| `Treatments/TriLIFT - Scan for Treatment QR Sign.pdf` | [Treatment sign-up signs](#treatment-sign-up-signs), below | Treatment sign-up |

## How it works

Inside each master, the page records where each QR code goes, its error correction, its ink (RGB for the Letter signs, CMYK black for the agenda pieces) and its style. The script reads that record, so the position and size of every code come from the master itself, not from numbers copied into a script. Each sign's own procedure lists the expected position and size so the result can be checked.

The OneTap master also stores the blue OneTap icon from the approved sign. The script draws that sign's rounded, joined modules and puts the icon back in the center, as before. Every other master gets plain black square modules.

The filled sign keeps nothing of the placeholder: no dashed box, no label, no icon copy and no record. Signs on US Letter (OneTap, raffle, the four consent signs and the four Treatment signs) are then saved [phone-ready](phone-ready-sign.md). The agenda pieces are print files with bleed and stay vector.

## Setup

In an empty folder, save the script below as `fill-qr-placeholders.mjs` and [`make-phone-ready.mjs`](phone-ready-sign.md#script), then run:

```bash
npm install mupdf qrcode
```

Copy the master into the same folder. Never fill the master itself in OneDrive; always write to a new output file.

## Fill a master

```bash
node fill-qr-placeholders.mjs "<master>.pdf" "<output>.pdf" "<link>" ["<second link>"]
```

Run it with no links to see how many the master needs and in which order. It stops with `This master needs ...` and changes nothing.

For each code, the script prints its label, its module count and its module size in points. Check the module size against the limit in the sign's own procedure. Then follow that procedure to compare the sign with the master and scan it.

Stop if the script reports `Placeholder not found`. The input isn't a placeholder master: it may be a finished sign from an earlier event, or a master that was re-saved in another program. Don't rebuild the placeholder by hand; ask Kaelyn.

Don't open a master in Acrobat, Illustrator or another editor and save it again. That can drop the placeholder record, and the script will no longer work on it.

## Treatment sign-up signs

These signs send attendees to the event's Calendly treatment sign-up page, so they book their own slot. They're the second sign in a trade show's [L3 QR signs](../.agents/skills/lumenis-tradeshow-print-kit/SKILL.md) step, and they can be used at an Accelerate with treatments.

**Inputs:** the master for the product being treated (`OptiLIFT`, `OptiLIGHT` or `TriLIFT`), or `Lumenis - Treatment Scheduling QR Sign.pdf` for a sign without a product name, and the event's final Calendly sign-up link. If there's no link, stop. Don't reuse another event's link or guess one. If you're not sure which master fits, ask Kaelyn.

```bash
node fill-qr-placeholders.mjs "OptiLIFT - Scan for Treatment QR Sign.pdf" "<event>-optilift-treatment-qr-sign.pdf" "<Calendly link>"
```

| Item | Value (all four masters) |
|---|---|
| Page | One page, US Letter portrait, 612 x 792 pt, saved phone-ready |
| White QR tile | Left 66 pt, top 360 pt, 266.25 pt square |
| QR code | Left 102.1 pt, top 396.1 pt, 194 pt square (2.69 in), centered on the tile, plain black modules |
| QR encoding | Error correction H |

Below 3 pt per module, ask for a shorter link. Compare the sign with its master at 300 dpi: only the white QR tile may differ. Then scan the QR code on the proof with a phone; it must open this event's sign-up page.

The QR size and position were set on 2026-12-01 when these masters were set up for the script: the same share of the tile as the raffle sign, centered. They aren't measured from an earlier printed sign. Kaelyn approved this size and position on 2026-12-01.

## Script

```js
// Usage: node fill-qr-placeholders.mjs <master.pdf> <output.pdf> <link> [<link> ...]
// Replaces each "PLACE QR CODE HERE" box in a placeholder master with a QR code for
// the matching link. Give the links in the order the master lists them; run it with
// no links to see that order. Needs: npm install mupdf qrcode
// Masters marked phone-ready also need make-phone-ready.mjs in the same folder.
import {readFileSync, writeFileSync} from 'node:fs';
import * as mupdf from 'mupdf';
import QRCode from 'qrcode';

const [master, output, ...links] = process.argv.slice(2);
if (!master || !output) throw new Error('Usage: <master.pdf> <output.pdf> <link> [<link> ...]');
const doc = new mupdf.PDFDocument(readFileSync(master));
if (doc.countPages() !== 1) throw new Error('Placeholder not found: this is not a QR placeholder master');
const page = doc.loadPage(0).getObject();

// The master records where each QR code goes and how it is drawn.
const spec = page.get('LumenisQRPlaceholder');
if (spec.isNull()) throw new Error('Placeholder not found: this is not a QR placeholder master');
const codes = [];
spec.get('Codes').forEach(c => codes.push(c));
const labels = codes.map(c => c.get('Label').asString());
if (links.length !== codes.length || links.some(l => !/^https?:\/\/\S+$/.test(l)))
  throw new Error(`This master needs ${codes.length} link(s), in this order: ${labels.join(', ')}`);

const f = v => Number(v.toFixed(4)).toString();
const resources = page.get('Resources');
if (resources.get('XObject').isNull()) resources.put('XObject', doc.newDictionary());
const ops = ['q'];

codes.forEach((c, k) => {
  const [x, y, w, h] = [0, 1, 2, 3].map(i => c.get('Rect').get(i).asNumber());
  const {modules} = QRCode.create(links[k], {errorCorrectionLevel: c.get('ErrorCorrection').asName()});
  const n = modules.size;

  if (c.get('Style').asName() === 'OneTap') {
    // A 2265 x 2265 px image filling the rect: rounded, joined modules with the OneTap
    // icon in the center, drawn exactly as the approved sign was.
    const SIZE = 2265, LEFT = 79, TOP = 95, FOOTPRINT = 2057;
    const ICON = {left: 937, right: 1277, top: 953, bottom: 1294}, ICON_CLEAR = 23;
    const cell = FOOTPRINT / n;
    const dark = new Float32Array(SIZE * SIZE);
    for (let row = 0; row < n; row++) for (let col = 0; col < n; col++) {
      if (!modules.get(row, col)) continue;
      const x0 = Math.round(LEFT + col * cell), x1 = Math.round(LEFT + (col + 1) * cell);
      const y0 = Math.round(TOP + row * cell), y1 = Math.round(TOP + (row + 1) * cell);
      if (x1 > ICON.left - ICON_CLEAR && x0 < ICON.right + ICON_CLEAR && y1 > ICON.top - ICON_CLEAR && y0 < ICON.bottom + ICON_CLEAR) continue;
      for (let yy = y0; yy < y1; yy++) dark.fill(1, yy * SIZE + x0, yy * SIZE + x1);
    }
    // Blur, then sharpen back to black and white, for the rounded, joined modules.
    const radius = Math.max(1, Math.round(cell * 0.42));
    const blur = (from, step) => {
      const to = new Float32Array(from.length);
      for (let line = 0; line < SIZE; line++) {
        const start = line * (step === 1 ? SIZE : 1);
        let sum = 0;
        for (let i = -radius; i <= radius; i++) sum += from[start + Math.max(0, i) * step];
        for (let i = 0; i < SIZE; i++) {
          to[start + i * step] = sum / (2 * radius + 1);
          sum += from[start + Math.min(SIZE - 1, i + radius + 1) * step] - from[start + Math.max(0, i - radius) * step];
        }
      }
      return to;
    };
    const soft = blur(blur(dark, 1), SIZE);
    const image = Buffer.alloc(SIZE * SIZE * 3);
    for (let i = 0; i < SIZE * SIZE; i++)
      image.fill(Math.round(255 * Math.min(1, Math.max(0, 0.5 - (soft[i] - 0.5) * 8))), i * 3, i * 3 + 3);
    // Put the icon (stored in the master) back in the center.
    const icon = c.get('Icon');
    const iw = icon.get('Width').asNumber(), ih = icon.get('Height').asNumber();
    const il = icon.get('IconLeft').asNumber(), it = icon.get('IconTop').asNumber();
    const px = Buffer.from(icon.readStream().asUint8Array());
    for (let r = 0; r < ih; r++) px.copy(image, ((it + r) * SIZE + il) * 3, r * iw * 3, (r + 1) * iw * 3);
    const dict = doc.newDictionary();
    dict.put('Type', doc.newName('XObject')); dict.put('Subtype', doc.newName('Image'));
    dict.put('Width', doc.newInteger(SIZE)); dict.put('Height', doc.newInteger(SIZE));
    dict.put('ColorSpace', doc.newName('DeviceRGB')); dict.put('BitsPerComponent', doc.newInteger(8));
    resources.get('XObject').put(`QR${k}`, doc.addStream(image, dict));
    ops.push('q', `${f(w)} 0 0 ${f(h)} ${f(x)} ${f(y)} cm`, `/QR${k} Do`, 'Q');
    console.log(`${labels[k]}: ${n}x${n} modules, ${(FOOTPRINT / n * w / SIZE).toFixed(2)} pt per module`);
  } else {
    // Plain black square modules filling the rect. The master's white tile is the quiet zone.
    const m = w / n;
    ops.push(c.get('Ink').asName() === 'CMYK' ? '0 0 0 1 k' : '0 0 0 rg');
    for (let col = 0; col < n; col++) for (let row = 0; row < n; row++) {
      if (!modules.get(row, col)) continue;
      const start = row;
      while (row + 1 < n && modules.get(row + 1, col)) row++;
      ops.push(`${f(x + col * m)} ${f(y + h - (row + 1) * m)} ${f(m)} ${f((row - start + 1) * m)} re`);
    }
    ops.push('f');
    console.log(`${labels[k]}: ${n}x${n} modules, ${(w / n).toFixed(2)} pt per module`);
  }
});
ops.push('Q');

// Swap the placeholder drawing for the QR codes, then drop everything only it used.
const placeholder = spec.get('Placeholder').asIndirect();
const contents = page.get('Contents');
let at = -1;
for (let i = 0; i < contents.length; i++) if (contents.get(i).asIndirect() === placeholder) at = i;
if (at < 0) throw new Error('Placeholder not found: this is not a QR placeholder master');
contents.put(at, doc.addStream(ops.join('\n'), doc.newDictionary()));
if (!resources.get('Font').isNull()) resources.get('Font').delete('FQR');
const phoneReady = spec.get('PhoneReady').asBoolean();
page.delete('LumenisQRPlaceholder');
writeFileSync(output, doc.saveToBuffer('compress,garbage=4').asUint8Array());

if (phoneReady) {
  const {makePhoneReady} = await import('./make-phone-ready.mjs');
  console.log(makePhoneReady(output));
}
console.log(`Saved ${output}`);
```

## Good result and common mistake

Good: a sign where a 300 dpi comparison with its master differs only inside the QR tile, the dashed box and label are gone, the QR code decodes to the link that was given, and a phone scan opens the right page.

Mistake: pasting a QR image on top of the placeholder in Canva, Acrobat or Illustrator. The dashed box stays in the file underneath, sizes drift and the master can stop working with the script. Mistake: giving the agenda links in the wrong order. The script prints each label next to its module size; check them.

## Source and review

Source: the masters as converted to placeholders on 2026-12-01 at Kaelyn's request, keeping each QR code's approved position, size, error correction and style from the earlier sign procedures. Executed test the same day: every master was filled with public test links. Each QR code decoded to its link and sat within 0.3 pt of its documented position and size; the OneTap code matched the approved sign's position, size and icon. A 300 dpi comparison with each master differed only inside the QR tiles. Missing links and a non-placeholder input (an unconverted Treatments sign, and an already-filled sign) both stopped with the messages above. Later that day the four Treatments signs, whose placeholders came from another source, were converted: each placeholder was moved into its own layer unchanged (a full-page 300 dpi comparison with the original showed no difference) and recorded for the script. Filled with test links, each decoded to its link at the position and size in the table above, with no change outside the QR tile. Proposed subject reviewer: Kaelyn. GitHub approval doesn't authorize a print order.
