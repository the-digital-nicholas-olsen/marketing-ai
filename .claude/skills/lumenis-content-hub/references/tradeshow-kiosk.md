# Trade show brochure kiosk

Owner: Kaelyn Gray (Vision event marketing).
Proposed reviewer: Nicholas Olsen.
Status: draft, written 2026-12-15. It comes from the kiosk folder's own `README.md` and from the kiosk work done on 2026-12-15: one revision swap (the Digital Duet SLT patient brochure, PB-00076030, Rev A to Rev B), one new brochure (the triLIFT practice brochure, PB-00093456 Rev A), and the zoomable page viewer.

## What it is

The Vision brochure kiosk is an offline touch-screen menu used at trade shows. A visitor taps a product, reads its brochure on the screen, and taps **Download brochure** to get a QR code. The QR code opens a HubSpot sign-up page on their phone, which then gives them the PDF. The kiosk itself never needs the internet.

It lives in its own folder, `Lumenis Vision Kiosk`, in the Vision team's Internal Working Files under `2027/2027 Campaigns/Content - Vision Tradeshow Kiosk - 2027`. It moved there from Kaelyn's `Desktop/Sales Materials & Prints` on 2026-12-31. A kiosk computer that was given access to the old folder needs the new one shared with it. That folder's `README.md` has the full setup: the kiosk computer, the QR link and the HubSpot page. This page covers how the kiosk fits the content hub and how to keep its brochures current.

## How it shows brochures

The kiosk shows page images, not the PDFs, so it can zoom smoothly with no PDF viewer and no internet. The script `build-pages.js` in the kiosk folder makes them from the PDFs listed in `products.js`, into the `pages` folder.

- Each brochure opens zoomed out, with a whole spread on screen and every page at the same scale.
- Pages sit side by side like the printed piece: tall tri-fold panels three across; letter or A4 pages as facing pages, with the cover and back page on their own; pages that are already spreads one at a time.
- Print files are trimmed to the page, so bleed and crop marks don't show.
- Visitors drag to move around, and pinch, double-tap or use the **− / Fit / +** buttons to zoom (up to 5×).
- A brochure with no page images still shows, as a plain PDF fitted to the screen, without the zoom controls.

## The kiosk counts as a copy of a brochure

The kiosk holds its own copies of the brochures, so it is one more place to update when a brochure changes. Every new brochure revision processed through the content hub checks the kiosk: does it hold the older revision? A brand-new brochure doesn't trigger this check. Because the kiosk isn't in the Vision Content Library, this check is the only thing that catches a stale kiosk copy. Each product has at most one practice (B2B) and one patient (B2C) brochure, copied from the Eye Care library.

- Use the **digital** PDF when one exists. The kiosk shows it on a screen, and the visitor downloads it.
- If a piece has no digital version, the print PDF may go on the kiosk when the person asking approves it. The page build trims its bleed and crop marks. Record the exception on the Catalog row, as for Modus.
- Name the copy `<Product> B2B|B2C <subject> Brochure <Control ID> Rev <X>.pdf`, so the revision shows in the file name. A copy of an already-filed OneDrive file can keep its OneDrive name.
- The kiosk isn't in the Vision Content Library. Don't add a row or link for it unless the hub owners decide to track it.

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

## The phone download (HubSpot)

Each QR code opens one HubSpot landing page, built with the `lumenis-hubspot-landing-page` skill. The visitor fills in a short form once, and the page then lists every brochure on the kiosk, each product with a **For practices** and a **For patients** download button. The products follow the order of the kiosk's home page, and the scanned product's name shows in the heading (Kaelyn Gray, 2026-12-29). **Standard order:** on the kiosk and the phone page, every product lists **For practices** on the left and **For patients** on the right. The scanned audience doesn't change this order. Set by Kaelyn Gray on 2026-12-16. The phone remembers the visit for 30 days, so a later scan on the same phone goes straight to the list, and the page sends that request to HubSpot by itself (see [Repeat requests](#repeat-requests)).

