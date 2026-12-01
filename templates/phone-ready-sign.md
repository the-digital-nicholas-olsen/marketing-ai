# Phone-ready copy of a QR sign

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-12-01 after the Scottsdale and Miami signs displayed incorrectly on phones. Review required.

Use this after building any QR sign from a master PDF: the [consent QR sign](vis-consent-qr-sign.md), the [OneTap registration QR sign](onetap-registration-qr-sign.md) or the [Accelerate raffle QR sign](accelerate-raffle-qr-sign.md). It makes the copy people open on a phone. The sign you built stays the print file.

## Why signs break on phones

The sign masters were saved from Chrome ("Save as PDF"). Their text is stored as Type3 glyph drawings, and parts of the consent signs use soft-mask transparency for shadows. Until 2026-12-01 the raffle master also had an added font with an invalid header; the master has since been repaired. Desktop PDF viewers cope with all of this. Phone previewers (Teams, Outlook, iPhone Files and Mail, many Android viewers) often don't, so the same file looks right on a computer and broken on a phone: letters missing, misplaced or in a substitute font, or shadows drawn as solid gray boxes.

The phone-ready copy is the finished sign rendered at 300 dpi and saved as one image. A phone has nothing left to misread. Editing the master can't fix this, because the masters are the approved design.

## Which file goes where

| File | Use it for |
|---|---|
| `<sign>.pdf` (built from the master) | The printer, and anyone viewing on a computer |
| `<sign>-phone.png` | Teams, texts and email to people who will open it on a phone |
| `<sign>-phone.pdf` | When someone needs a PDF they'll open on a phone |

Keep all three in the event's work folder, not in Git. Never send a phone-ready copy to the printer in place of the print file.

## Inputs

- **The finished sign PDF,** already built, compared with its master and decoded. If the sign isn't finished, finish it first.
- **Node.js and the npm `mupdf` package,** to run the script below.

## Procedure

1. **Set up once.** In the same folder as the sign script, save the script below as `make-phone-ready.mjs`, then run `npm install mupdf`.
2. **Make the copies.**

   ```bash
   node make-phone-ready.mjs "<sign>.pdf"
   ```

   It writes `<sign>-phone.pdf` and `<sign>-phone.png` next to the sign. It reports how many fonts it repaired. With the current masters that is 0; a 1 means the sign was built from an old, unrepaired master, so tell Kaelyn.
3. **Check the size.** The script prints it. Both copies must be one US Letter page, 612 x 792 pt, rendered at 2550 x 3300 px.
4. **Compare and decode.** Open the PNG beside the print PDF on a computer. They must match: same text, same font, same shadows. Then decode the QR code in the PNG. It must be the sign's link exactly.
5. **Open it on a phone.** A person opens the phone-ready PNG and PDF on a phone and checks they look like the print file. The phone scan of the proof that each sign procedure asks for is still needed.

Stop if the script reports `A font didn't load`. Don't share a copy drawn with a substitute font. Send the message to Kaelyn; the master needs fixing.

## Script

The script renders with MuPDF, which draws the Chrome-made text and shadows correctly. Before rendering it repairs, in memory only, any embedded font with an impossible header value, the defect the raffle master had until 2026-12-01. The print file isn't changed.

