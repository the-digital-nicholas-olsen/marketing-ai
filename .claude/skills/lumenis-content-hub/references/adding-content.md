# Process new content and retire older revisions

Use from the content-hub skill when asked to process a supplied asset or an existing Content Intake row. The agent accepting the content also writes its final searchable catalog entry in the same run. Do not stop after logging Intake or require a second request to process it. This procedure describes an agent-run task, not an installed automatic trigger.

## Establish the file and destinations

Read the supplied file or existing intake row. Reuse known choices and ask only for unresolved inputs:

- Source file/link, division, product, audience, language and market.
- Control ID and revision from the document itself, and what it replaces, if anything.
- Optional destinations: Modus, PartnerZone and Mimeo. Modus takes the digital PDF, not the print-ready version; the one exception is a piece with no digital version, where the print-ready PDF may go to Modus if the person asking explicitly approves it (record that in `Needs Review`). Mimeo takes the print-ready PDF only. Ask in one question when they are unspecified. A destination may require only finding and linking an existing copy; do not equate selection with permission to publish an unapproved file.

OneDrive and the content library are required for every processed piece. Work within the user's existing authorization; do not ask again for a platform choice or action already authorized. Confirm approval evidence needed for the selected audience before publication. Filing or cataloguing does not establish brand, legal or regulatory approval. Drafts belong in `6 Source Files` and must not enter customer-ready views.

