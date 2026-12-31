# Build a print item in Mimeo and publish it to the marketplaces

Owner: Kaelyn Gray (Vision event marketing).
Proposed reviewer: Nicholas Olsen.
Status: draft, written 2026-12-02. The print specs come from the **Print Specs by Asset Type** sheet as read on 2026-12-02. The publish steps come from Mimeo's *Marketplace Publisher's Guide* (v5.3) and the portal behavior observed in the [October 2026 cleanup](../../../../guides/mimeo-library-and-portal-cleanup.md#portal-mechanics). Run end to end once on 2026-12-08: a two-page B2B one-pager, built as a One Sheet and published to the Employee Marketplace only. Run again on 2026-12-11 for two Canada equipment quotes, uploaded straight into `Print Files` and built as Bound Documents in `Quotes/Canada`. Run on 2026-12-28 for a B2B trifold brochure in Letter and A4, built as Bound Documents and published to the Employee Marketplace. The screen notes below come from those runs.

Use this from the [content-hub procedure](adding-content.md#add-to-mimeo) when a new or revised print piece is processed with Mimeo as a destination: a brochure, trifold, one sheet, quote or any other asset type in the specs sheet. The content-hub steps still apply: OneDrive filing, catalog row, placements and intake. This reference adds the Mimeo build and the marketplace publishing.

**Applies to:** the Vision Mimeo account and its two marketplaces (print portals): the **Customer Marketplace** and the **Employee Marketplace**. Aesthetics needs its owner's confirmation before these settings are used there.

**Not for:** ordering prints ([print-order staging](../../../../guides/mimeo-print-ordering.md)), reorganizing the library or portal categories ([library and portal cleanup](../../../../guides/mimeo-library-and-portal-cleanup.md)), or Tradeshow in a Box ([TSIAB ordering](../../../../guides/mimeo-order-tsiab.md)).

## What you need

- The approved print-ready PDF, already filed in OneDrive by the content-hub procedure, and its asset type, product, audience (B2C or B2B), control ID and revision. **Mimeo gets the print-ready PDF only, never the digital (screen) version**, even when both are supplied. The digital file goes to OneDrive, Modus and PartnerZone only.
- A Mimeo login with library and publisher rights. The person signs in; the AI never handles the password.
- Read access to the **Print Specs by Asset Type** sheet in Vision Marketing Events > Print Planner. The sheet is the live source of print specs; the table below is a dated copy for orientation. Sheet links stay in the internal work system.
- Approval evidence for the audience the piece will reach. A marketplace listing puts the piece in front of shoppers, so filing or a hosted URL is not approval. Brochures supplied for processing follow the [standing rule](#authorization) instead.

## Authorization

A content-hub request that selects Mimeo authorizes uploading the file and building the document in My Library. It authorizes publishing only to the portals the person chose ([step 3](#3-choose-the-marketplaces)), as long as the piece's approval for that audience is established. If approval evidence is missing, build the document, stop before publishing, and record "marketplace publish pending: approval" on the catalog row.

**Brochures are always published** (Kaelyn Gray, 2026-12-28). When Vision event marketing supplies a brochure's final print file for processing, publish it as part of the same job without a separate request or a separate approval check. This is the one exception to asking where a piece goes. The Employee Marketplace gets B2B and B2C brochures, the Customer Marketplace gets B2C only. Bound and trifold brochures both count. Still stop and ask if the file is marked draft, internal or superseded, if its audience isn't clear, or if someone has said it isn't approved or shouldn't be published. The rule covers the marketplace step only; it isn't evidence of clinical or regulatory approval. Other asset types keep the approval check above, and quotes are never published.

Category changes in portal admin (add, rename, remove, **Save & Publish**) are not part of this procedure and need the person's explicit OK.

## Mimeo mapping at a glance

| Content type | Print spec row | My Library folder (built document) | Marketplaces |
|---|---|---|---|
| Brochure (bound) | Brochure (Letter) or A4 Brochure, by size | `<Product line>/Brochures & Sell Sheets` | B2C: Customer + Employee; B2B: Employee |
| Trifold brochure | Trifold Brochure | `<Product line>/Brochures & Sell Sheets` | B2C: Customer + Employee; B2B: Employee |
| One sheet, sell sheet, flyer | One Sheet | `<Product line>/Brochures & Sell Sheets` | B2C: Customer + Employee; B2B: Employee |
| Poster or banner | Ask (no spec row yet) | `<Product line>/Posters & Banners` | Same audience rule, under the product's `Posters & Banners` sub-category |
| Equipment sales quote | Quote | `Quotes/US` or `Quotes/Canada` | **None. Quotes never go to any marketplace.** |
| Form or consent | Ask (no spec row yet) | `<Product line>/Forms & Consents` | Ask |
| Closing folder kit | Not built here ([how](#build-a-closing-folder-kit)) | `<Product line>` itself, beside the product's other closing folders | **None.** It holds a quote. |
| Other kit | Not built here | `<Product line>/Kits` | Ask |

The folder column is where the **built document** is saved. The uploaded **print file** always goes in the top-level `Print Files` folder in My Library, which holds print files only (no subfolders).

`<Product line>` is the product's existing library folder, such as `Dry Eye - OptiLight & OptiPLUS` or `OptiLIFT`. Company-wide pieces go in `General & Corporate`. Confirm the folder exists today before uploading. Marketplace categories follow the same product grouping.

Not every product folder has file-type subfolders. On 2026-12-15 `Duet-Trio` had none: its brochures, clinical book and ROI piece sit directly in it. Where the subfolder doesn't exist, save in the product folder itself and don't create it.

## 1. Look up the print spec

Read the specs sheet live and find the row whose **Asset Type** matches the piece. Use every column: Document Type, Color, Impressions, Sheets, Paper Stock, Printing, Full Bleed, Binding, Fold, Ship Folded and Special Instructions.

As read on 2026-12-02 (One Sheet page rule added 2026-12-08; Brochure renamed Brochure (Letter) and A4 Brochure added 2026-12-31):

| Asset type | Document type | Color, impressions | Sheets | Paper stock | Printing | Full bleed | Binding / fold | Special instructions |
|---|---|---|---|---|---|---|---|---|
| Brochure (Letter) | Bound Document (Letter) | Standard Color, 2 | 1 | 100 lb Glossy White Card | Double-sided | Yes | — | LUM-D-0102 (25.5" x 11" trifold, 100# gloss or silk cover); MIM-D-0603 (full bleed document) |
| A4 Brochure | Bound Document (Letter) | Standard Color, 2 | 1 | 100 lb Glossy White Card | Double-sided | Yes | — | MIM-D-5052 (24.81" x 11.69" trifold, A4 folded, 270gsm (100#) glossy or silk cover); MIM-D-0603 (full bleed document) |
| One Sheet | Single Sheet (Letter) | Standard Color, 1 (2 for a two-page PDF) | 1 | 100 lb Glossy White Paper | Single-sided for 1 page; double-sided for 2 pages | Yes | — | Print to edge (bleed). 1 page: single-sided. 2 pages: double-sided, 2 impressions (still a one-pager). |
| Trifold Brochure | Single Sheet (Letter) | Standard Color, 2 | 1 | 100 lb Glossy White Paper | Double-sided | Yes | Letter fold, ship folded | Print to edge (bleed) |
| Quote | Bound Document (Letter) | B&W, 7 | 4 | 24 lb Bright White Paper | Double-sided | No | Staple (portrait, 1 staple) | — |

If the piece's asset type has no row, stop and ask for its specs; never borrow the closest row. Once the person gives the specs, offer to add a row to the sheet. If the PDF doesn't fit its row (for example a 25.5" x 11" spread against a letter single sheet, or a page count that doesn't match Sheets), flag it before building.

A two-page letter PDF is a one-pager with two sides, not a mismatch: build it as a One Sheet, double-sided, 2 impressions, and don't ask. Three or more pages isn't a one-pager; find its row or ask.

An 8-page quote PDF (the 2-page quote, the credit application and authorization, and 4 pages of terms) fits the Quote row's 4 sheets double-sided, even though the row says 7 impressions. Existing Canada quotes in `Quotes/Canada` are built that way. Build it and don't ask.

## 2. Upload and build in My Library

1. **Check for an existing copy first.** Search the Vision Content Library and Mimeo (My Library, then Folders Shared To Me) for the control ID and title. If the same revision is already built, reuse it and go to step 3. Never upload a duplicate.
2. **Upload** the print-ready PDF (never the digital version) to the `Print Files` folder in My Library. Select that folder, then click **Upload**. The built document goes in the product folder's file-type subfolder (step 5). Inspect today's folders; don't create new ones. If the print file lands somewhere else, select it, click **Move/Copy**, choose `Print Files` and click **Move** (print files can be moved but not copied). Attaching a local file needs a browser that can upload files. Claude in Chrome can, and on 2026-12-28 the Claude desktop app's built-in browser could too, with its file upload tool (earlier versions couldn't). If the upload tool is missing or refuses the file, the person attaches it and the agent carries on once the upload shows **Upload Complete**.
3. **Build the document** from the uploaded print file with **Create a Document Now** (Build A Document). Set every field from the spec row: document type, color, paper stock, single- or double-sided, bleed, binding and fold, and ship folded. Enter the codes in Special Instructions exactly as the sheet lists them, and also select any matching option the build screen offers, such as full bleed. A Single Sheet (Letter) row is the product **Flyers & Sell Sheets › Data Sheet or Flyer**. On that screen (2026-12-08) Paper Stock and **Print To Edge** are the settings to change. A two-page PDF prints front and back on one sheet automatically. There is no Special Instructions field on this screen; the "Print to edge (bleed)" instruction is met by Print To Edge **Enabled**.

   **Quotes** (observed 2026-12-11): from **Create** next to the uploaded file, choosing **Stapled & Loose Pages** opens the **Bound Document (Letter)** builder with the file already added; click **Continue**. Staple (Portrait: 1 staple) and Duplex are the defaults. Set **Black and White Printing** first, then the paper: switching to B&W resets the paper to 20 lb, so choose **24 lb Bright White Paper** after it. Leave No Cover. To check the result, open an existing quote in `Quotes/Canada` and compare: the settings and price should match.
4. **Name it** with the content-hub [file name pattern](adding-content.md#file-names), without the extension: `<Product> <Piece> <Audience or market> <Control ID> Rev <X>`. Quotes use the quote name pattern in [Add to Mimeo](adding-content.md#add-to-mimeo). The name is set on the save screen (**Save As**), not in the builder's title bar, which keeps the uploaded file's name.
5. **Save** the new document. A bound document with no cover first asks "You have not selected a cover with your binding. Continue?"; answer yes for quotes. The Claude desktop app's built-in browser can't show this dialog and answers no, so the save doesn't happen: there, ask the person to click Save themselves, or have that one confirmation return yes in the page for this message only. On the save screen choose **Save To** (the product folder's file-type subfolder from the [mapping table](#mimeo-mapping-at-a-glance), such as `<Product line>/Brochures & Sell Sheets`; see the [current structure](../../../../guides/mimeo-library-and-portal-cleanup.md#the-structure-we-landed-on)), **Save As** (the name) and a one-line **Description**. (The ordering guide's "never save from the editor" protects existing items; a new build has to be saved.) Reopen it, check every setting against the spec row, and leave with **Cancel**.
6. Copy the library item's link for the catalog: the item's link in the library list, `…/Builders/OpenStoreItemDocument.aspx?StoreItemId=<id>&section=library`. Keep the `StoreItemId` for step 4.

**Trifold Brochure** (observed 2026-12-15, a 2-page letter landscape print PDF): **Create** next to the uploaded file, then the **Brochures** product group, opens the builder as a flat Single Sheet / Flyer on 28 lb paper. Change **Product Type** to **Landscape › 3 Panel Letter Fold Brochure** (Ship becomes **Folded**), **Paper Stock** to **100 lb Glossy White Paper** and **Print To Edge** to **Enabled**. Both pages print front and back on one sheet. This confirms the Trifold Brochure row as double-sided.

**Brochure, bound** (observed 2026-12-28, two-page trifold spreads in Letter, 25.5" x 11", and A4, 24.81" x 11.69"): build each size as its own document.

1. Click **Create** next to the uploaded file, choose **Stapled & Loose Pages** and click **Continue**. The **Bound Document (Letter)** builder opens with the file added. The A4 size uses the same builder.
2. Set **Paper Stock** to **100 lb Glossy White Card**, for both sizes (confirmed by Kaelyn Gray, 2026-12-31). Don't copy the stock from an older build without checking it: the Letter Digital Duet brochure was on Paper until 2026-12-31.
3. Tick **Rotate the back of each sheet 180°**, as the existing Digital Duet brochure builds do.
4. Open **Special Instructions** and select two codes: **MIM-D-0603** (full bleed document) for both sizes, plus **LUM-D-0102** for the Letter trifold or **MIM-D-5052** for the A4 trifold. Show only the selected instructions to check that exactly two are on.
5. Save it as in steps 4 and 5 above, with the size in the name, then reopen it and check the settings.

The special instructions list is on this Bound Document screen, unlike the Data Sheet or Flyer one.

## 3. Choose the marketplaces

**Brochures:** don't ask. Publish by audience, using the second table below, under the [standing rule and its exceptions](#authorization).

**Everything else:** publish only where the person chose in [the destination question](adding-content.md#ask-where-it-goes):

| Their choice | What to do |
|---|---|
| Library only | Stop after step 2, then [record the result](#5-record-the-result). Say in `Notes` that it's in the Mimeo library only. |
| Employee portal | Publish to the Employee Marketplace |
| Customer portal | Publish to the Customer Marketplace |
| Both portals | Publish to both |

For a piece that isn't a brochure, "put it in Mimeo" isn't a choice of portal: ask. Use this table to place brochures, for your recommendation on other pieces, and as the limit on what may be published without a further check:

| Piece | Customer Marketplace | Employee Marketplace |
|---|---|---|
| B2C: patient-facing pieces a practice gives to patients | Yes | Yes |
| B2B: Lumenis-to-practice sales pieces | No | Yes |
| Quote | No | No |
| Draft, internal or `Not content` | No | No |

**Quotes are never added to any marketplace.** Build them in `Quotes` (`US` or `Canada`) and stop after step 2.

Take B2C or B2B from the catalog's `Audience` for the piece. If it isn't recorded or the piece serves both, ask. Don't infer it from the folder alone.

## 4. Publish and configure each product

1. **Open the publish page yourself; the agent publishes, not the person.** In My Library, **Publish** opens the marketplace in a new tab, which a browser driven by an agent may block. Instead, open `https://marketplace.mimeo.com/PublishNewCatalogItems.aspx?StoreItemId=<id>&` in the same tab, using the `StoreItemId` from step 2.6. It's the same **Publish Products** page; opening it publishes nothing. Don't ask the person to click Publish. Use Publish only to create a new marketplace item; to recategorize an existing one, use the storefront item editor ([portal mechanics](../../../../guides/mimeo-library-and-portal-cleanup.md#portal-mechanics)), or a duplicate is created.
2. Tick the marketplaces from step 3, choose each one's category in its row, and click **Publish To All Checked**. On this page the Employee Marketplace is listed as **Lumenis Employee Print Portal** and the Customer Marketplace as **Lumenis Vision Customer Print Portal**. Leave **Lumenis** and **Lumenis Distributor Portal** unticked.

   **No matching category in a marketplace.** If a marketplace's category list has nothing for the product (on 2026-12-15 the Customer Marketplace had no Digital Duet category), don't publish that marketplace under another product's category. Stop and ask the person; adding a category is a portal admin change ([Authorization](#authorization)). With their OK:
   1. In Marketplace administration (`marketplace.mimeo.com/AdminConsole.aspx`), click **Edit** on that marketplace, then **Categories**.
   2. In **Category Name**, use the name the other marketplace already uses for the product (for example `Digital Duet & Digital Trio`), with **Parent Category** None. The name field opens a **Model Editor** that saves `&` as the text `&amp;`; after its **Save**, correct the field to the plain name before clicking **Save »**.
   3. A new category lands at the bottom of **Current Hierarchy**. Move it into alphabetical place with **Up**, as in the other marketplace, then click **Save & Publish**. Nothing goes live until then.
   4. Reopen the publish page. The new category is now in that marketplace's row. Publishing one marketplace at a time is fine.
3. Mimeo then opens each product's settings on its storefront. Each marketplace gets its own Product Settings screen; configure each one you published to.
4. Set:

| Setting | Value |
|---|---|
| Display Name | The catalog's plain asset name, such as `OptiLIGHT Patient Brochure US`. No control ID or file extension. |
| Status | Active, with no date range unless the piece expires. |
| Categories | The product's existing category and, where it has one, the matching sub-category. Wait for the checkboxes to load before ticking. Don't add or rename categories here; a missing category is added in portal admin (step 2). |
| Tags | Control ID, product name and the 9-digit product code if there is one. |
| Product Description | One line on what the piece is and who it's for. |
| Document Preview | Mimeo-generated preview. |
| Section Selection | Disabled. Mimeo doesn't offer it for brochures and flyers. |
| Product Approval, Min/Max Quantity, Markup | Leave the marketplace defaults unless the person says otherwise. Pricing stays out of this repository. |

   Clicking the display name opens a pop-up **Model Editor**: replace the text there and click its **Save**, or the change is lost. Product Description is a rich-text editor; click inside it before typing. Check the name, tags and description took before saving the page. Wait for the page to finish loading before clicking the name: on 2026-12-28 the pop-up didn't open, or the typed name was lost, while the page was still settling.

5. Click **Save Changes**. If a generic error appears, read the item back before retrying; it often saved anyway.
6. **Read back on each storefront:** the product is Active, appears under the right category, and opens the right document and revision. Copy its **Product Details Link**. If the storefront gives no stable product link (on 2026-12-08 the product page used only a `#name=` address that changes), record the category link and label it with the portal, category and exact item name.

## 5. Record the result

Do this in the same run as the content-hub catalog update:

- **Vision Content Library row:** `Mimeo` gets the library item link of the built document. When there is more than one size, `Mimeo` gets Letter and the others go in `Mimeo - A4`, `Mimeo - 11x17` or `Mimeo - 24x36`. Don't record marketplace links or the uploaded print file; say in `Notes` which marketplaces the piece is published on.
- **Quotes:** no row in the Vision Content Library or any other hub sheet. The `Quotes` folder in Mimeo is the only record ([find a quote](hub-structure.md#equipment-sales-quotes)).
- Record anything not finished on the catalog row, such as "Customer Marketplace publish pending: approval".

## New revision of an existing piece

Build and publish the new revision as above. Set the older revision's marketplace products to **Inactive** only when the person authorizes retiring it, and don't delete them or the library item. Update the catalog lifecycle as in [Retire an old version](adding-content.md#retire-an-old-version). For Vision, also put the new revision in every Mimeo closing folder, Tradeshow in a Box and rep kit that held the old one, and update the Print Planner's Internal Draft and Mimeo Cart sheets. Then, with the same authorization, archive the old Mimeo document; don't delete it. See [swap a revision everywhere it's ordered](adding-content.md#swap-a-revision-everywhere-its-ordered-vision).

**Size and kit fit.** Before swapping, compare the new document's page size and finishing with the old one's. On 2026-12-28 Mimeo refused to add an A4 trifold (special instruction MIM-D-5052) to a bundle that already held the Letter trifold (LUM-D-0102), saying its special instructions were "incompatible with the bundle attribute". Cancel without saving, and ask the owner for a Letter-size print file or another decision. Don't change the finishing or take the old piece out of the kit to get past the message. Only that one bundle was tried, so whether a `Kit` accepts the A4 trifold isn't known.

## Change the settings of a piece that's already in use

Use this to correct a built document in place, such as its paper stock, when the file and revision stay the same. Observed 2026-12-31 on the Letter Digital Duet brochure.

**Saving a document breaks every kit and bundle that holds it.** Each kit is tied to the version it was built with. After the save, the kit says it "is broken and cannot be opened or ordered", with the item marked **Version Mismatch**, until it's updated. Do all of these steps in one sitting:

1. **Before saving, list the kits that hold the document.** Search `*` with item type **Custom Kit** in **All Library Folders**, and read each kit's contents ([how](adding-content.md#mimeo-kits-and-bundles)). Note each kit's items and quantities.
2. **Change the setting and click Save**, not **Save As New**. Reopen the document and check it.
3. **Repair each kit.** Open it, check that only this document is listed under the errors, and click **Update To The Latest** on its row. If anything else is listed, stop and ask instead of using **Update All To Latest**. Compare the items and quantities with your list, then choose **Save / Exit › Save**.
4. **Reopen every kit** and check that it opens in the builder with the same contents.
5. **Check the marketplace listings** of the document and of any kit that is published. The brochure's listing updated by itself and showed the new **Revised** date.

Avoid: saving the document and stopping there. Reps can't order the broken kits, and nothing on the document warns you.

## Build a closing folder kit

A closing folder is a Mimeo kit that a rep orders to close a sale for one product. It bundles existing library items. Nothing is uploaded or printed to build it, and it never goes to a marketplace because it holds a quote.

**Contents** (as in every Vision closing folder on 2026-12-17: OptiLIFT, OptiLIGHT & OptiPLUS, OptiPLUS, triLIFT, UltraPulse Alpha and Digital Duet & Trio):

| Item | Quantity | Which one |
|---|---|---|
| `Lumenis Pocket Folders` | 1 | The warehouse (inventoried) item every closing folder uses |
| Equipment quote | 1 each | The product's current US quote in `Quotes`. If two copies share a name, use the one the other closing folders use (on 2026-12-17, the copy last modified most recently). When one closing folder covers more than one product or configuration, it holds one quote for each, for example the Digital Duet and Digital Trio quotes. Ask which to include. |
| B2C patient brochure | 1 | The product's current patient piece, letter print version |
| B2B practice brochure | 1 | The product's current practice piece, **letter** print version, not A4 |

Packaging: **Shrinkwrap Entire Kit** on. Leave "Arrange items exactly as specified" off.

**Inputs:** the product, and the quote and two brochures. Find candidates with a library-wide search (**Search › Advanced Search Options**, folder option **All Library Folders**), and skip anything in `Archive` or `My Uploaded Print Files`. If the product has more than one current B2C or B2B piece, or no current quote, stop and ask; don't pick the closest match.

**Name and folder:** `<Product> Closing Folder`, naming every product it covers (for example `Digital Duet & Trio Closing Folder`), saved in the product's library folder itself, not a subfolder. Search `*closing*` across all folders first; if the product already has one, update that kit instead of adding a second. To update one, open it, add or remove items as in steps 2 and 3, and use **Save / Exit › Save**, which overwrites that kit. To rename it, select it in the library and use **Rename**. Read it back afterwards. Renaming a library document also updates its name in the kits that hold it (seen 2026-12-28 on the Digital Duet & Trio kit), so there's no need to remove and re-add it. It doesn't rename the print file, the marketplace listing or the names in Smartsheet; change those separately.

**Build it.** **Clone** is unavailable for kits in My Library, so start from an existing closing folder and save a copy:

1. Open an existing closing folder from the library. The kit builder opens.
2. Click **Content**, open each item's folder, hover over the item and click **Add Item**. When all three new items are selected, click **Add Items**.
3. Click each item you're replacing, then the ⊗ at its top-right corner to remove it. Keep `Lumenis Pocket Folders`. Removing an item doesn't save anything.
4. Click **Save / Exit › Save As New**. Never **Save**: that overwrites the closing folder you started from.
5. On the save screen set **Save To** (the product folder) and **Save As** (the name), then **Save**.
6. Read it back. Reopen the source kit and the new one and check the item lists: the source is unchanged and the new kit has the pocket folder, quote, B2C and B2B items, each quantity 1, with shrink-wrap on. The kit's library link holds the list in the hidden field `mimeoKittingKitJSONHidden`, which can be read without opening the builder.

Then record the kit in the `Notes` of each library asset it contains; the kit gets no row of its own ([how](adding-content.md#mimeo-kits-and-bundles)). Don't publish it.

**Add it to the Print Planner.** Each closing folder has a block in both the **Internal Draft** and **Mimeo Cart** sheets of Vision Marketing Events > Print Planner. The blocks sit together after the other closing folders, each followed by one blank row:

1. A kit row: `Notes` reads `Plastic wrap together + FOLDERS`, and `Print File Name` holds the kit's name linked to its Mimeo library page. Copy the highlight from an existing kit row with the format painter, from `Notes` through the last column (`Owner` included).
2. One row per item in the kit: `Notes` reads `Included in closing folder`, and `Print File Name` holds the item's exact Mimeo name linked to its library page (for `Lumenis Pocket Folders`, the warehouse item's folder link). These rows keep the plain component format.

Leave quantities blank unless the person gives them. Save each sheet and read the block back, links included. See [Smartsheet working tips](../../../../divisions/vision/smartsheet/smartsheet-working-tips.md) for the browser steps.

## Examples

Good: "Digital Duet & Trio Closing Folder in `Duet-Trio`: built with Save As New from the UltraPulse Alpha closing folder, then the Digital Trio quote added with Save and the kit renamed in the library. It holds a pocket folder, the Digital Duet and Digital Trio US quotes, the Digital Duet SLT patient brochure and the Duet-Trio practice brochure (letter print), 1 of each, shrink-wrapped. Read back; the source kit is unchanged. Not published, because it holds quotes."

Good: "OptiPLUS Closing Folder in `OptiLIGHT & OptiPLUS`: built with Save As New from the OptiLIGHT & OptiPLUS closing folder, which is unchanged. It holds a pocket folder, both current OptiPLUS US quotes (OptiPlus, and OptiPlus & AES Upgrade), the OptiPLUS patient flyer and the OptiLIGHT And OptiPLUS letter practice brochure, 1 of each, shrink-wrapped. Cataloged and added to both Print Planner sheets, kit row highlighted and every item linked; quantities left for the person."

Good: "OptiLIGHT Patient Brochure US PB-00032060 Rev C built as a Trifold Brochure from the specs sheet (letter fold, ship folded, bleed). B2C, so it's published to both marketplaces under OptiLIGHT. Both products are Active and open Rev C. Customer Marketplace link added to the catalog."

Good: "B2B brochure supplied as Letter and A4 print files: built as two Bound Documents on 100 lb Glossy White Card, each with its own trifold code, and published to the Employee Marketplace in the same job under the brochure rule. Not on the Customer Marketplace, because it's B2B."

Good: "The file name says DRAFT, so I built the brochure but didn't publish it. Is this the final version?"

Good: "The specs sheet has no Poster row, so I uploaded the file but didn't build or publish it. Please send the poster specs and I'll add the row."

Good: "Two-page B2B comparison one-pager: built from the print PDF only as a One Sheet, double-sided, 100 lb Glossy, Print To Edge on. Published to the Lumenis Employee Print Portal under OptiLIFT by opening the publish page directly. Active and read back; the category link and item name are on the catalog row."

Avoid: publishing a B2B sales brochure to the Customer Marketplace, adding a quote to either marketplace, reusing a brochure row's specs for a piece whose asset type isn't in the sheet, uploading the digital PDF to Mimeo, leaving the print file in a product folder instead of `Print Files`, or asking the person to click Publish.

## Sources and open items

Sources: the **Print Specs by Asset Type** sheet (Vision Marketing Events > Print Planner), read 2026-12-02; Mimeo's *Marketplace Administrator's Guide* and *Marketplace Publisher's Guide* v5.3 with the approval workflow addendum (a customer-supplied PDF, not stored here); Kaelyn Gray's audience rule for the two marketplaces; the October 2026 library and portal cleanup; Kaelyn Gray's print-only, Print Files folder and two-page one-pager rules and her decision that the agent publishes without the person clicking (2026-12-08); and the end-to-end run on 2026-12-08, which observed the Data Sheet or Flyer build screen, the save screen, the direct publish page and the storefront settings.

Open items:

- The LUM-D and MIM-D finishing codes go in Special Instructions on the Bound Document screen (confirmed 2026-12-28). The Data Sheet or Flyer screen has no such field.
- The sheet had a Raffle Certificate row on 2026-11-09 that was gone by 2026-12-02. Confirm whether it should come back.
- Trifold Brochure (double-sided) was inferred from its impression count when the sheet was set up. Confirm it. One Sheet was confirmed 2026-12-08: 1 page single-sided, 2 pages double-sided.
- Uploading straight into `Print Files` (select the folder, then **Upload**) and building from there was run on 2026-12-11 with two quotes; their print files stay in `Print Files` like every other piece.
- On 2026-12-11 the `Quotes` folder had only a `Canada` subfolder. Where US quotes are built today is unconfirmed; check before creating `Quotes/US`.
- The Quote row in the specs sheet says 7 impressions; current quote PDFs are 8 pages (8 impressions on 4 sheets). Confirm and correct the sheet.
- The Publisher's Guide screens are older than the current Mimeo site and may have moved.
- Closing folder kits: the contents and steps come from the five Vision closing folders read on 2026-12-17, and the UltraPulse Alpha and Digital Duet & Trio kits Kaelyn Gray asked to be built that day. The Duet kit was first built with the Digital Duet quote only; Kaelyn Gray then asked for the Digital Trio quote to be added and the kit renamed. Starting a kit from scratch (the builder's **Create a Kit**) hasn't been tried. Aesthetics closing folders haven't been checked.
- Run end to end once on the Employee Marketplace only. Bound brochures were run on the Employee Marketplace on 2026-12-28. The Customer Marketplace publish of a bound brochure and Aesthetics are untested.
- 2026-12-15: a B2C trifold (Digital Duet SLT Patient Brochure, PB-00076030 Rev B) was built and published to both marketplaces. Adding the missing Customer Marketplace category followed Kaelyn Gray's OK for that piece. The Customer Marketplace's settings screen and storefront behaved like the Employee one, again with no stable product link. Folding the earlier "Employee Marketplace only" and "Trifold inferred" notes into the status line is left to the open Canada-quotes branch, which edits those lines.