```js
// Usage: node make-phone-ready.mjs <sign.pdf>
// Writes <sign>-phone.pdf and <sign>-phone.png next to the sign. Needs: npm install mupdf
import * as mupdf from 'mupdf';
import {readFileSync, writeFileSync} from 'node:fs';

const [input] = process.argv.slice(2);
if (!input || !/\.pdf$/i.test(input)) throw new Error('Give the finished sign PDF');
const base = input.replace(/\.pdf$/i, '');
const doc = new mupdf.PDFDocument(readFileSync(input));
if (doc.countPages() !== 1) throw new Error('Expected a one-page sign');

// Repair, in memory only, an embedded font whose header has an impossible offset size
// (the raffle master had one until 2026-12-01). Strict readers, including many phone previewers, reject it.
let repaired = 0;
for (let i = 1; i < doc.countObjects(); i++) {
  const obj = doc.newIndirect(i, 0).resolve();
  if (!obj.isDictionary()) continue;
  const file = obj.get('FontFile3');
  if (file.isNull()) continue;
  const font = Buffer.from(file.readStream().asUint8Array());
  if (font[0] === 1 && (font[3] < 1 || font[3] > 4)) { font[3] = 4; file.writeStream(font); repaired++; }
}

// Render at 300 dpi on white. Stop if any font fails to load, rather than draw a substitute.
const messages = [];
const keep = {warn: console.warn, error: console.error, log: console.log, stderr: process.stderr.write};
for (const k of ['warn', 'error', 'log']) console[k] = (...a) => messages.push(a.join(' '));
process.stderr.write = chunk => { messages.push(String(chunk)); return true; };
let pix;
try {
  pix = doc.loadPage(0).toPixmap(mupdf.Matrix.scale(300 / 72, 300 / 72), mupdf.ColorSpace.DeviceRGB, false, true);
} finally {
  Object.assign(console, {warn: keep.warn, error: keep.error, log: keep.log});
  process.stderr.write = keep.stderr;
}
const fontProblems = messages.filter(m => /font/i.test(m));
if (fontProblems.length) throw new Error(`A font didn't load, so the copy would use a substitute:\n${fontProblems.join('\n')}`);
writeFileSync(`${base}-phone.png`, pix.asPNG());

// Put that image on a page the same size as the sign. No fonts, masks or blending remain.
const [x0, y0, x1, y1] = doc.loadPage(0).getBounds();
const w = x1 - x0, h = y1 - y0;
const out = new mupdf.PDFDocument();
const resources = out.addObject({XObject: {I0: out.addImage(new mupdf.Image(pix))}});
out.insertPage(-1, out.addPage([0, 0, w, h], 0, resources, `q ${w} 0 0 ${h} 0 0 cm /I0 Do Q`));
writeFileSync(`${base}-phone.pdf`, out.saveToBuffer('compress,garbage').asUint8Array());
console.log(`${w} x ${h} pt, ${pix.getWidth()} x ${pix.getHeight()} px, fonts repaired: ${repaired}: ${base}-phone.pdf, ${base}-phone.png`);
```

## Good result and common mistake

Good: a consent sign whose `-phone.png` matches the print PDF, decodes to that event's consent form, and opens cleanly on a phone.

Mistake: sending the print PDF to the team chat because it "looks fine". It looks fine on a computer. Mistake: rebuilding the sign in another tool to make it phone-friendly, which changes the approved design. Mistake: printing from the phone-ready PDF, which is an image and won't print as sharply as the print file.

## Source and review

Source: the Scottsdale and Miami Accelerate 2026 signs, which looked correct on a computer and broken on a phone. Inspection on 2026-12-01 found Type3 fonts in all four masters (both consent signs, OneTap and raffle, all saved from Chrome), soft-mask shadows in both consent masters, and an invalid font header in the raffle master. Renderers were compared on all four: MuPDF and PDFium substituted a font on the unrepaired raffle master, and pdf.js drew the consent shadow as a gray box. MuPDF with the font repair rendered all four correctly. The raffle master in OneDrive was then repaired the same way (original kept in `_Backups`); signs built from it with `swap-raffle-qr.mjs` render pixel-identical to before, and PDFium now draws its font correctly.

Executed test: the script ran on all four masters and on the Miami Vision and Aesthetics consent signs. Each copy was one 612 x 792 pt page at 2550 x 3300 px, contained one image and no fonts or transparency, and its QR decoded to the sign's link. With the repair turned off, the raffle master stopped with `A font didn't load`, as intended. Not yet opened on a phone. Proposed subject reviewer: Kaelyn.

The `mupdf` npm package is licensed under AGPL-3.0. Running it locally to make these files is fine; check with the maintainer before building it into a hosted tool.
