# Phone-ready QR signs

Owner: Kaelyn (event logistics).
Status: draft procedure, written 2026-12-01 after the Scottsdale and Miami signs displayed incorrectly on phones. Review required.

Every QR sign built from a master is saved phone-ready, automatically. This covers the [consent QR signs](consent-qr-sign.md), the [OneTap registration QR sign](onetap-registration-qr-sign.md), the [Accelerate raffle QR sign](accelerate-raffle-qr-sign.md) (only when Kaelyn asks for one) and the [Treatment sign-up signs](qr-placeholder-masters.md#treatment-sign-up-signs). All of them are built with the shared [QR placeholder script](qr-placeholder-masters.md), which imports `make-phone-ready.mjs` (below) and runs it on the sign it just built. The result is **one PDF per sign**, and it's the only copy: the same file goes to phones, Teams, email and the printer.

## Sending an updated sign

For an Accelerate, Vonazon makes the raffle waiver graphic and the clinical consent forms, and the production company prints them (since 2026-12-29). This section is for signs marketing is asked to update itself.

When someone asks to update the consent forms or the OneTap form (or any of these signs) with new QR codes, send them **only the phone-ready PDF of each updated sign**. Don't send or keep a second version. One sign, one file.

## Why signs break on phones

The sign masters were saved from Chrome ("Save as PDF"). Their text is stored as Type3 glyph drawings, and parts of the consent signs use soft-mask transparency for shadows. Until 2026-12-01 the raffle master also had an added font with an invalid header; the master has since been repaired. Desktop PDF viewers cope with all of this. Phone previewers (Teams, Outlook, iPhone Files and Mail, many Android viewers) often don't, so the same file looks right on a computer and broken on a phone: letters missing, misplaced or in a substitute font, or shadows drawn as solid gray boxes.

A phone-ready sign is the finished sign rendered at 300 dpi and saved as a PDF holding one image. A phone has nothing left to misread, and 300 dpi is print resolution for these Letter-size signs. The masters stay as they are, because they're the approved design and the QR scripts edit them.

## Setup

Save the script below as `make-phone-ready.mjs` in the same folder as the sign scripts, and run `npm install mupdf qrcode` there. The sign scripts won't run without it.

## Check every sign

1. **Check the output line.** After the sign is built, the script prints `Phone-ready:` with the page size, pixel size and fonts repaired. The page must be US Letter, 612 x 792 pt, at 2550 x 3300 px. Fonts repaired is 0 with the current masters; a 1 means the sign was built from an old, unrepaired master, so tell Kaelyn.
2. **Compare and decode.** Follow the sign's own procedure: compare it with the master at 300 dpi and decode its QR code.
3. **Open it on a phone.** A person opens the sign on a phone and scans its QR code.

Stop if the script reports `A font didn't load`. Don't share a sign drawn with a substitute font. Send the message to Kaelyn; the master needs fixing.

To make a phone-ready version of a sign made some other way (not from a QR placeholder master), run `node make-phone-ready.mjs "<sign>.pdf"`. It replaces that file with its phone-ready version, so work on a copy, never on a master.

## Script

The script renders with MuPDF, which draws the Chrome-made text and shadows correctly. Before rendering it repairs, in memory only, any embedded font with an impossible header value, the defect the raffle master had until 2026-12-01.

```js
// Every QR sign script imports this and runs it on the sign it just built, so the sign
// it saves is already phone-ready. To flatten another one-page sign by hand:
//   node make-phone-ready.mjs <sign.pdf>
// The sign is replaced in place by its phone-ready version. Needs: npm install mupdf
import * as mupdf from 'mupdf';
import {readFileSync, writeFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';

export function makePhoneReady(sign) {
  if (!sign || !/\.pdf$/i.test(sign)) throw new Error('Give the finished sign PDF');
  const doc = new mupdf.PDFDocument(readFileSync(sign));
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
  if (fontProblems.length) throw new Error(`A font didn't load, so the sign would use a substitute:\n${fontProblems.join('\n')}`);

  // Replace the sign with that image on a page of the same size. No fonts, masks or blending remain.
  const [x0, y0, x1, y1] = doc.loadPage(0).getBounds();
  const w = x1 - x0, h = y1 - y0;
  const out = new mupdf.PDFDocument();
  const resources = out.addObject({XObject: {I0: out.addImage(new mupdf.Image(pix))}});
  out.insertPage(-1, out.addPage([0, 0, w, h], 0, resources, `q ${w} 0 0 ${h} 0 0 cm /I0 Do Q`));
  writeFileSync(sign, out.saveToBuffer('compress,garbage').asUint8Array());
  return `Phone-ready: ${w} x ${h} pt, ${pix.getWidth()} x ${pix.getHeight()} px, fonts repaired: ${repaired}: ${sign}`;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  console.log(makePhoneReady(process.argv[2]));
}
```

## Good result and common mistake

Good: someone asks to update the Miami consent forms with new QR codes and receives two PDFs, one per sign, each phone-ready, each decoding to its own form.

Mistake: sending a second, non-phone copy "for the printer". The phone-ready PDF is the printer's file too. Mistake: running `make-phone-ready.mjs` on a master, which flattens it and stops the QR scripts from working. Mistake: rebuilding a sign in another tool to make it phone-friendly, which changes the approved design.

## Source and review

Source: the Scottsdale and Miami Accelerate 2026 signs, which looked correct on a computer and broken on a phone, and Kaelyn's instructions on 2026-12-01 that every QR update is delivered as one phone-ready PDF. Inspection that day found Type3 fonts in all four masters (both consent signs, OneTap and raffle, all saved from Chrome), soft-mask shadows in both consent masters, and an invalid font header in the raffle master. Renderers were compared on all four: MuPDF and PDFium substituted a font on the unrepaired raffle master, and pdf.js drew the consent shadow as a gray box. MuPDF with the font repair rendered all four correctly. The raffle master in OneDrive was then repaired the same way and the faulty original removed; signs built from it render pixel-identical to before, and PDFium now draws its font correctly.

Executed test: each sign script, as written in its template, built a sign from its master and saved it phone-ready: one 612 x 792 pt page at 2550 x 3300 px, one image, no fonts or transparency, and a QR code that decoded to the link given. With the font repair turned off, the unrepaired raffle master stopped with `A font didn't load`, as intended. Not yet opened on a phone. Proposed subject reviewer: Kaelyn.

Not covered: the [agenda table tent](accelerate-agenda-table-tent.md) is a Vistaprint print file with overprint checks, so it isn't flattened.

The `mupdf` npm package is licensed under AGPL-3.0. Running it locally to make these files is fine; check with the maintainer before building it into a hosted tool.