Search the Content Library Catalog and Placements before adding anything. Classify by content using the [folder scheme](hub-structure.md#onedrive-folder-scheme), not by the platform where it was found. If the file is already correctly filed in OneDrive, open it and reuse its exact link. Do not upload a duplicate or rename/move the existing file just to follow the new-file naming pattern.

## Revision or variant

| Relationship | Evidence and action |
|---|---|
| New revision | Same controlled piece, later revision and matching market/language. Verify the printed control and revision and record `Replaces`. |
| Different format/platform | Digital PDF, print-ready PDF and a platform copy of the same asset/revision share one canonical Catalog row. Keep distinct files/links in Placements; do not create three catalog assets or rename the canonical title for each format. A format change alone does not supersede anything. Record explicit owner evidence for replacement across formats. |
| Market/language variant | Keep different market or language editions separately identifiable in the Catalog. Size and use-specific formats of the same edition belong in Placements. Leave `Replaces` empty unless replacement is independently established. |
| Identical copy | Reuse the existing file and placement; do not create a duplicate record. |
| Different piece | Different controlled piece or content: add a separate asset. |
| Unclear | Keep the uncertainty in `Notes`; do not retire or declare an exact match on a guess. |

**Two versions with the same control ID and revision.** A piece is sometimes updated without a new revision letter, so a matching control ID and revision doesn't prove two files are the same version. Compare the copyright year, the cover (logos and product names) and the modified date. If they differ, ask which one is current unless the requester has already said.

Before you archive the older version or move its record, open every link on that record, including SharePoint, Mimeo, Modus and PartnerZone. One record can hold links to both versions. Keep the links that open the current version on the current record, and archive only the links that open the older one. If you can't open a link, or can't tell which version it shows, say so in `Notes`. In `Notes` on both records, say how to tell the versions apart, for example "copyright 2025, Duet and Trio logos on the cover".

Example: two Digital Duet brochures both read PB-00022530 Rev D. The 2025 one has the Duet and Trio logos on its cover, and the 2026 one has only the Duet logo. The older record's SharePoint links opened the 2025 file, but its Mimeo links opened the 2026 design, so the Mimeo links moved to the current record before the older one was archived.

## File names

New files only; do not rename existing files.

`<Product> <Piece> <Audience or market> <Control ID> Rev <X>.<ext>`

- `OptiLIGHT Patient Brochure US PB-00032060 Rev C.pdf`
- `OptiLIFT B2B Brochure PB-00086630 Rev A.pdf`
- `triLIFT Social Media Kit Aesthetics.zip` (no control ID yet)

Rules:

- Product first, so files sort by product when browsing. Use the official spelling (OptiLIGHT, OptiLIFT, OptiPLUS, triLIFT, UltraPulse).
- Keep the control ID and revision exactly as printed on the piece. Leave them out only when the piece has none.
- No dates, `final`, `v2` or `new` in the name: the revision letter is the version. Working files without a control ID may start with `YYYY-MM-DD_`.
- Avoid characters that break links or drives: `< > : " | ? * + ' #`.
- Version history lives in the catalog (`Control ID`, `Revision`, `Lifecycle`), not in the file name.

## Add to OneDrive

1. Open the **Sales & Success Assets** library on the Lumenis Vision US MKT SharePoint site and go to `<Division>/<Product>/<Folder>`.
2. Upload the file. Do not create new folders inside the product folders; if none fits, use the closest and say so in the intake row.
3. Copy the file link (Share, Copy link, people in Lumenis) and log it.

An AI assistant can do this in a browser session the person is already signed in to. It must not create, move or delete folders, overwrite an existing file, or upload anything the person did not give it.

If the person's computer syncs the library through a OneDrive shortcut to its folders, copying the file into the synced `<Division>/<Product>/<Folder>` folder is an accepted upload, and it needs no browser file picker. Check that no file of that name is already there, copy without overwriting, and compare checksums. The SharePoint link follows the library path. Record it as not yet opened until someone opens it in a browser.

## Add to Mimeo

Follow [Build and publish in Mimeo](mimeo-publishing.md) for every print piece. In short:

1. Look up the piece's asset type in the **Print Specs by Asset Type** sheet (Vision Marketing Events > Print Planner). Stop and ask if it has no row. A two-page letter PDF is a one-pager: One Sheet, double-sided.
2. In Mimeo **My Library**, upload the print-ready PDF only (never the digital version) to the `Print Files` folder, build the document to that spec and save it in the product's file-type folder. Equipment quotes go in `Quotes` (`US` or `Canada`).
3. Name quotes `<Product and configuration> <M.D.YY> (<deal number>)`, for example `OptiLIFT with Aesthetics 2.12.26 (123456789)` (fictional deal number), so the hub can read the date and deal reference. Canada quotes start with `Canada `, as every quote in `Quotes/Canada` does: `Canada AcuPulse 7.1.26 (123456789)` (fictional deal number). Use a two-digit year even when the supplied file name has four digits. Then add the quote's row to the **Mimeo Library** sheet (Kind `Equipment sales quote`, Product, Quote Date, Deal Reference, Mimeo Folder and the library link).
4. Publish to the marketplaces by audience: B2C pieces to the Customer and Employee Marketplaces, B2B pieces to the Employee Marketplace only. Quotes are never added to any marketplace. The agent publishes itself; it doesn't ask the person to click Publish ([how](mimeo-publishing.md#4-publish-and-configure-each-product)).
5. Copy the library and marketplace links and log them.

## Add to Modus

Reps see Modus in the rep app (`web.gomodus.com`), which has no upload. Uploads happen in **Media Manager**, the Modus admin site (`admin.gomodus.com`, which redirects to the Lumenis tenant). It has its own sign-in, separate from the rep app, and needs a Modus admin account. The person signs in; the agent never types the password.

**Which account.** Vision marketing does Modus work under Nicholas Olsen's Modus account, in the rep app and in Media Manager (approved by Kaelyn Gray, 2026-12-15). If the built-in browser is already signed in to Modus as Nicholas, use that session; don't stop because the account isn't the requester's own. If it isn't signed in, the person signs in.

1. Search the rep app and the Media Manager **Library** for the piece first, so you don't add a duplicate.
2. In Media Manager, choose **Library → Add assets**. Browser automation can't use the file picker and must not push file bytes into the page, so the person clicks **Click to choose files** and picks the file. Then choose **Upload**, wait for the thumbnail, and **Save**.
3. Open the new asset from the Library. Set **Title** to the rep-facing name (for example `triLIFT for Eye Care - Practice Brochure`). The file name can stay as uploaded.
4. Under **Categories**, switch the group to **Vision** (it opens on Aesthetics), search for the product and tick the category reps browse, for example Dry Eye Portfolio › triLift › triLIFT 2.0 › Essential Sales Tools. Save the categories, then **Save** the asset.
5. Check it in the rep app: the category lists the new title and the viewer shows the right pages. Record the rep-app media link (`https://web.gomodus.com/#media/<id>/<category path>`) on the Catalog row and as a Modus placement.

### Replace a file already in Modus

When a newer version replaces a piece that is already in Modus, replace the file on the existing asset instead of adding a new one. The title, category and rep-app link stay the same, so links that reps have saved open the new version. Get a yes first: this takes the old version off Modus.

1. Open the asset in the rep app and confirm it shows the old version. Note the number after `#media/` in its address.
2. In Media Manager, open `https://lumenis.gomodus.com/media/<number>` and check that the title matches.
3. Under **File**, the person clicks **Replace file** and picks the new digital PDF. The file picker rule in step 2 of [Add to Modus](#add-to-modus) applies here too.
4. Check the file name in the upload window, then choose **Upload**. Wait for the thumbnail to show the new cover, then choose **Save** at the bottom of the page.
5. Reload the asset in the rep app. Confirm the new cover, the title, the category and the file name (under **View Info**).
6. Put the Modus link on the current version's record and take it off the older version's record.

If Media Manager stays blank while it loads, open it in a new tab. If it then asks for a sign-in, the person signs in.

## Verify selected platform copies

For **PartnerZone and Modus**, use the connected tool or supported browser session and the user's existing login. If authentication is needed, let the user sign in. If the client has no browser/platform capability, record that specific blocker; a login in an inaccessible browser is not a completed check.

Search by control ID, then title/product. Open candidates and inspect the actual document's revision, language, market and content. Listing names can be stale. Capture the exact file/detail link that resolves to the verified asset, not a search result or generic portal home. Confirm suitability for the intended audience; an employee account's visibility does not establish customer permissions. In Modus, upload and keep the digital version; if a print-ready copy is found there without a recorded no-digital exception, record it in `Needs Review` for removal rather than linking it.

- **Exact current copy exists:** reuse its link and record the platform placement.
- **Only an older revision exists:** record it as an older placement with its own revision. Do not put its link on the new-revision row as if it delivers the new file.
- **No match:** record `Not found` and the scope/date checked. If approved publication to that platform is authorized and supported, upload and verify the result. Otherwise retain the specific publishing action and owner/access needed as pending; prepare a handoff without sending messages unless requested.
- **Access unavailable or ambiguous match:** record `Not checked` or the ambiguity. A contributor-supplied link may be cataloged with a visible verification-pending label and attribution; do not claim its revision or contents were checked. Keep this follow-up visible on the final Catalog row instead of withholding the entire known asset from search.

For **Mimeo**, distinguish internal artwork/library links from customer purchase links. Verify print artwork and product configuration for the requested use. Populate the customer-print field only with a verified customer ordering route. If the portal provides only a stable home link, label it with the category and exact item name; do not invent a direct product URL. A Mimeo listing does not prove public availability or authorize an order.

## Update the library and close intake

The final searchable sheet is **Content Library Catalog**. The similarly named **Content Asset Catalog** is historical; do not send new content there unless the user explicitly changes the active repository.

1. **Resolve one asset.** Search the live Catalog by control ID, market, language and revision, then title where needed. Combine related Intake submissions for digital, print and platform copies into one canonical asset. Preserve one plain asset title without format/platform suffixes. Do not merge unrelated pieces or different national editions on title alone.
2. **Write the final Catalog row in this run.** Reuse a matching row or add one when the asset's identity is established. Save classification, control/revision, lifecycle, source attribution and current OneDrive location. Use `Digital PDF` and `Print-ready PDF` for their exact file URLs and the existing platform columns for Modus, PartnerZone or Mimeo. A print PDF is not a customer print-order URL. Read the current schema first; use existing equivalent fields. Add missing format-link fields when authorized, otherwise preserve exact links in Placements and report the presentation gap.
3. **Save Placements.** One row per actual format/platform copy, associated with the canonical Catalog asset, retaining exact filenames and URLs. Check existing source IDs/links before inserting to make retries idempotent. Multiple Intake records may resolve to this one catalog asset and several placements.
4. **Expose verification gaps.** Attempt authorized checks and uploads. A blocked login or unavailable platform tool does not prevent cataloging a known piece based on clearly attributed submission evidence. Label unverified URLs and missing destinations in `Status`/`Needs Review`/`Notes` and placement details. Do not invent a link, mark a known older copy current, or imply publication or approval. If asset identity itself is unresolved, retain Intake as `New` with the specific question instead of creating a guessed asset.
5. **Update relevant views.** Update Post-Sale items only when the content is suitable for that audience and its approval is established. Exclude drafts/internal-only content. Update affected Mimeo records when applicable. Do not add every B2B sales piece to a post-sale customer list by default.
6. **Read back the final result.** Confirm exactly one intended asset, its associated placements and actual saved hyperlink targets. A successful write response or matching link label alone is not enough. Preserve contributor names and submission dates.
7. **Record completion in Intake.** Intake is an optional audit/work log, not a required preliminary step or a second person's queue. Reuse existing rows; do not create redundant submissions solely to catalog content. Once the final Catalog and associated Placements are saved and verified by readback, set those Intake rows to `Catalogued` and record the final asset reference. `Catalogued` means indexed and searchable; it does not certify all platform checks or authorize use. Retain pending checks visibly on the Catalog and in the Intake notes. Use `New` when cataloging itself remains incomplete and `Rejected` only for an actual rejection decision with a reason.
8. **Preserve maintenance continuity.** Synchronize a maintained inventory/mirror in the same run where available and record the live row mapping. An unavailable offline inventory must not strand the item in Intake or block a permitted final-sheet write. Record any mirror synchronization still needed. Before any later export/import, reconcile the current live Catalog and Placements, including direct format links, verification notes and customer print links. Never overwrite newer live records with a historical crawl or bulk-replace sheets for one item.

For new audit records, use the live Intake fields: `Asset Name`, `Division`, `Product`, `Folder`, `Platform`, `Link`, `File Name`, `Control ID`, `Revision`, `Replaces`, `Notes`, `Intake Status`, `Added By`, and `Added On`. Store missing-platform requirements and check outcomes in `Notes` if there is no dedicated field; do not invent picklist statuses. The same agent completes final-sheet writes as part of this task.

## Check the trade show kiosk (brochure revisions)

For every new revision of a brochure, check whether the offline trade show kiosk holds the older revision. A brand-new brochure doesn't need this check. The kiosk holds its own copies and isn't in the Catalog or Placements, so a catalog update alone won't flag it. Look in the kiosk's `products.js` for the product: if it lists an older revision, swap in the new one with [trade show brochure kiosk](tradeshow-kiosk.md#add-a-brochure-or-swap-in-a-new-revision). If you can't reach the kiosk folder, record the kiosk swap as a remaining action on the Catalog row.

Report the canonical asset and final Catalog link, its format/platform destinations, the kiosk result for a brochure revision (updated, swap pending, or not on the kiosk), catalog completion, and any remaining verification/publication or mirror-sync work separately. Say “catalogued; platform verification pending” when that is the actual result, not “fully verified.” Keep actual files, URLs, operational paths/IDs and completion evidence in the private work system, not GitHub.

## Mimeo kits and bundles

A Mimeo kit or bundle groups existing print items, such as a product closing folder (quotes, brochures and pocket folders), a Tradeshow in a Box or a rep kit. It has no PDF of its own, so OneDrive filing doesn't apply. Each kit's Catalog row lists what's in it, so when a piece is revised, searching the Catalog for the piece's name or Catalog row ID finds every kit that holds it. Catalog a kit this way:

1. **Find the kits.** To record all of them, select **My Library** in the library tree, click **Search**, open **Advanced Search Options** and set the folder option to **All Library Folders** (this includes Folders Shared To Me). Search for `*`. The results run to several pages; keep the items whose **Type** is `Kit` or `Bundle`. Skip any whose folder is an archive folder (`Archive` or `Archive - …`).
2. **Read what's in it.** Don't open the kit in the builder to read it: the builder is a frame the page text can't read, and clicking around in it risks a **Save**. While signed in, fetch the kit's library link (`…/Builders/OpenStoreItemDocument.aspx?StoreItemId=<id>&section=library`) and read the hidden field `mimeoKittingKitJSONHidden`. It holds the whole kit as JSON: one entry per item with `DisplayName`, `Quantity`, `SourceType` (`Document` or `WarehouseItem`) and `SourceId` (the item's library ID with dashes), plus `PackagingInstructions` (for example shrink wrap). The page title is `Build A Kit` or `Build A Bundle`. `DisplayName` is the item's name when it was added, so match `SourceId` against the library search to get its current name and folder. If the field is missing, open the kit read-only instead, make the window tall (about 2,200 px), take one screenshot of the whole list and close the tab without saving.
3. **One Catalog row for the kit itself.** Use `Content Role` `Bundle / Kit` and `Mimeo Kind` `Kit or bundle`. Put the `Mimeo` library link, Mimeo created and modified dates, and `Status` `Print-only (Mimeo)` on it. File it under the product's `5 Sales` folder when it mixes quotes or B2B pieces with patient pieces. A Tradeshow in a Box goes under `Shared`. Leave `Audience` as `Needs Review` unless the owner says otherwise.
4. **List the full contents in `Notes`,** appended after the earlier notes with the date read, item count and folder. Write each item as `<qty>x <exact Mimeo name> [<Catalog row ID>]`, separated by semicolons, and give the Catalog row ID only where the item has its own row. Don't create rows for items just because they're in a kit, and don't extend a review of one item to the whole kit.
5. **One Placements row and one Mimeo Library row** for the kit, with `Mimeo Type` `Kit` or `Bundle` and the folder it's in now.
6. **When a kit changes,** read its contents again and compare them with the last list in `Notes`. Add a new dated full list that also names what was added or removed, so the latest note always lists every item. If nothing changed, add a one-line dated note saying so. Update the item count, modified date and Mimeo folder on all three sheets, and `Last Checked` on the Catalog row. Keep the earlier notes.

A Smartsheet cell holds at most 4,000 characters, and some kit rows' `Notes` are already full. Check the length before writing. If the new list doesn't fit, don't trim or rewrite the earlier notes. Update the dates, leave `Notes` as it is, and report that the kit's list couldn't be recorded so the owner can decide where it goes.

A kit that contains a quote never goes to either marketplace, the same as the quote itself.

Source: the Vision Mimeo account, 2026-12-16. All current kits and bundles were found with the library-wide search and read from the hidden kit field, without opening the builder or saving anything. The `Custom Kit` item-type filter in Advanced Search hasn't been tested to see whether it also returns bundles, so filter on the **Type** column instead. Aesthetics kits haven't been cataloged this way.

## Retire an old version

A verified new revision may supersede an older edition; a format or language difference alone does not. Update lifecycle and latest-revision relationships in the final Catalog and synchronize maintained inventory copies where available. Preserve old files. If the old revision is on the trade show brochure kiosk, swap it there too: [trade show brochure kiosk](tradeshow-kiosk.md).

**Always ask about archiving.** When a verified new revision supersedes an older one, ask about retiring the old copies even if the request didn't mention archiving. Ask once, together with any unresolved destination question, naming the old file and revision:

- **OneDrive:** move the old revision to `7 Archive`?
- **Mimeo:** if the old revision is in Mimeo, move its library item out of the active folders and set its marketplace products to **Inactive** (see [Build and publish in Mimeo](mimeo-publishing.md))?

On a yes, do it, verify the file or item is at its new location or status, and update its Catalog row and Placements to match. On a no or no answer, leave the old copies where they are and record `archive pending` in the old Catalog row's `Notes` so it stays visible. An answer already given in the request (for example "and archive the old one") counts; don't ask again. A format, language or market variant supersedes nothing, so don't ask for those.

Move, rename or retire shared OneDrive/Mimeo/portal items only within this answer or another explicit authorization, recording the action and verifying the destination. Never delete files or Mimeo items as part of intake processing.

## Archive a file with no newer version

Use this when someone asks to archive a named file that is legacy, outdated or an old draft, and no new revision replaces it. Archiving changes where a file lives and how the catalog labels it. It does not delete anything or approve anything.

1. **Find the file.** Locate it by its exact name in the synced `<Division>/<Product>/<Folder>` folders of the library. If more than one file matches, or none does, stop and ask. Don't archive a file on a similar name.
2. **Move it to `7 Archive`.** Move it into the same product's `7 Archive` folder, with its name and contents unchanged. Check first that no file with that name is already there. If one is, stop and ask; never overwrite it. Confirm afterwards that the file is in `7 Archive` and gone from its old folder. OneDrive may lock a file while it syncs: retry the move once, and if it still fails, report it and leave the catalog alone.
3. **Update the Catalog row(s).** Search the live Content Library Catalog by file name and asset name. On each matching row, set `Lifecycle` to `Archive`, `Folder` to `7 Archive`, `Library Path` to `<Division>/<Product>/7 Archive`, point `OneDrive Folder` at the `7 Archive` folder, and set `Last Checked` to today. Add a dated line at the start of `Notes` saying what was moved, from where and to where, and keep the earlier notes after it.
4. **Update the Placements row(s).** On every Content Library Placements row for that OneDrive file, set `Source Folder` to the new path and point `Link` at the file in `7 Archive`. A file can have more than one placement row (for example from earlier source locations); update all of them. Add a dated line to `Notes` saying the link has been updated but not yet opened in a browser, until someone opens it.
5. **Leave history alone.** Don't edit the older views (Content Asset Catalog, Source Inventory and Reconciliation). If an offline mirror path such as `SSD Path` still shows the old location, leave it and record in `Notes` that the mirror still needs syncing.
6. **Read back and report.** Read the changed Catalog and Placements rows back and confirm the new values saved. Report the files moved, the rows updated, and anything left open: links not yet opened, mirror sync, rows not found.

If a file to be archived is also on Mimeo, PartnerZone or Modus, list those copies and ask before retiring them there; moving the OneDrive file doesn't change other platforms.

## Swap a revision everywhere it's ordered (Vision)

Every revision of existing material replaces the old one wherever print orders are built from it, not just in the library. Kaelyn Gray set this rule on 2026-12-16. It applies to any revision of an existing piece. A brand-new piece doesn't need it.

1. **Print Planner sheets.** In the **Vision Marketing Events** Smartsheet workspace, under **Print Planner**, find the old revision in the **Internal Draft** and **Mimeo Cart** sheets. Search both sheets for the old title and the control ID, because a row may carry either one. Change each row to the new revision, so the next order uses it. Read each changed row back.
2. **Mimeo closing folders, Tradeshow in a Box kits and rep kits.** In Mimeo, find each closing folder, TSIAB and rep kit (for example the NEW Dry Eye Rebrand Rep Kit) that contains the old revision. Searching the document title won't find it inside a kit, so open each kit and check its pieces. Replace the old revision with the new revision's Mimeo document. For the TSIAB names, see [Tradeshow in a Box ordering](../../../../guides/mimeo-order-tsiab.md). Open each folder or kit afterwards and check that it now holds the new revision.
3. **Archive the old version in Mimeo.** Once nothing points to the old revision any more, and the person has said yes to [the archive question](#retire-an-old-version), archive its Mimeo document. Don't delete it. To retire the older revision's marketplace products, follow [Build and publish in Mimeo](mimeo-publishing.md).
4. **Report each place.** List each sheet row, closing folder and kit that you swapped, and say whether the old version was archived. If you can't finish a place (for example, no Mimeo access), record it as a remaining action on the Catalog row.

Example: the OptiLIGHT practice brochure moves from the older print build to PB-00029930BE Rev C. Its rows in Internal Draft and Mimeo Cart change to Rev C. Each Dry Eye TSIAB, closing folder and rep kit that held the old build, including the NEW Dry Eye Rebrand Rep Kit, gets the Rev C document. The old Mimeo document is archived.

Avoid: updating the Catalog and Mimeo publishing, then leaving the old title in Mimeo Cart. The next event order would print the outdated version.
