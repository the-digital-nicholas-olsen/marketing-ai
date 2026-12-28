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

The kiosk holds its own copies of the brochures, so it is one more place to update when a brochure changes. Every new brochure revision processed through the content hub checks the kiosk: does it hold the older revision? A brand-new brochure doesn't trigger this check. Because the kiosk isn't in the Catalog, this check is the only thing that catches a stale kiosk copy. Each product has at most one practice (B2B) and one patient (B2C) brochure, copied from the Eye Care library.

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
6. Get the change onto every kiosk computer (see [Put the kiosk on another computer](#put-the-kiosk-on-another-computer)). A computer with the shared OneDrive folder picks it up by itself when it next has internet. A computer with its own copy (for example `C:\Kiosk`) needs the whole updated folder copied over it, including `pages`.
7. Put the same PDF in HubSpot for the phone download, so a visitor gets the revision they saw on the kiosk (see [The phone download](#the-phone-download-hubspot)). Upload it with `hs filemanager upload` to the `vision-tradeshow-kiosk-brochures` folder. Fetch it back and compare checksums, and check that its public `hubfs` address opens the PDF. For a new revision, change the file name in the page source's `BROCHURES` list, paste the whole source into the page's Custom HTML module, and publish.
   - **Delete the old file only if you uploaded it.** Once the page is live with the new file, move the old revision's PDF to HubSpot's trash (File Manager, the file's **More** menu, **Move to trash**; it can be restored for 30 days). Leave a file someone else uploaded, because they may use it elsewhere. Also leave a file that another product's `BROCHURES` entry still uses. For example, the combined OptiLIGHT-OptiPLUS practice brochure stays while OptiPLUS uses it. HubSpot's trash dialog says whether live content uses the file; if it says the file is in use, stop and check. Rule set by Kaelyn Gray on 2026-12-16.
   - **How to tell who uploaded it.** HubSpot's file details show when a file was created, not who uploaded it. Match the **Created** time against the upload record in the kiosk folder's `hubspot/handoff.md`. Uploads made with `hs filemanager upload` from the editor's computer use the editor's account. If you can't match it, ask before deleting.
   - Use File Manager's **Replace** only with a reason. It keeps the old file name and address, so the name no longer shows the revision.

## Before & After photos

The kiosk menu has a **Before & after photos** bar, and each product with photos has a button for them. Both open a gallery with one tab per product; tapping a pair enlarges it. Added 2026-12-28 at Kaelyn Gray's request. The photos are in the kiosk's `before-after` folder, and `before-after.js` holds each pair's product, caption, credit and source piece, plus a blurb for each product.

**Which photos may go on the kiosk**

- Use only photos printed in a current, customer-facing Lumenis piece with a Control ID. Read the piece's last page first: a piece marked for internal use can't be shown at a booth. For example, the OptiLIGHT Aesthetics Casebook (PB-00006020 Rev B) says "Document is for internal purposes only and not to be distributed." Use the one-pagers PB-00054840 Rev A and PB-00054850 Rev A instead.
- Being printed in a piece isn't proof of patient consent for a kiosk. If a photo's use is in doubt, or it comes from anywhere other than a printed piece, get clearance before adding it.
- Copy the credit and the after label (treatment count or time) as printed. Don't add a result claim.
- Every pair shows with "Results shown are from actual patients. Individual results will vary."
- Leave out a case when two pieces disagree about it (treatment count or device), and tell the owners of both pieces.
- **OptiLIGHT photos show the optional aesthetic upgrade, not dry eye treatment.** Keep them apart from dry eye wording, as the [OptiLIGHT regulatory page](../../../../assets/regulatory/optilight.md) requires. The blurb above the photos says so. Keep that sentence.

- Don't use a piece with no Control ID, a slide deck or a design source file. Those photos may be uncleared, and some show uncovered eyes.
- Before adding a pair, check that the same patient isn't already on the kiosk from another piece.

**The blurb above each product's photos**

Every product with photos has a blurb in the `notes` list in `before-after.js`. It has two parts:

- `about`: one or two short sentences on what the device does, using only wording the product's page in [assets/regulatory](../../../../assets/regulatory/README.md) supports. Regulatory reviews new or changed wording.
- `warnings`: the warnings or risk information copied from a current printed piece, not shortened. Add "Rx only" only when the piece or the user manual supports it.

| Product | Warnings copied from |
|---|---|
| OptiLIGHT (aesthetic upgrade) | PB-00054840 Rev A |
| OptiLIFT | PB-00086630 Rev A |
| OptiPLUS | PB-00077490 Rev B |
| UltraPulse Alpha | PB-00054900 Rev A |
| triLIFT 2.0 | PB-00093456 Rev A |

When one of these pieces is revised, check the kiosk's warnings against the new revision.

**Add or replace a pair**

1. Render the PDF page as a picture (for example with `pdftoppm`) and crop the photos from it. Don't pull images out with a tool such as `pdfimages`: eye bars are often drawn on top of the photo, so the extracted image can show the patient's eyes.
2. Save the crops in `before-after` as `<name>-before.jpg` and `<name>-after.jpg`.
3. Copy a line in `before-after.js` and change the product `id`, file name, caption, credit and source. A product with no lines has no tab. A product's first pair also needs a blurb.
4. Open the kiosk in Edge or Chrome and check the tab, the enlarged pair and the credit against the printed piece.

If the source piece isn't available or its last page can't be checked, don't add the photos. When a source piece is revised or archived, search `before-after.js` for its Control ID and update or remove those pairs in the same pass as the brochure swap.

## The phone download (HubSpot)

Each QR code opens one HubSpot landing page, built with the `lumenis-hubspot-landing-page` skill. The visitor fills in a short form once, and the page then lists every brochure on the kiosk, each product with a **For practices** and a **For patients** download button. The product they scanned comes first. **Standard order:** on the kiosk and the phone page, every product lists **For practices** on the left and **For patients** on the right. The scanned audience doesn't change this order. Set by Kaelyn Gray on 2026-12-16. The phone remembers the visit, so a later scan on the same phone goes straight to the list; that second scan makes no new form submission.

- **Evergreen, on purpose.** The page, its form and its address carry no show or quarter: `information.lumenis.com/vis-us-tradeshow-kiosk-brochure-download`, and every QR link carries `utm_campaign=vis-us-tradeshow-kiosk-brochure-download`. The kiosk works at any show without changes, and the printed or on-screen QR codes never point at a dead page. This is an exception to the `VIS-US-<campaign>-<Qn YYYY>` naming in `scripts/name.mjs`, decided by Kaelyn on 2026-12-15. Don't clone a new page per show.
- **Which PDF.** The QR link sends the product as `utm_content` (the product `id` in the kiosk's `products.js`) and the audience as `utm_term` (`b2b` for practices, `b2c` for patients); the page uses the product for the heading, the colour and which product comes first, and the form records both. The page source's `BROCHURES` list maps each product `id` to a B2B and a B2C file name in the `vision-tradeshow-kiosk-brochures` File Manager folder. Keep the `id` values the same in both places, and keep `BROCHURES` matching the kiosk's brochures.
- **Page wording.** Before submit: "Enter your information once to download any Lumenis Vision brochure to your phone." After submit: "Thank you. Your brochures are below." Written to the corporate brand voice (second person, sentence case, one short line) and the `copy-clarity-gate` skill.
- **Saving to the phone.** HubSpot serves File Manager PDFs to open in the browser, with no setting that forces a download, so a plain link only opens the PDF. Each button fetches the PDF and hands it to the phone as a file with a readable name (for example "Lumenis OptiLIFT brochure for patients.pdf"), and falls back to opening it. Phones may still open it, so the top of the list tells visitors how to save: "To save a brochure to your phone: press and hold its button, then tap Download Linked File. On Android, tap Download link." (Kaelyn, 2026-12-15, after a phone test where the PDF opened but wouldn't save.)
- **New-editor form.** The form was built in HubSpot's new form editor. It runs in its own frame, and the old embed's `onFormSubmitted` callback never runs for it, so the page never learns the form was sent. Embed it with the portal's `forms/embed/<portal>.js` script and an `hs-form-frame` element, and listen on `window` for `hs-form-event:on-submission:success` (the embed fires it on the frame's container and it bubbles up). Found 2026-12-15 when a phone test submitted the form but no download appeared.
- **Show tagging is optional.** `showName` in `products.js` fills the hidden Event Name field when it is set. Left blank, leads are tagged only by the evergreen campaign.
- **Consent text.** The page shows this, word for word, in small type right under the form's submit button. It is hidden after submit, with the rest of the form. "Lumenis Privacy Policy" links to the Lumenis privacy statement, as the page footer does:

  > By submitting this form, I agree that Lumenis and its affiliates may send me marketing and promotional communications, including email, about their products, services and events. I may withdraw my consent at any time by using the unsubscribe link in any email or by contacting Lumenis. My information will be handled in accordance with the Lumenis Privacy Policy.

  Wording set by Kaelyn on 2026-12-15. A brochure page has no treatment, so the treatment sign-up version's sentence "My consent is not a condition of receiving a demonstration treatment." is left out.
- **HubL:** `{#` anywhere in the Custom HTML source starts a HubL comment and cuts the module off. Keep a space after `{` in CSS.
- **Pasting the source:** the module's code box takes the whole file. Read it back from the editor and compare a checksum with the local file before publishing.
- **Check after a change:** open the live page once for each product and audience with the kiosk's own link, and check the heading, that the scanned product comes first in the list, and that every product shows practices on the left and patients on the right. Then scan a code on the kiosk screen with a phone, submit the form and download a brochure. In a desktop browser, clear the site's stored data (or use a private window) to see the form again.

### Optional: track brochure taps (not built)

Not on the page today. Considered 2026-12-15 and left for later. If the team wants to know which brochures each visitor takes, the page could record each button tap:

- **Per person, in HubSpot:** an event on the contact's activity timeline with the product, practice or patient, and device type. HubSpot custom behavioral events need Marketing Hub Enterprise; on Professional, a tracked page view per tap gives a similar timeline entry. Later scans still count toward the same contact, because the phone is remembered after the first form.
- **Totals, in Google Analytics:** a "brochure tap" event with the same details, sent through the page's existing Google Tag Manager setup.
- **Device on the contact:** a hidden form field filled with the device type. This needs a contact property, created by marketing operations so it doesn't duplicate an existing one.

What it can't tell: the exact phone model (phones no longer share it with websites), and whether a file actually saved, because press and hold, then Download Linked File, happens in the phone's own menu. It counts taps, not saved files. Visitors who decline cookies in the privacy banner aren't tracked, so counts run low.

## Put the kiosk on another computer

The kiosk is a whole folder, about 50 MB, not one file: `index.html` alone opens to an empty menu. That is too big to email, so share it one of two ways. Which one depends on whether the kiosk computer can sign in to OneDrive with a Lumenis account.

**If it can sign in: share the OneDrive folder (updates arrive by themselves).**

1. On the editor's computer, right-click the `Lumenis Vision Kiosk` folder, choose **Share**, and give the kiosk's account **Can view**. Only the editor changes brochures or `products.js`.
2. On the kiosk computer, open OneDrive on the web, go to **Shared**, and choose **Add shortcut to My files** on the folder.
3. In File Explorer, right-click the folder and choose **Always keep on this device**. Without this, OneDrive may keep only placeholders and the kiosk breaks once Wi-Fi is off.
4. Start the kiosk from that folder, not from a copy (the kiosk-mode command is in the folder's `README.md`).

Changes reach the kiosk computer within a minute or so whenever it is online. Offline, it keeps the last version it received. The open kiosk picks up changes on its own: after 2 minutes without a touch (`idleSeconds` in `products.js`) it reloads to the menu, which re-reads the brochures and settings. After a rebuild, let OneDrive finish syncing before anyone uses that kiosk, or a brochure may briefly show as a plain PDF.

**If it can't sign in: send a copy (update it by hand).**

- **Download link:** share the folder with **Anyone with the link can view** and send the link. On the kiosk computer, download it as a zip and extract it to its own drive, for example `C:\Kiosk`. This option exists only if the organization allows "Anyone" links.
- **USB stick:** copy the folder to the kiosk computer's own drive.

This copy never updates itself. After each change, send it again and replace the whole folder, including `pages`.

## If a brochure shows without zoom, or too close

That is the plain-PDF fallback: the kiosk found no page images for that file.

- **Page images not built,** or `products.js` names a file the last build didn't include: run `node build-pages.js` again.
- **Kiosk window open from before a rebuild:** the kiosk re-reads the image list once before falling back, and reloads itself after 2 minutes without a touch. To fix it at once, press F5 or close and reopen `index.html`.
- **Kiosk computer's own copy is out of date:** copy the folder over again, including `pages`.
- **Opened in an AI client's built-in browser pane as a local file:** that pane doesn't load the kiosk's local scripts, so neither the product list nor the page images load. Test in Edge or Chrome, or through a local web server.

## Ideas to improve it (not built)

Suggested 2026-12-15, after the first phone test. None of these are on the kiosk or the page yet. Most useful first.

**For the visitor**

1. **Email the brochures after the form.** A HubSpot follow-up email with every download link avoids the press-and-hold step, and the visitor can open the files later, away from weak show-floor signal. The same workflow can alert the rep and tag the lead for the show. Marketing operations approves the email and who is notified.
2. **Shorten the form.** It asks for 9 fields (name, email, phone, country, practice, position, specialty, postal code). Confirm with marketing operations which ones Salesforce routing needs, and let HubSpot skip fields it already knows for a returning contact.
3. **Match the submit button to the brand.** The form's button is blue with rounded corners; the corporate brand system calls for black, square-cornered, all-caps buttons. Change it in the form's Style settings, not the page code.
4. **Use smaller PDFs.** The UltraPulse Alpha practice brochure is about 8.5 MB, and the triLIFT practice brochure is the print file (about 3.4 MB). Smaller digital versions download faster on a busy show floor.

**At the booth**

5. **Put up a printed backup sign.** One QR code to the same page works when the kiosk screen is busy or down. Use the QR sign masters and fill script in [QR placeholder masters](../../../../templates/qr-placeholder-masters.md).
6. **Set `showName` at each show.** It costs nothing and shows which show each lead came from; without it every lead is tagged only as the kiosk.

**Upkeep**

7. **Keep one brochure list.** The kiosk's `products.js` and the page source's `BROCHURES` list the same files, so a new revision means two edits and a paste. A small script could build the page's list from `products.js`.
8. **Publish the page without copy and paste.** The page is one Custom HTML module, so every change is pasted by hand. As a coded HubSpot module uploaded with `hs upload`, updates can be published directly, and the brochure list could become module fields anyone edits in HubSpot.
9. **Let the remembered visit expire.** After one submission a phone skips the form for good, so a booth tablet used once for a test never shows the form again. An expiry of about 30 days avoids that.

Also: [brochure-tap tracking](#optional-track-brochure-taps-not-built) above, and the open items below.

## Open items

- 2026-12-28: the Before & After section was tested in a browser on the editor's computer in landscape and portrait, not on a kiosk touch screen. Patient consent records for the photos were not reviewed.
- 2026-12-28: regulatory hasn't reviewed the five product blurbs. "Rx only" on OptiLIFT and triLIFT comes from their user manuals, not from the pieces their warnings were copied from.
- 2026-12-28: a few photos are printed without an eye bar (three UltraPulse cases with closed eyes in PB-00054900 Rev A, and the OptiPLUS case in PB-00077490 Rev B). Confirm they are cleared for a public screen.
- 2026-12-28: two brochure conflicts need the product owners. One case is printed as "After 3 treatments" in PB-00093457 Rev A and "After 5 sessions" in PB-00093456 Rev A, so it is off the kiosk. Another is printed as a triLIFT result in PB-00093457 Rev A and an OptiLIFT result in PB-00088980 Rev B; the kiosk shows it under OptiLIFT only.
- 2026-12-28: Digital Duet & Trio has no before and after photos on the kiosk.
- 2026-12-16: the OptiLIGHT brochures on the kiosk are now OptiLIGHT only. The patient brochure is PB-00032060 Rev C (web) and the practice brochure is PB-00029930BE Rev C (A4 digital). The combined OptiLIGHT-OptiPLUS practice brochure (PB-00070000 Rev A) stays as OptiPLUS's practice brochure. The kiosk now holds 12 brochure files. The same day, both new PDFs were uploaded to HubSpot and checked against the kiosk copies, the page's `BROCHURES` list was changed to them, and the page was published. On the live page, OptiLIGHT's practice and patient buttons give the new files and OptiPLUS's practice button still gives the combined brochure.
- 2026-12-15: all 11 kiosk brochures are in HubSpot and the page is live. All 12 links (6 products, practice and patient) were checked on the live page, and a phone test passed: QR scanned, form submitted, brochure list shown and a brochure saved to the phone. Still to check: whether the submission reaches Salesforce with the right product and show values (ask marketing operations before more test submissions, so a test lead notifies no one).
- 2026-12-15: the consent text above is on the page, but the HubSpot form itself still has no reCAPTCHA, consent checkbox or privacy-policy setting, like the form it was cloned from, so HubSpot shows review warnings. Confirm with marketing operations whether the page text is enough.
- 2026-12-15: the triLIFT practice brochure on the kiosk is the print PDF (no digital version exists yet). Swap in the digital PDF when there is one.
- Pinch-to-zoom was built for touch screens but tested only with a mouse; check it on the kiosk's touch screen before a show.
- 2026-12-15: the idle reload was tested in a browser on the editor's computer, not on a kiosk computer. Sharing the kiosk through a synced OneDrive folder hasn't been tried on a kiosk computer yet, and it isn't confirmed whether "Anyone with the link" sharing is allowed.
