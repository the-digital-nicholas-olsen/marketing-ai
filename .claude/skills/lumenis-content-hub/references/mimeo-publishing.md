# Build a print item in Mimeo and publish it to the marketplaces

Owner: Kaelyn Gray (Vision event marketing).
Proposed reviewer: Nicholas Olsen.
Status: draft, written 2026-12-02. The print specs come from the **Print Specs by Asset Type** sheet as read on 2026-12-02. The publish steps come from Mimeo's *Marketplace Publisher's Guide* (v5.3) and the portal behavior observed in the [October 2026 cleanup](../../../../guides/mimeo-library-and-portal-cleanup.md#portal-mechanics). Not yet run end to end on a new piece.

Use this from the [content-hub procedure](adding-content.md#add-to-mimeo) when a new or revised print piece is processed with Mimeo as a destination: a brochure, trifold, one sheet, quote or any other asset type in the specs sheet. The content-hub steps still apply: OneDrive filing, catalog row, placements and intake. This reference adds the Mimeo build and the marketplace publishing.

**Applies to:** the Vision Mimeo account and its two marketplaces (print portals): the **Customer Marketplace** and the **Employee Marketplace**. Aesthetics needs its owner's confirmation before these settings are used there.

**Not for:** ordering prints ([print-order staging](../../../../guides/mimeo-print-ordering.md)), reorganizing the library or portal categories ([library and portal cleanup](../../../../guides/mimeo-library-and-portal-cleanup.md)), or Tradeshow in a Box ([TSIAB ordering](../../../../guides/mimeo-order-tsiab.md)).

## What you need

- The approved print-ready PDF, already filed in OneDrive by the content-hub procedure, and its asset type, product, audience (B2C or B2B), control ID and revision.
- A Mimeo login with library and publisher rights. The person signs in; the AI never handles the password.
- Read access to the **Print Specs by Asset Type** sheet in Vision Marketing Events > Print Planner. The sheet is the live source of print specs; the table below is a dated copy for orientation. Sheet links stay in the internal work system.
- Approval evidence for the audience the piece will reach. A marketplace listing puts the piece in front of shoppers, so filing or a hosted URL is not approval.

## Authorization

A content-hub request that selects Mimeo authorizes uploading the file and building the document in My Library. It also authorizes publishing to the marketplaces in the [audience table](#3-choose-the-marketplaces), as long as the piece's approval for that audience is established. If approval evidence is missing, build the document, stop before publishing, and record "marketplace publish pending: approval" on the catalog row. Category changes in portal admin (add, rename, remove, **Save & Publish**) are not part of this procedure and need the person's explicit OK.

## Mimeo mapping at a glance

| Content type | Print spec row | My Library folder | Marketplaces |
|---|---|---|---|
| Brochure (bound) | Brochure | `<Product line>/Brochures & Sell Sheets` | B2C: Customer + Employee; B2B: Employee |
| Trifold brochure | Trifold Brochure | `<Product line>/Brochures & Sell Sheets` | B2C: Customer + Employee; B2B: Employee |
| One sheet, sell sheet, flyer | One Sheet | `<Product line>/Brochures & Sell Sheets` | B2C: Customer + Employee; B2B: Employee |
| Poster or banner | Ask (no spec row yet) | `<Product line>/Posters & Banners` | Same audience rule, under the product's `Posters & Banners` sub-category |
| Equipment sales quote | Quote | `Quotes/US` or `Quotes/Canada` | **None. Quotes never go to any marketplace.** |
| Form or consent | Ask (no spec row yet) | `<Product line>/Forms & Consents` | Ask |
| Kit | Not built here | `<Product line>/Kits` | Ask |

`<Product line>` is the product's existing library folder, such as `Dry Eye - OptiLight & OptiPLUS` or `OptiLIFT`. Company-wide pieces go in `General & Corporate`. Confirm the folder exists today before uploading. Marketplace categories follow the same product grouping.

## 1. Look up the print spec

Read the specs sheet live and find the row whose **Asset Type** matches the piece. Use every column: Document Type, Color, Impressions, Sheets, Paper Stock, Printing, Full Bleed, Binding, Fold, Ship Folded and Special Instructions.

As read on 2026-12-02:

| Asset type | Document type | Color, impressions | Sheets | Paper stock | Printing | Full bleed | Binding / fold | Special instructions |
|---|---|---|---|---|---|---|---|---|
| Brochure | Bound Document (Letter) | Standard Color, 2 | 1 | 100 lb Glossy White Card | Double-sided | Yes | — | LUM-D-0102 (25.5" x 11" trifold, 100# gloss or silk cover); MIM-D-0603 (full bleed document) |
| One Sheet | Single Sheet (Letter) | Standard Color, 1 | 1 | 100 lb Glossy White Paper | Single-sided | Yes | — | Print to edge (bleed) |
| Trifold Brochure | Single Sheet (Letter) | Standard Color, 2 | 1 | 100 lb Glossy White Paper | Double-sided | Yes | Letter fold, ship folded | Print to edge (bleed) |
| Quote | Bound Document (Letter) | B&W, 7 | 4 | 24 lb Bright White Paper | Double-sided | No | Staple (portrait, 1 staple) | — |

If the piece's asset type has no row, stop and ask for its specs; never borrow the closest row. Once the person gives the specs, offer to add a row to the sheet. If the PDF doesn't fit its row (for example a 25.5" x 11" spread against a letter single sheet, or a page count that doesn't match Sheets), flag it before building.

## 2. Upload and build in My Library

1. **Check for an existing copy first.** Search the Content Library Catalog, the Mimeo Library sheet and Mimeo (My Library, then Folders Shared To Me) for the control ID and title. If the same revision is already built, reuse it and go to step 3. Never upload a duplicate.
2. **Upload** the print-ready PDF to the product folder's file-type subfolder, such as `<Product line>/Brochures & Sell Sheets` ([current structure](../../../../guides/mimeo-library-and-portal-cleanup.md#the-structure-we-landed-on)). Inspect today's folders; don't create new ones.
3. **Build the document** from the uploaded print file with **Build A Document**. Set every field from the spec row: document type, color, paper stock, single- or double-sided, bleed, binding and fold, and ship folded. Enter the codes in Special Instructions exactly as the sheet lists them, and also select any matching option the build screen offers, such as full bleed.
4. **Name it** with the content-hub [file name pattern](adding-content.md#file-names), without the extension: `<Product> <Piece> <Audience or market> <Control ID> Rev <X>`. Quotes use the quote name pattern in [Add to Mimeo](adding-content.md#add-to-mimeo).
5. **Save** the new document. (The ordering guide's "never save from the editor" protects existing items; a new build has to be saved.) Reopen it, check every setting against the spec row, and leave with **Cancel**.
6. Copy the library item's link for the catalog.

## 3. Choose the marketplaces

| Piece | Customer Marketplace | Employee Marketplace |
|---|---|---|
| B2C: patient-facing pieces a practice gives to patients | Yes | Yes |
| B2B: Lumenis-to-practice sales pieces | No | Yes |
| Quote | No | No |
| Draft, internal or `Not content` | No | No |

**Quotes are never added to any marketplace.** Build them in `Quotes` (`US` or `Canada`) and stop after step 2.

Take B2C or B2B from the catalog's `Audience` for the piece. If it isn't recorded or the piece serves both, ask. Don't infer it from the folder alone.

## 4. Publish and configure each product

1. In My Library, select the built document and click **Publish**. Use Publish only to create a new marketplace item; to recategorize an existing one, use the storefront item editor ([portal mechanics](../../../../guides/mimeo-library-and-portal-cleanup.md#portal-mechanics)), or a duplicate is created.
2. Tick the marketplaces from step 3 and click **Publish To All Checked**.
3. Open each product link on the Configure Products screen. Each marketplace gets its own Product Settings screen; configure both.
4. Set:

| Setting | Value |
|---|---|
| Display Name | The catalog's plain asset name, such as `OptiLIGHT Patient Brochure US`. No control ID or file extension. |
| Status | Active, with no date range unless the piece expires. |
| Categories | The product's existing category and, where it has one, the matching sub-category. Wait for the checkboxes to load before ticking. Don't add or rename categories here. |
| Tags | Control ID, product name and the 9-digit product code if there is one. |
| Product Description | One line on what the piece is and who it's for. |
| Document Preview | Mimeo-generated preview. |
| Section Selection | Disabled. Mimeo doesn't offer it for brochures and flyers. |
| Product Approval, Min/Max Quantity, Markup | Leave the marketplace defaults unless the person says otherwise. Pricing stays out of this repository. |

5. Click **Save Changes**. If a generic error appears, read the item back before retrying; it often saved anyway.
6. **Read back on each storefront:** the product is Active, appears under the right category, and opens the right document and revision. Copy its **Product Details Link**.

## 5. Record the result

Do this in the same run as the content-hub catalog update:

- **Catalog row:** `Mimeo` gets the library item link. The customer print-order field gets the Customer Marketplace Product Details Link, and only when the piece was published there and read back. An Employee Marketplace or library link is never a customer print link.
- **Placements:** one row each for the library item and each marketplace product.
- **Mimeo Library sheet:** add or update the item's row.
- Record anything not finished on the catalog row, such as "Customer Marketplace publish pending: approval".

## New revision of an existing piece

Build and publish the new revision as above. Set the older revision's marketplace products to **Inactive** only when the person authorizes retiring it, and don't delete them or the library item. Update the catalog lifecycle as in [Retire an old version](adding-content.md#retire-an-old-version).

## Examples

Good: "OptiLIGHT Patient Brochure US PB-00032060 Rev C built as a Trifold Brochure from the specs sheet (letter fold, ship folded, bleed). B2C, so it's published to both marketplaces under OptiLIGHT. Both products are Active and open Rev C. Customer Marketplace link added to the catalog."

Good: "The specs sheet has no Poster row, so I uploaded the file but didn't build or publish it. Please send the poster specs and I'll add the row."

Avoid: publishing a B2B sales brochure to the Customer Marketplace, adding a quote to either marketplace, or reusing the Brochure specs for a piece whose asset type isn't in the sheet.

## Sources and open items

Sources: the **Print Specs by Asset Type** sheet (Vision Marketing Events > Print Planner), read 2026-12-02; Mimeo's *Marketplace Administrator's Guide* and *Marketplace Publisher's Guide* v5.3 with the approval workflow addendum (a customer-supplied PDF, not stored here); Kaelyn Gray's audience rule for the two marketplaces; and the October 2026 library and portal cleanup.

Open items:

- Where the LUM-D and MIM-D finishing codes go on today's Build A Document screen hasn't been confirmed; Special Instructions is the assumption.
- The sheet had a Raffle Certificate row on 2026-11-09 that was gone by 2026-12-02. Confirm whether it should come back.
- One Sheet (single-sided) and Trifold Brochure (double-sided) were inferred from their impression counts when the sheet was set up. Confirm them.
- The Publisher's Guide screens are older than the current Mimeo site and may have moved.
- Not yet run end to end on a live piece, and not tested for Aesthetics.