- **Evergreen, on purpose.** The page, its form and its address carry no show or quarter: `information.lumenis.com/vis-us-tradeshow-kiosk-brochure-download`, and every QR link carries `utm_campaign=vis-us-tradeshow-kiosk-brochure-download`. The kiosk works at any show without changes, and the printed or on-screen QR codes never point at a dead page. This is an exception to the `VIS-US-<campaign>-<Qn YYYY>` naming in `scripts/name.mjs`, decided by Kaelyn on 2026-12-15. Don't clone a new page per show.
- **Which PDF.** The QR link sends the product as `utm_content` (the product `id` in the kiosk's `products.js`) and the audience as `utm_term` (`b2b` for practices, `b2c` for patients); the page uses the product for the heading and the colour, and the form records both. **The audience is the type of brochure, not who the visitor is.** Kiosk visitors are almost always practices; the patient brochures are there for education (Kaelyn Gray, 2026-12-29). Don't read `b2c` as a patient lead. Requests for practice and patient brochures both get PDM outreach (Kaelyn Gray, 2026-12-31); see [What PDMs receive](#what-pdms-receive). The page source's `BROCHURES` list maps each product `id` to a B2B and a B2C file name in the `vision-tradeshow-kiosk-brochures` File Manager folder. Keep the `id` values the same in both places, and keep `BROCHURES` matching the kiosk's brochures.
- **Page wording.** Before submit: "Enter your information once to download any Lumenis Vision brochure to your phone." After submit: "Thank you. Your brochures are below." Written to the corporate brand voice (second person, sentence case, one short line) and the `copy-clarity-gate` skill.
- **Saving to the phone.** HubSpot serves File Manager PDFs to open in the browser, with no setting that forces a download, so a plain link only opens the PDF. Each button fetches the PDF and hands it to the phone as a file with a readable name (for example "Lumenis OptiLIFT brochure for patients.pdf"), and falls back to opening it. Phones may still open it, so the top of the list tells visitors how to save: "To save a brochure to your phone: press and hold its button, then tap Download Linked File. On Android, tap Download link." (Kaelyn, 2026-12-15, after a phone test where the PDF opened but wouldn't save.)
- **New-editor form.** The form was built in HubSpot's new form editor. It runs in its own frame, and the old embed's `onFormSubmitted` callback never runs for it, so the page never learns the form was sent. Embed it with the portal's `forms/embed/<portal>.js` script and an `hs-form-frame` element, and listen on `window` for `hs-form-event:on-submission:success` (the embed fires it on the frame's container and it bubbles up). Found 2026-12-15 when a phone test submitted the form but no download appeared.
- **Set the show name before each show.** `showName` in `products.js` fills the hidden Event Name field, for example `Vision Expo 2027`. Agree the exact spelling with marketing operations. Then scan one QR code and check that its link contains `event_name=` and the show. Left blank, leads are tagged only by the evergreen campaign. After the show, set it to the next show or clear it. Two shows at once need two copies of the folder, because one folder holds one show name. This is step D11 (T-14, under **8. Digital Operations**) in the *TEMPLATE - Tradeshow (Tier 1)* sprint plan. The Tier 2 and Tier 3 templates don't have it, so add it by hand if the kiosk goes to one of those shows (Kaelyn Gray, 2026-12-31).
- **Consent text.** The page shows this, word for word, in small type right under the form's submit button. It is hidden after submit, with the rest of the form. "Lumenis Privacy Policy" links to the Lumenis privacy statement, as the page footer does:

  > By submitting this form, I agree that Lumenis and its affiliates may send me marketing and promotional communications, including email, about their products, services and events. I may withdraw my consent at any time by using the unsubscribe link in any email or by contacting Lumenis. My information will be handled in accordance with the Lumenis Privacy Policy.

  Wording set by Kaelyn on 2026-12-15. A brochure page has no treatment, so the treatment sign-up version's sentence "My consent is not a condition of receiving a demonstration treatment." is left out.
- **HubL:** `{#` anywhere in the Custom HTML source starts a HubL comment and cuts the module off. Keep a space after `{` in CSS.
- **Changing the page:** edit the readable source, `hubspot/brochure-page-module.html` in the kiosk folder, never the code in HubSpot. Run `node build-page.mjs brochure-page-module.html brochure-page-module.hubspot.html` in that folder and put the output in the module's code box. Before you start, check that the editor still holds the last published version. Afterwards, compare a checksum with the local file, reload the editor and compare again. **Update** publishes at once, with no confirmation, so get approval first. The live page can show the old version for about a minute.
- **Check after a change:** open the live page once for each product and audience with the kiosk's own link, and check the heading, that the products follow the kiosk's home page order, and that every product shows practices on the left and patients on the right. Then scan a code on the kiosk screen with a phone, submit the form and download a brochure. In a desktop browser, clear the site's stored data (or use a private window) to see the form again.

### Repeat requests

One form handles every request. A phone that already sent it skips it on the next scan, and the page sends the same form again by itself for the new product, using the answers kept on that phone. Changed 2026-12-31; it replaces a second, hidden repeat-request form.

- **What the phone keeps:** the visitor's form answers, for 30 days, in that browser only. A link on the page lets a different person clear them and enter their own details.
- **One request per product per phone.** Reloading the page, or scanning the same product's other audience, sends nothing new. So if someone scans both the practice and patient codes for one product, only the first scan is a form submission.
- **The product field lists every product scanned and marks the first,** for example `Digital Duet (scanned first), OptiPLUS`. After one scan it is just the product name. "Scanned first" is per phone, within the 30 days. `UTM_Content` holds only the latest product.
- Leave reCAPTCHA off the form, because it would block a form the page sends by itself.
- The old repeat form gets no new requests from the page. Take it out of the workflow's enrollment and the campaign once the workflow test passes, and keep its old submissions in the reports.

### Brochure clicks: taps, and press and hold

The page records each brochure button a visitor taps, or presses and holds to save. Added 2026-12-29.

- **In HubSpot:** the custom event *VIS-US-Tradeshow Kiosk Brochure Download Click*, with the product, audience, trade show and action (`brochure_action`: `tap` or `hold`). It lands on the contact's record once that phone has sent the form. Custom events depend on the HubSpot subscription.
- **In Google Tag Manager:** a `kiosk_brochure_download` event with the same details. Nobody has set up a Google Analytics report for it yet.
- **What counts as a hold:** half a second without moving, or the phone's own menu opening. **iPhones need a separate signal.** They cancel the touch after about 0.16 seconds, so a half-second timer never finishes, and they don't send a `contextmenu` event. They do send `dragstart` at about 0.4 seconds, so the page counts a `dragstart` soon after a still touch. Measured on one iPhone, 2026-12-29. One press is never counted as both a hold and a tap.
- **What it can't tell:** whether the file was saved, because that happens in the phone's own menu. Visitors who decline cookies aren't counted.
- **Test it on a real phone.** Simulated touches passed on a version that missed every real iPhone hold. New events took from two to several minutes to show in HubSpot.

### Brochure emails (built, not turned on)

Six automated emails, one per product, link to that product's practice and patient brochures. Digital Duet and Digital Trio share one. The workflow that sends them is **off** until the emails have regulatory approval and marketing operations confirms consent, sender and subscription type. Kiosk leads count as marketing contacts, and the workflow sets that before each email (decided 2026-12-31). **Nobody gets the same product email twice.** Before each email, the workflow checks whether that contact was already sent it. This covers what the page can't see, such as a second phone or a cleared browser, and Digital Duet and Digital Trio, which share one email. The emails go out as soon as the request arrives, with no delay, and there is no combined email for several products (Kaelyn Gray, 2026-12-31). The check has no end date, so someone who scans the same product at a later show gets no second email. See the kiosk entry in the [workflow patterns](../../lumenis-hubspot-workflow/references/patterns.md#built-not-activated-brochure-delivery-from-the-trade-show-kiosk).

**Layout and settings** (redesigned 2026-12-31):

- **The picture sits beside the text on desktop and on phones.** Both are cells of one fixed two-column table (text 52%, picture 48%) that never stacks. An earlier version used columns that could wrap, and Outlook put the picture under the text. This is an exception to the stacking layout in the [HTML email rules](../../lumenis-hubspot-email/references/html-email-rules.md).
- **Type is phone size inline.** A small style block makes it larger from 500 px wide. HubSpot accepted the block but warned that most mail apps don't support style tags in the body. Where it is ignored, the columns stay side by side and only the type is smaller, so never put the layout itself in that block.
- **"Don't send to unengaged contacts" is off** in all six, so someone who just asked for a brochure isn't skipped. A cloned email can bring the setting back on.
- **Check the preview text of each email after cloning.** Three of the six still named the product they were cloned from.
- **To change an email,** edit `hubspot/build-emails.mjs` in the kiosk folder, run it, paste the output into the email's code box, and compare a checksum with the local file before and after publishing.

When the workflow is turned on, set `EMAILS_ON` to `true` in the page source, rebuild and publish. Returning visitors then see that the links are also emailed, once per product.

### Reports

One HubSpot dashboard, named like the campaign, covers page visits, requests by product and audience, requests by trade show, new and existing contacts, brochure clicks, taps against holds, and email results.

- **Read product and audience from form submissions,** not from the contact. The contact's UTM fields hold only the latest request. The PDM report below is the exception.
- **Trade show** comes from the contact's current Event Name, so someone who visits at two shows counts under the later one. It is blank unless `showName` is set.
- **Page visits** use the *Web activities* source. The *Landing pages* source showed no figures for this page.
- A new dashboard is visible only to its owner and super admins until it is shared.

### What PDMs receive

PDMs get everyone who submits the kiosk form, with every device they showed interest in (Kaelyn Gray, 2026-12-31).

1. **Priority: the devices they scanned,** from the product field, first scan marked.
2. **Also interested in: brochures they clicked on the page,** from the custom event above. A click without a form doesn't go to PDMs.

A draft HubSpot report shows both, side by side. To build or change it:

- Use the custom report builder with *Contacts* as the primary source and *Custom Events* added. It allows only one event-type source, so form submissions and click events can't go in one report. The scanned devices therefore come from the contact.
- Filter to contacts whose UTM_Campaign **has ever been** the kiosk campaign, so a later campaign doesn't drop them.
- Check which custom event it picked. The builder can start on an unrelated one.
- Expect one row per clicked brochure, with the scanned devices repeated on each row. A contact with no clicks still appears, with that column blank. A scanned device can also show as clicked.
- The product field and Event Name show the contact's current values, so a later form can change them.
- **Set the access before saving.** The save window started on "Everyone, view and edit", and this report lists contact details. Share it only with the people who need it.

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

Suggested 2026-12-15, after the first phone test, and trimmed 2026-12-29 as some were built. None of these are on the kiosk or the page yet. Most useful first.

**For the visitor**

1. **Shorten the form.** It asks for 9 fields (name, email, phone, country, practice, position, specialty, postal code). Confirm with marketing operations which ones Salesforce routing needs, and let HubSpot skip fields it already knows for a returning contact.
2. **Match the submit button to the brand.** The form's button is blue with rounded corners; the corporate brand system calls for black, square-cornered, all-caps buttons. Change it in the form's Style settings, not the page code.
3. **Use smaller PDFs.** The UltraPulse Alpha practice brochure is about 8.5 MB, and the triLIFT practice brochure is the print file (about 3.4 MB). Smaller digital versions download faster on a busy show floor.

**At the booth**

4. **Put up a printed backup sign.** One QR code to the same page works when the kiosk screen is busy or down. Use the QR sign masters and fill script in [QR placeholder masters](../../../../templates/qr-placeholder-masters.md).
5. **Set `showName` at each show.** It costs nothing and shows which show each lead came from; without it every lead is tagged only as the kiosk.

**Upkeep**

6. **Keep one brochure list.** The kiosk's `products.js` and the page source's `BROCHURES` list the same files, so a new revision means two edits and a paste. A small script could build the page's list from `products.js`.
7. **Publish the page without copy and paste.** The page is one Custom HTML module, so every change is pasted by hand. As a coded HubSpot module uploaded with `hs upload`, updates can be published directly, and the brochure list could become module fields anyone edits in HubSpot.
## Open items

- 2026-12-16: the OptiLIGHT brochures on the kiosk are now OptiLIGHT only. The patient brochure is PB-00032060 Rev C (web) and the practice brochure is PB-00029930BE Rev C (A4 digital). The combined OptiLIGHT-OptiPLUS practice brochure (PB-00070000 Rev A) stays as OptiPLUS's practice brochure. The kiosk now holds 12 brochure files. The same day, both new PDFs were uploaded to HubSpot and checked against the kiosk copies, the page's `BROCHURES` list was changed to them, and the page was published. On the live page, OptiLIGHT's practice and patient buttons give the new files and OptiPLUS's practice button still gives the combined brochure.
- 2026-12-15: all 11 kiosk brochures are in HubSpot and the page is live. All 12 links (6 products, practice and patient) were checked on the live page, and a phone test passed: QR scanned, form submitted, brochure list shown and a brochure saved to the phone. Still to check: whether the submission reaches Salesforce with the right product and show values (ask marketing operations before more test submissions, so a test lead notifies no one).
- 2026-12-15: the consent text above is on the page, but the HubSpot form itself still has no reCAPTCHA, consent checkbox or privacy-policy setting, like the form it was cloned from, so HubSpot shows review warnings. Confirm with marketing operations whether the page text is enough.
- 2026-12-15: the triLIFT practice brochure on the kiosk is the print PDF (no digital version exists yet). Swap in the digital PDF when there is one.
- Pinch-to-zoom was built for touch screens but tested only with a mouse; check it on the kiosk's touch screen before a show.
- 2026-12-15: the idle reload was tested in a browser on the editor's computer, not on a kiosk computer. Sharing the kiosk through a synced OneDrive folder hasn't been tried on a kiosk computer yet, and it isn't confirmed whether "Anyone with the link" sharing is allowed.
- 2026-12-29: brochure clicks were tested on the live page and on one iPhone: a tap and a press and hold both reached HubSpot. Press and hold on a real Android phone is still to be tested.
- 2026-12-29: once that day, the same iPhone was shown the form again although it should have been remembered. The cause isn't known, and it didn't happen on the next visit.
- 2026-12-29: Digital Duet and Digital Trio are now separate on the kiosk and the page, so there are seven products. Digital Trio has a practice brochure only.
- 2026-12-31: the redesigned emails were checked in a browser from 320 to 700 px wide, and test copies were sent. Outlook and phone inboxes are still to be confirmed, and Gmail hasn't been tested.
- 2026-12-31: the page went live with one form. A phone test passed: two products reached HubSpot on the same form with the first scan marked, and opening the second product's other audience sent nothing new.
- 2026-12-31: the brochure emails and workflow are built but off, and no contact has gone through the workflow. Before turning it on, test the already-sent check with an authorized test contact: the same product from two phones, Digital Duet then Digital Trio within a minute, and two products within 15 seconds.
- 2026-12-31: the PDM report is a draft, checked with one test contact. Marketing operations still has to confirm it suits the PDMs.
