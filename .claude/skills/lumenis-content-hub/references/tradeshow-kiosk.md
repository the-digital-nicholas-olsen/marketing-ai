# Trade show brochure kiosk

Owner: Kaelyn Gray (Vision event marketing).
Proposed reviewer: Nicholas Olsen.
Status: draft, written 2026-12-15. It comes from the kiosk folder's own `README.md` and from one brochure swap made on 2026-12-15: the Digital Duet SLT patient brochure, PB-00076030, from Rev A to Rev B.

## What it is

The Vision brochure kiosk is an offline touch-screen menu used at trade shows. A visitor taps a product, reads its brochure on the screen, and taps **Download brochure** to get a QR code. The QR code opens a HubSpot sign-up page on their phone, which then gives them the PDF. The kiosk itself never needs the internet.

It lives in its own folder, `Lumenis Vision Kiosk`, in Kaelyn's OneDrive under `Desktop/Sales Materials & Prints`. That folder's `README.md` has the full setup: the kiosk computer, the QR link and the HubSpot page. This page covers only how the kiosk fits the content hub.

## The kiosk counts as a copy of a brochure

The kiosk holds its own copies of the brochures, so it is one more place to update when a brochure gets a new revision. Each product has at most one practice (B2B) and one patient (B2C) brochure, copied from the Eye Care library.

- Use the **digital** PDF, not the print file. The kiosk shows it on a screen, and the visitor downloads it.
- Name the copy `<Product> B2B|B2C <subject> Brochure <Control ID> Rev <X>.pdf`, so the revision shows in the file name.
- The kiosk isn't in the Content Library Catalog or Placements sheets. Don't add a Placements row for it unless the hub owners decide to track it.

## Swap in a new revision

1. Copy the new digital PDF from the product's OneDrive patient or practice folder into the kiosk's `brochures` folder, named as above.
2. Delete the old revision's copy from `brochures`. It's only a copy; the original stays in OneDrive's archive folder.
3. In `products.js`, change the product's `b2b` or `b2c` line to the new file name.
4. In a terminal in the kiosk folder, run `node build-pages.js`. It rebuilds every brochure's page images and `pages/pages.js`. It needs Node.js and Poppler (`pdfinfo`, `pdftoppm`). Check that the new file is listed with `OK` and that no line says `MISSING`.
5. Open the first page image in the new `pages/<file-name>` folder and check that it is the new revision.
6. If the kiosk computer has its own copy of the folder (for example `C:\Kiosk`), copy the updated folder over it. That copy doesn't update itself.
7. If the brochure PDFs have been uploaded to HubSpot for the phone download, replace the file there too, so a visitor gets the same revision they saw on the kiosk.

## Open items

- 2026-12-15: the brochure PDFs aren't in HubSpot yet, so step 7 has not been run.
