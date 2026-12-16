# Trade show brochure kiosk

Owner: Kaelyn Gray (Vision event marketing).
Proposed reviewer: Nicholas Olsen.
Status: draft, written 2026-12-15. It comes from the kiosk folder's own `README.md` and from the kiosk work done on 2026-12-15: one revision swap (the Digital Duet SLT patient brochure, PB-00076030, Rev A to Rev B), one new brochure (the triLIFT practice brochure, PB-00093456 Rev A), and the zoomable page viewer.

## What it is

The Vision brochure kiosk is an offline touch-screen menu used at trade shows. A visitor taps a product, reads its brochure on the screen, and taps **Download brochure** to get a QR code. The QR code opens a HubSpot sign-up page on their phone, which then gives them the PDF. The kiosk itself never needs the internet.

It lives in its own folder, `Lumenis Vision Kiosk`, in Kaelyn's OneDrive under `Desktop/Sales Materials & Prints`. That folder's `README.md` has the full setup: the kiosk computer, the QR link and the HubSpot page. This page covers how the kiosk fits the content hub and how to keep its brochures current.

## How it shows brochures

The kiosk shows page images, not the PDFs, so it can zoom smoothly with no PDF viewer and no internet. The script `build-pages.js` in the kiosk folder makes them from the PDFs listed in `products.js`, into the `pages` folder.

- Each brochure opens zoomed out, with a whole spread on screen and every page at the same scale.
- Pages sit side by side like the printed piece: tall tri-fold panels three across; letter or A4 pages as facing pages, with the cover and back page on their own; pages that are already spreads one at a time.
- Print files are trimmed to the page, so bleed and crop marks don't show.
- Visitors drag to move around, and pinch, double-tap or use the **− / Fit / +** buttons to zoom (up to 5×).
- A brochure with no page images still shows, as a plain PDF fitted to the screen, without the zoom controls.

## The kiosk counts as a copy of a brochure

The kiosk holds its own copies of the brochures, so it is one more place to update when a brochure changes. Each product has at most one practice (B2B) and one patient (B2C) brochure, copied from the Eye Care library.

- Use the **digital** PDF when one exists. The kiosk shows it on a screen, and the visitor downloads it.
- If a piece has no digital version, the print PDF may go on the kiosk when the person asking approves it. The page build trims its bleed and crop marks. Record the exception on the Catalog row, as for Modus.
- Name the copy `<Product> B2B|B2C <subject> Brochure <Control ID> Rev <X>.pdf`, so the revision shows in the file name. A copy of an already-filed OneDrive file can keep its OneDrive name.
- The kiosk isn't in the Content Library Catalog or Placements sheets. Don't add a Placements row for it unless the hub owners decide to track it.

## Add a brochure or swap in a new revision

1. Copy the PDF from the product's OneDrive patient or practice folder into the kiosk's `brochures` folder, named as above. Compare checksums so you know the copy is exact.
2. For a new revision, delete the old revision's copy from `brochures`. It's only a copy; the original stays in OneDrive's archive folder.
3. In `products.js`, set the product's `b2b` or `b2c` line to the file name. A product with both shows a **For practices / For patients** switch.
4. In a terminal in the kiosk folder, run `node build-pages.js`. It needs Node.js and Poppler (`pdfinfo`, `pdftoppm`); the kiosk computer needs neither. It takes about 30 seconds. Check that every brochure is listed with `OK` and that no line says `MISSING`.
   - It builds into `pages.new` and swaps it in at the end, so it is safe to run while the kiosk is open. If it stops with an error, the old `pages` folder is untouched.
   - It retries when OneDrive briefly locks a PDF while syncing, which can make `pdfinfo` return nothing.
5. Open the kiosk and check the brochure: it opens in the zoom viewer (with the **− / Fit / +** buttons), the pages sit side by side as expected, and it is the new revision.
6. If the kiosk computer has its own copy of the folder (for example `C:\Kiosk`), copy the updated folder over it, including `pages`. That copy doesn't update itself.
7. If the brochure PDFs have been uploaded to HubSpot for the phone download, replace the file there too, so a visitor gets the same revision they saw on the kiosk.

## If a brochure shows without zoom, or too close

That is the plain-PDF fallback: the kiosk found no page images for that file.

- **Page images not built,** or `products.js` names a file the last build didn't include: run `node build-pages.js` again.
- **Kiosk window open from before a rebuild:** the kiosk re-reads the image list once before falling back, but closing and reopening `index.html` (or F5) is the sure fix.
- **Kiosk computer's own copy is out of date:** copy the folder over again, including `pages`.
- **Opened in an AI client's built-in browser pane as a local file:** that pane doesn't load the kiosk's local scripts, so neither the product list nor the page images load. Test in Edge or Chrome, or through a local web server.

## Open items

- 2026-12-15: the brochure PDFs aren't in HubSpot yet, so step 7 has not been run. The HubSpot page also needs a practice (B2B) link for triLIFT 2.0, which now has a practice brochure on the kiosk.
- 2026-12-15: the triLIFT practice brochure on the kiosk is the print PDF (no digital version exists yet). Swap in the digital PDF when there is one.
- Pinch-to-zoom was built for touch screens but tested only with a mouse; check it on the kiosk's touch screen before a show.
