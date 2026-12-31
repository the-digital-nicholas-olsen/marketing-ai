# Process new content and retire older revisions

Use from the content-hub skill when asked to process a supplied asset or an existing Content Intake row. The agent accepting the content also writes its final row in the **Vision Content Library** sheet in the same run. Do not stop after logging Intake or require a second request to process it. This procedure describes an agent-run task, not an installed automatic trigger.

## Establish the file and destinations

Read the supplied file or existing intake row. Reuse known choices and ask only for unresolved inputs:

- Source file/link, division, product, audience, language and market.
- Control ID and revision from the document itself, and what it replaces, if anything.
- Optional destinations: Modus and Mimeo ([the question](#ask-where-it-goes)), and PartnerZone when the person mentions it. Modus takes the digital PDF, not the print-ready version; the one exception is a piece with no digital version, where the print-ready PDF may go to Modus if the person asking explicitly approves it (record that in `Notes`). Mimeo takes the print-ready PDF only. A destination may require only finding and linking an existing copy; do not equate selection with permission to publish an unapproved file.

OneDrive and the content library are required for every processed piece. Work within the user's existing authorization; do not ask again for a platform choice or action already authorized. Confirm approval evidence needed for the selected audience before publication. Filing or cataloguing does not establish brand, legal or regulatory approval. Drafts belong in `6 Source Files` and must not enter customer-ready views.

Search the Vision Content Library and Vision Content Archive before adding anything. Classify by content using the [folder scheme](hub-structure.md#onedrive-folder-scheme), not by the platform where it was found. If the file is already correctly filed in OneDrive, open it and reuse its exact link. Do not upload a duplicate or rename/move the existing file just to follow the new-file naming pattern.

## Ask where it goes

Ask this before uploading anything, in one message. Read the file first, so you can fill in the piece, the folder and your recommendation. Leave out any part the person already answered; if they answered everything, state the plan and carry on.

> This is the **<piece, audience, control ID and revision>**. I'll file it in OneDrive under `<Division>/<Product>/<Folder>` and add it to the Smartsheet library. Where else does it need to go?
>
> 1. **Modus** (rep app): yes or no?
> 2. **Mimeo** (print): no, or listed in:
>    - **Library only:** built and stored in Mimeo, not listed for anyone to order
>    - **Employee portal:** reps and employees can order it
>    - **Customer portal:** customers can order it
>    - **Both portals**
>
> I recommend <choice>, because <reason>.

- **Brochures: don't ask about Mimeo.** When Vision event marketing supplies a brochure's final print file, it is always built and published by audience ([rule and exceptions](mimeo-publishing.md#authorization)). State that plan in the message in place of question 2, and still ask about Modus. If the person says not to publish it, follow that.
- **Recommend by audience (everything else):** B2C to both portals, B2B to the employee portal, a quote to the library only. The person's choice decides. If they choose the customer portal for a B2B piece, say that B2B pieces normally stay off it and confirm before publishing. Quotes never go on a portal.
- **Check the files in the same message.** Modus needs the digital PDF and Mimeo needs the print-ready PDF. If only one was supplied, ask for the other.
- **Ask about approval in the same message** when a portal is likely and nothing shows the piece is approved for that audience. Brochures under the rule above don't need this question.
- **New revision:** add the [archive question](#retire-an-old-version).
- **No answer on Modus or Mimeo:** file it in OneDrive and the library, and record the unanswered platform as pending in `Notes`. Don't upload to a platform on a guess.

Good: "This is the OptiLIFT practice brochure, B2B, Rev B. I'll file it in OneDrive under `Eye Care/OptiLIFT/5 Sales` and add it to the Smartsheet library. I'll also build it in Mimeo and publish it to the employee portal, as we do for every B2B brochure. Should it go in Modus too? I recommend yes, because it's a sales piece. I only have the print PDF, so please send the digital one for Modus."

Good: "This is the OptiLIFT comparison one-pager, B2B. I'll file it in OneDrive and add it to the Smartsheet library. Should it also go in Modus? And Mimeo: library only, employee portal, customer portal or both? I recommend Modus and the employee portal, because it's a B2B sales piece."

Avoid: uploading to OneDrive and only then asking about the rest, or publishing a piece that isn't a brochure to a portal because the person said "put it in Mimeo".

## Revision or variant

| Relationship | Evidence and action |
|---|---|
| New revision | Same controlled piece, later revision and matching market/language. Verify the printed control and revision and record `Replaces`. |
| Different format/platform | Digital and print files, Letter and A4 sizes, and platform copies of the same asset/revision share one Vision Content Library row. Put each link in its own column; do not add a row or change the title for each format or size. A format change alone does not supersede anything. Record explicit owner evidence for replacement across formats. |
| Market/language variant | Give each market or language edition its own row, with `Language / Region` filled in. Sizes and formats of the same edition stay on one row. Leave `Replaces` empty unless replacement is independently established. |
| Identical copy | Reuse the existing file and row; do not create a duplicate record. |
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
- Version history lives in the sheets (`Control ID`, `Revision`, and `Archive Reason` in the Vision Content Archive), not in the file name.

## Add to OneDrive

1. Open the **Sales & Success Assets** library on the Lumenis Vision US MKT SharePoint site and go to `<Division>/<Product>/<Folder>`.
2. Upload the file. Do not create new folders inside the product folders. Some products don't have all seven [standard folders](hub-structure.md#onedrive-folder-scheme): if the right one is missing, ask whether to add it or use the closest, and note the answer in the intake row.
3. Copy the file link (Share, Copy link, people in Lumenis) and log it.

An AI assistant can do this in a browser session the person is already signed in to. It must not create, move or delete folders, overwrite an existing file, or upload anything the person did not give it.

If the person's computer syncs the library through a OneDrive shortcut to its folders, copying the file into the synced `<Division>/<Product>/<Folder>` folder is an accepted upload, and it needs no browser file picker. Check that no file of that name is already there, copy without overwriting, and compare checksums. The SharePoint link follows the library path. Record it as not yet opened until someone opens it in a browser.

## Add to Mimeo

Follow [Build and publish in Mimeo](mimeo-publishing.md) for every print piece. List it only where the person chose in [the destination question](#ask-where-it-goes): for **library only**, skip step 4. In short:

1. Look up the piece's asset type in the **Print Specs by Asset Type** sheet (Vision Marketing Events > Print Planner). Stop and ask if it has no row. A two-page letter PDF is a one-pager: One Sheet, double-sided.
2. In Mimeo **My Library**, upload the print-ready PDF only (never the digital version) to the `Print Files` folder, build the document to that spec and save it in the product's file-type folder. Equipment quotes go in `Quotes` (`US` or `Canada`).
3. Name quotes `<Product and configuration> <M.D.YY> (<deal number>)`, for example `OptiLIFT with Aesthetics 2.12.26 (123456789)` (fictional deal number), so people can find the newest quote by its name. Canada quotes start with `Canada `, as every quote in `Quotes/Canada` does: `Canada AcuPulse 7.1.26 (123456789)` (fictional deal number). Use a two-digit year even when the supplied file name has four digits. Quotes get no row in the hub's sheets; the `Quotes` folder is where people [find them](hub-structure.md#equipment-sales-quotes).
4. Publish to the marketplaces by audience: B2C pieces to the Customer and Employee Marketplaces, B2B pieces to the Employee Marketplace only. Brochures are always published, without waiting to be asked ([rule and exceptions](mimeo-publishing.md#authorization)); other pieces go only where the person chose. Quotes are never added to any marketplace. The agent publishes itself; it doesn't ask the person to click Publish ([how](mimeo-publishing.md#4-publish-and-configure-each-product)).
5. Copy the library and marketplace links and log them.

## Add to Modus

Reps see Modus in the rep app (`web.gomodus.com`), which has no upload. Uploads happen in **Media Manager**, the Modus admin site (`admin.gomodus.com`, which redirects to the Lumenis tenant). It has its own sign-in, separate from the rep app, and needs a Modus admin account. The person signs in; the agent never types the password.

**Which account.** Vision marketing does Modus work under Nicholas Olsen's Modus account, in the rep app and in Media Manager (approved by Kaelyn Gray, 2026-12-15). If the built-in browser is already signed in to Modus as Nicholas, use that session; don't stop because the account isn't the requester's own. If it isn't signed in, the person signs in.

**Which category.** Choose it from the [Modus mapping](modus-mapping.md) by product, asset type and audience. If nothing there fits, stop and ask; don't create a category.

1. Search the rep app and the Media Manager **Library** for the piece first, so you don't add a duplicate.
2. In Media Manager, choose **Library → Add assets**. Browser automation can't use the file picker and must not push file bytes into the page, so the person clicks **Click to choose files** and picks the file. Then choose **Upload**, wait for the thumbnail, and **Save**.
3. Open the new asset from the Library. Set **Title** to the rep-facing name (for example `triLIFT for Eye Care - Practice Brochure`). The file name can stay as uploaded.
4. Under **Categories**, switch the group to **Vision** (it opens on Aesthetics), search for the product and tick the category reps browse, for example Dry Eye Portfolio › triLift › triLIFT 2.0 › Essential Sales Tools. Save the categories, then **Save** the asset.
5. Check it in the rep app: the category lists the new title and the viewer shows the right pages. Record the rep-app media link (`https://web.gomodus.com/#media/<id>/<category path>`) in the `Modus` column of the asset's library row.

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

Search by control ID, then title/product. Open candidates and inspect the actual document's revision, language, market and content. Listing names can be stale. Capture the exact file/detail link that resolves to the verified asset, not a search result or generic portal home. Confirm suitability for the intended audience; an employee account's visibility does not establish customer permissions. In Modus, upload and keep the digital version; if a print-ready copy is found there without a recorded no-digital exception, record it in `Notes` for removal rather than linking it.

- **Exact current copy exists:** reuse its link in that platform's column.
- **Only an older revision exists:** keep it with the older revision's row. Do not put its link on the new-revision row as if it delivers the new file.
- **No match:** record `Not found` and the scope/date checked. If approved publication to that platform is authorized and supported, upload and verify the result. Otherwise retain the specific publishing action and owner/access needed as pending; prepare a handoff without sending messages unless requested.
- **Access unavailable or ambiguous match:** record `Not checked` or the ambiguity. A contributor-supplied link may be recorded with a verification-pending note and attribution in `Notes`; do not claim its revision or contents were checked. Keep this follow-up visible on the final library row instead of withholding the entire known asset from search.

For **Mimeo**, distinguish internal artwork/library links from customer purchase links. Verify print artwork and product configuration for the requested use. Do not record Customer Print Portal links in the library or Intake (Kaelyn Gray, 2026-12-28); say in `Notes` that the piece is published there. Do not invent a direct product URL. A Mimeo listing does not prove public availability or authorize an order.

## Update the library and close intake

The final searchable sheet is **Vision Content Library**. It replaced Content Asset Catalog, Content Library Catalog and Content Library Placements, which were deleted on 2026-12-28. Do not recreate them. Superseded and legacy assets go in the separate **Vision Content Archive** sheet.

1. **Resolve one asset.** Search the Vision Content Library by control ID, language/region and revision, then title where needed. Combine the digital, print, size and platform copies of a piece into one asset. Preserve one plain asset title without size, format or platform suffixes. Do not merge unrelated pieces or different national editions on title alone.
2. **Write the one library row in this run.** Reuse a matching row, or add one when the asset's identity is established. Read the current columns first, then fill:

   | Column | What goes in it |
   |---|---|
   | `Asset Name`, `Product`, `Asset Type`, `Audience` | Classification. `Product` uses the product names in the [folder scheme](hub-structure.md#onedrive-folder-scheme); `Asset Type` is one of the [17 asset types](hub-structure.md#asset-types); `Audience` uses the [audience labels](hub-structure.md#audience-labels), with `Patient` for B2C. Both are [restricted dropdowns](hub-structure.md#vision-content-library-columns): pick from the list, don't type |
   | `Category` | The OneDrive folder, for example `5 Sales`. Also a restricted dropdown |
   | `Control ID`, `Revision`, `Language / Region` | As printed on the piece; leave blank what it doesn't carry |
   | `Digital`, `Digital - A4` | Screen file: Letter or standard size, and A4 |
   | `Print - Letter`, `Print - A4`, `Print - 11x17`, `Print - 24x36` | Print-ready file by size. If no column fits the size, use `Print - Letter` and give the size in `Notes` |
   | `PartnerZone`, `Modus`, `Mimeo` | The verified link on each platform. PartnerZone and Mimeo have extra columns for the other sizes ([list](hub-structure.md#vision-content-library-columns)). For Mimeo, link the built library document |
   | `Notes` | Open checks, exceptions, attribution and the [Mimeo kits](#mimeo-kits-and-bundles) that hold the asset |

   An item that exists only in Mimeo gets no library row (Kaelyn Gray, 2026-12-28). File its PDF in OneDrive first if it belongs in the library. Source files (`6 Source Files`) get no row either (Kaelyn Gray, 2026-12-29).
3. **Keep every link on that row.** Compare the row with the files and platform copies found, so nothing is left out. Before putting two copies on one row, open both: files with the same control ID and revision can still differ in wording, logo or page count. If they differ in anything but size, give each its own row and say in `Notes` how to tell them apart. If two links belong in the same column, put one per line in that cell. Leave out an exact duplicate. Check for the link before adding it, so a retry doesn't repeat it. Never list Mimeo backend print files (the artwork uploaded to `Print Files`) or Customer Print Portal links.
4. **Expose verification gaps.** Attempt authorized checks and uploads. A blocked login or unavailable platform tool does not prevent recording a known piece based on clearly attributed submission evidence. Name unverified links and missing destinations in `Notes`. Do not invent a link, mark a known older copy current, or imply publication or approval. If asset identity itself is unresolved, retain Intake as `New` with the specific question instead of creating a guessed asset.
5. **Update relevant views.** Update Post-Sale Hub items only when the content is suitable for that audience and its approval is established. Exclude drafts/internal-only content. Do not add every B2B sales piece to a post-sale customer list by default. Hub links [open the whole folder](hub-structure.md#post-sale-hub-links), so check what else is in it. When a piece is renamed, moved, archived or removed, [update its hub row too](#update-the-post-sale-hub-row).
6. **Read back the final result.** Confirm exactly one row for the asset, with each link saved in the right column. A successful write response or matching link label alone is not enough. Preserve contributor names and submission dates.
7. **Log it in Intake (required).** Every new piece and every new revision is logged in the Content Intake sheet in the same run, even when the person supplied the files directly and no Intake row existed (Kaelyn Gray, 2026-12-28). Use one row per asset, with its digital, print, Letter, A4 and platform links in that row's columns; a size or format never gets its own row. Reuse the asset's existing row if there is one. Intake is a log, not a gate or a second person's queue: a missing row doesn't hold up the library row, but the task isn't finished until it is there. Once the Vision Content Library row is saved and read back, set the Intake row to `Catalogued` and record the library asset name in `Notes`. Save the sheet, reload it and read the row back. `Catalogued` means the asset is searchable in the library; it does not certify all platform checks or authorize use. Keep pending checks visible in `Notes` on both rows. Use `New` when the library row itself is still missing and `Rejected` only for an actual rejection decision with a reason.
8. **Preserve maintenance continuity.** Synchronize a maintained inventory/mirror in the same run where available and record the live row mapping. An unavailable offline inventory must not strand the item in Intake or block a permitted final-sheet write. Record any mirror synchronization still needed. Before any later export/import, reconcile the current live Vision Content Library and Vision Content Archive, including every link column and `Notes`. Never overwrite newer live records with a historical crawl or bulk-replace sheets for one item.

For new Intake rows, use the same asset title as the library, with no size or format suffix, and the live Intake fields: `Asset Name`, `Division`, `Product`, `Folder`, `Digital`, `Digital - A4`, `Print - Letter`, `Print - A4`, `PartnerZone`, `Modus`, `Mimeo`, `File Name`, `Control ID`, `Revision`, `Replaces`, `Notes`, `Intake Status`, `Added By`, and `Added On`. List every file name in `File Name`, one per line. If the only print file is another size, put it in `Print - Letter` and give the size in `Notes`. Store missing-platform requirements and check outcomes in `Notes`; do not invent picklist statuses. `Division`, `Product`, `Folder` and `Intake Status` are dropdowns: pick from the list, don't type. If Intake can't be opened, finish the library row and report "Intake row pending" to the person. The same agent completes the library row as part of this task.

## Check the trade show kiosk (brochure revisions)

For every new revision of a brochure, check whether the offline trade show kiosk holds the older revision. A brand-new brochure doesn't need this check. The kiosk holds its own copies and isn't in the library sheet, so a library update alone won't flag it. Look in the kiosk's `products.js` for the product: if it lists an older revision, swap in the new one with [trade show brochure kiosk](tradeshow-kiosk.md#add-a-brochure-or-swap-in-a-new-revision). If you can't reach the kiosk folder, record the kiosk swap as a remaining action in the library row's `Notes`.

Report the asset and its Vision Content Library row, its format/platform destinations, the kiosk result for a brochure revision (updated, swap pending, or not on the kiosk), catalog completion, and any remaining verification/publication or mirror-sync work separately. Say “catalogued; platform verification pending” when that is the actual result, not “fully verified.” Keep actual files, URLs, operational paths/IDs and completion evidence in the private work system, not GitHub.

## Mimeo kits and bundles

A Mimeo kit or bundle groups existing print items, such as a product closing folder (quotes, brochures and pocket folders), a Tradeshow in a Box or a rep kit. It has no PDF of its own, so OneDrive filing doesn't apply. **A kit gets no row of its own in the hub** (Kaelyn Gray, 2026-12-28). Record it in the `Notes` of each asset it contains, so when a piece is revised, its library row shows the kits to update:

1. **Find the kits.** To record all of them, select **My Library** in the library tree, click **Search**, open **Advanced Search Options** and set the folder option to **All Library Folders** (this includes Folders Shared To Me). Search for `*`. The results run to several pages; keep the items whose **Type** is `Kit` or `Bundle`. Skip any whose folder is an archive folder (`Archive` or `Archive - …`).
2. **Read what's in it.** Don't open the kit in the builder to read it: the builder is a frame the page text can't read, and clicking around in it risks a **Save**. While signed in, fetch the kit's library link (`…/Builders/OpenStoreItemDocument.aspx?StoreItemId=<id>&section=library`) and read the hidden field `mimeoKittingKitJSONHidden`. It holds the whole kit as JSON: one entry per item with `DisplayName`, `Quantity`, `SourceType` (`Document` or `WarehouseItem`) and `SourceId` (the item's library ID with dashes), plus `PackagingInstructions` (for example shrink wrap). The page title is `Build A Kit` or `Build A Bundle`. `DisplayName` is the item's name when it was added, so match `SourceId` against the library search to get its current name and folder. If the field is missing, open the kit read-only instead, make the window tall (about 2,200 px), take one screenshot of the whole list and close the tab without saving.
3. **Match each item to its library row.** Match the exact piece and revision, not only a similar title. Skip quotes, warehouse items (such as pocket folders) and pieces that exist only in Mimeo; don't create rows for them.
4. **Add the kit to each matched asset's `Notes`.** Under a line reading `In Mimeo kits:`, add one line per kit: `<qty>x <exact kit name> (read <date>): <kit's Mimeo library link>`. Keep any other notes on the row.
5. **Read the rows back.**
6. **When a kit changes,** read its contents again. Add or update its line on each asset it now holds, and remove the line from assets it no longer holds; search `Notes` for the kit's name to find them. Say in the report what was added or removed.

A Smartsheet cell holds at most 4,000 characters. Check the length before writing. If the kit lines don't fit, leave `Notes` as it is and report it so the owner can decide.

A kit that contains a quote never goes to either marketplace, the same as the quote itself.

Source: the Vision Mimeo account, 2026-12-16. All current kits and bundles were found with the library-wide search and read from the hidden kit field, without opening the builder or saving anything. The `Custom Kit` item-type filter in Advanced Search hasn't been tested to see whether it also returns bundles, so filter on the **Type** column instead. Aesthetics kits haven't been cataloged this way.

## Retire an old version

A verified new revision may supersede an older edition; a format or language difference alone does not. Move the older revision's row from the Vision Content Library to the Vision Content Archive, with `Archive Reason` set to `Superseded (Rev <X> on file)`: add it to the archive with all its links, read it back, then remove it from the library. Preserve old files. If the old revision is on the trade show brochure kiosk, swap it there too: [trade show brochure kiosk](tradeshow-kiosk.md). If it is on the Post-Sale Hub, [update that row](#update-the-post-sale-hub-row).

**Always ask about archiving.** When a verified new revision supersedes an older one, ask about retiring the old copies even if the request didn't mention archiving. Ask once, together with any unresolved destination question, naming the old file and revision:

- **OneDrive:** move the old revision to `7 Archive`?
- **Mimeo:** if the old revision is in Mimeo, move its library item out of the active folders and set its marketplace products to **Inactive** (see [Build and publish in Mimeo](mimeo-publishing.md))?

On a yes, do it, verify the file or item is at its new location or status, and update the links on its Vision Content Archive row to match. On a no or no answer, leave the old files where they are and record `file archive pending` in that row's `Notes` so it stays visible. An answer already given in the request (for example "and archive the old one") counts; don't ask again. A format, language or market variant supersedes nothing, so don't ask for those.

Move, rename or retire shared OneDrive/Mimeo/portal items only within this answer or another explicit authorization, recording the action and verifying the destination. Never delete files or Mimeo items as part of intake processing.

## Archive a file with no newer version

Use this when someone asks to archive a named file that is legacy, outdated or an old draft, and no new revision replaces it. A piece made for one event (for example a flyer with a show date) is archived the same way once the event is over, without a separate request (Kaelyn Gray, 2026-12-29). Archiving changes where a file lives and which sheet lists it. It does not delete anything or approve anything.

1. **Find the file.** Locate it by its exact name in the synced `<Division>/<Product>/<Folder>` folders of the library. If more than one file matches, or none does, stop and ask. Don't archive a file on a similar name.
2. **Move it to `7 Archive`.** Move it into the same product's `7 Archive` folder, with its name and contents unchanged. Check first that no file with that name is already there. If one is, stop and ask; never overwrite it. Confirm afterwards that the file is in `7 Archive` and gone from its old folder. OneDrive may lock a file while it syncs: retry the move once, and if it still fails, report it and leave the sheets alone.
3. **Move the row to the archive sheet.** Find the asset in the Vision Content Library by control ID and asset name. Add it to the **Vision Content Archive** with all its links, `Category` set to `7 Archive`, `Archive Reason` set to `Archive` (or `Retired <YYYY-MM-DD>` when someone asked to retire it), and each moved file's link pointing at its new place in `7 Archive`. Both sheets have the same columns, so the row's other values carry straight over. Start `Notes` with a dated line saying what was moved, from where and to where, and that the new link hasn't been opened in a browser until someone opens it. Read the archive row back, then remove the row from the library.
4. **If only one file of a current asset is archived,** keep the asset in the library. Remove that file's link from its row and note the move with the date.
5. **Update the Post-Sale Hub.** If the piece has a hub row, [update or remove it](#update-the-post-sale-hub-row).
6. **Read back and report.** Confirm the asset is in the archive sheet once and no longer in the library. Report the files moved, the rows moved, and anything left open, such as links not yet opened or rows not found.

**Don't call a file "earlier" without evidence.** A different file size, wording or crop doesn't show which version came first. Say `earlier version` in `Archive Reason` or `Notes` only when a correction, a printed date or revision, or the owner supports it. Otherwise describe the difference and ask. On 2026-12-29 a social post archived as an "earlier version" had to go back in the library because nothing supported the label.

If a file to be archived is also on Mimeo, PartnerZone or Modus, list those copies and ask before retiring them there; moving the OneDrive file doesn't change other platforms.

### Update the Post-Sale Hub row

The Post-Sale Hub is a separate sheet, so changes in the library don't reach it. Whenever a piece is archived, replaced, moved, renamed or removed, search the hub by `File Name`, `Control ID` and `Item` in the same task:

- **Replaced by a new revision:** update `Item`, `Control ID`, `Revision`, `File Name` and, if the folder changed, `Open in OneDrive`.
- **Moved or renamed:** update `File Name` and `Open in OneDrive`.
- **Archived or removed with nothing to replace it:** remove the hub row. Name the row to the person first if they didn't mention the hub.

Keep one hub row per item, not one per size or format. Save, reload and read the row back. On 2026-12-29 the hub still listed 33 pieces whose files had been archived, because this step was missing.

### Duplicate copies in a folder

Files such as `5(1).jpg` or `1 [195bf5db].jpg` are often extra copies. Compare them first: identical checksums mean an exact copy, and for images with different file sizes compare the pixels at full size. Check which file the sheets link to and keep that one, or repoint the link before the other goes. Delete a duplicate only when someone asks for that file to be deleted; otherwise list it for them. A copy of an already archived file moves to `7 Archive` without a row of its own.

## Swap a revision everywhere it's ordered (Vision)

Every revision of existing material replaces the old one wherever print orders are built from it, not just in the library. Kaelyn Gray set this rule on 2026-12-16. It applies to any revision of an existing piece. A brand-new piece doesn't need it.

1. **Print Planner sheets.** In the **Vision Marketing Events** Smartsheet workspace, under **Print Planner**, find the old revision in the **Internal Draft** and **Mimeo Cart** sheets. Search both sheets for the old title and the control ID, because a row may carry either one. Change each row to the new revision, so the next order uses it. Read each changed row back.
2. **Mimeo closing folders, Tradeshow in a Box kits and rep kits.** In Mimeo, find each closing folder, TSIAB and rep kit (for example the NEW Dry Eye Rebrand Rep Kit) that contains the old revision. Searching the document title won't find it inside a kit, so read each kit's contents as in [Mimeo kits and bundles](#mimeo-kits-and-bundles), step 2, and match the old document's library ID. Replace the old revision with the new revision's Mimeo document. For the TSIAB names, see [Tradeshow in a Box ordering](../../../../guides/mimeo-order-tsiab.md). Read each folder or kit again afterwards and check that it now holds the new revision. If Mimeo refuses the new document, cancel without saving, leave the kit as it was and ask the owner; see [size and kit fit](mimeo-publishing.md#new-revision-of-an-existing-piece).
3. **Print portals.** Search both the Employee and Customer Marketplaces for the old piece by product and piece type as well as by title, because a listing's name can differ from the library document's name. Open each match and check which document it prints. Publish the new revision to the marketplaces its audience allows. Once the person has said yes to [the archive question](#retire-an-old-version), set the old listing to **Inactive**. The steps are in [Build and publish in Mimeo](mimeo-publishing.md).
4. **Warehouse stock.** In the Mimeo library, open **Warehouse** and look for printed stock of the old revision, both singles and packs. Print orders use [warehouse stock first](../../../../guides/mimeo-print-ordering.md), so old stock keeps shipping after everything else is swapped. Report the item names and quantities, and ask the owner whether to use up, hold or discard them. Stock often has no preview, so say when the revision can't be confirmed.
5. **OneDrive copies.** Search the synced library for other copies of the old revision under different file names, and open each PDF to read the control ID and revision printed in it. Move them to `7 Archive` only on a yes to the archive question.
6. **Archive the old version in Mimeo.** Once nothing points to the old revision any more, and the person has said yes to [the archive question](#retire-an-old-version), archive its Mimeo document. Don't delete it. To retire the older revision's marketplace products, follow [Build and publish in Mimeo](mimeo-publishing.md).
7. **Report each place.** List each sheet row, closing folder, kit, portal listing, warehouse item and OneDrive copy that you swapped or found, and say whether the old version was archived. If you can't finish a place (for example, no Mimeo access), record it as a remaining action on the Catalog row.

Example: the OptiLIGHT practice brochure moves from the older print build to PB-00029930BE Rev C. Its rows in Internal Draft and Mimeo Cart change to Rev C. On 2026-12-28 every current kit was read: only the NEW Dry Eye Rebrand Rep Kit held the old build, and no TSIAB or closing folder did. The old build was also live on the Employee Marketplace under a different name, so Rev C was published there and the old listing set to Inactive. Mimeo refused the A4 Rev C in the rep kit, so the kit and the old Mimeo document stay as they are, recorded as a remaining action on the Catalog row, until the owner decides.

Avoid: updating the Catalog and Mimeo publishing, then leaving the old title in Mimeo Cart. The next event order would print the outdated version. Also avoid assuming which kits hold a piece; read them.
