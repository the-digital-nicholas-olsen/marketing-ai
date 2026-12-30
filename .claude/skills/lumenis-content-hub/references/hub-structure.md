# How the content hub is organised

Applies to the **Vision Content Repository Hub** Smartsheet workspace and the **Sales & Success Assets** library on the Lumenis Vision US MKT SharePoint site. State as of 2026-10-19; Smartsheet sheets updated 2026-12-28.

## Where the files are

| Place | What it holds | Who uses it |
|---|---|---|
| OneDrive / SharePoint, Sales & Success Assets library | Every finished file and its source files, organised as below | Everyone with site access |
| Mimeo (print portal) | Print-ready documents, print files, warehouse stock and equipment sales quotes | Print ordering, sales quotes |
| PartnerZone | Lumenis global portal for distributors and partners | Downloading global material |
| Modus | Rep-facing app content; digital PDF (print-ready only when no digital version exists and the person approves); uploads go through Media Manager | Sales reps |

### OneDrive folder scheme

`<Division>/<Product>/<Folder>`

- **Division:** `Eye Care` or `Aesthetics`. A device sold by both divisions (triLIFT, UltraPulse and CO2, M22) has a product folder under each. A file is filed by whether its content is eye-focused or aesthetics-focused, not by the portal it came from.
- **Product (Eye Care):** OptiLIGHT, OptiLIFT, OptiPLUS, Digital Duet, triLIFT, CO2, Antares, Retina and Glaucoma Lasers, Optima IPL and M22, Shared. Combined OptiLIGHT and OptiPLUS pieces sit under OptiLIGHT.
- **Product (Aesthetics):** triLIFT, UltraPulse, AcuPulse, Stellar M22, Other. (Aesthetics has `Other` where Eye Care has `Shared`, as seen 2026-12-30.)
- **Folder:**

| Folder | Put here |
|---|---|
| `1 Patients` | Patient-facing brochures, posters, waiting-room videos, consent and education pieces |
| `2 Practice Marketing` | Material a practice uses to promote itself: social kits, ads, logos, press and web assets |
| `3 Training and Operation` | User manuals, quick reference guides, protocols, treatment logs, operator training |
| `4 Clinical Evidence` | Studies, white papers, clinical books, case studies, expert opinions |
| `5 Sales` | Lumenis-to-practice sales pieces: B2B brochures, decks, one-pagers, spec sheets, ROI tools |
| `6 Source Files` | Editable and working files: InDesign packages, PSD, AI, raw images and video |
| `7 Archive` | Superseded, old-brand or legacy material kept for reference |

#### Tell an old logo from the current one

Use this to decide whether a piece is "old-brand". Checked against lumenis.com on 2026-12-28.

| Logo on the piece | What it looks like |
|---|---|
| **Current** | All-caps "LUMENIS" in black or white with a slanted serif "L". No circle symbol or tagline beside it. The website header may show an anniversary version. The rules are in the [corporate design system](../../../../assets/design-system/lumenis-corporate/README.md). |
| **Old** | A circle symbol with a "U"-shaped swoosh, then thin mixed-case "Lumenis®". Often navy, but also grey, white or reversed. The tagline may be "Energy to Healthcare" or "Energy to Eye Care", or missing. "Official Distributor" under the same symbol is also old. |
| **Older still** | The circle symbol with capital "LUMENIS" and "Enhancing Life. Advancing Technology." |

- **Look at the pages.** A text search for the tagline misses pieces where it is artwork. Check the front, the back and the inside pages.
- **Check each version.** The Letter, print and web files of one piece can carry different logos.
- **Don't go by a product logo alone.** LumeProbe has its own circle symbol, which isn't the old Lumenis logo.
- **An old logo doesn't make a document obsolete.** For an operator manual or treatment protocol, check whether it is the only copy on file and tell the requester before archiving it.

To archive a piece, follow [archive a file with no newer version](adding-content.md#archive-a-file-with-no-newer-version), including its catalog and placement updates.

Three review folders sit at the top level: `_duplicates-to-review` (identical extra copies), `_other-languages-to-review` and `_unfiled-to-review`. Do not use files from them.

Folders whose names start with `(delete)` are left over from the old layout and are empty or due for removal. Ignore them.

## The Smartsheet sheets

All in the **Vision Content Repository Hub** workspace.

| Sheet or view | One row per | Use it for |
|---|---|---|
| **Vision Content Library** | Asset, per market/language and revision, with its digital, print, A4 and platform links in columns | The searchable repository of current content; the accepting agent writes it during the same task |
| **Vision Content Archive** | Superseded, old-brand or legacy asset, with `Archive Reason` | Checking what a piece replaced; not for sharing as current |
| **Post-Sale Hub** | Item suitable to give a customer after a sale (sections: for your patients, to promote your practice, to run the device) | Customer success |
| **Post-Sale Hub Dashboard** | View | Opening a product's post-sale list |
| **Post-Sale Hubs by Product** (folder of reports) | Product | One report per product, grouped by section, each row with an `Open in OneDrive` link. The link opens the [whole folder](#post-sale-hub-links) |
| **Content Intake** | Asset submitted or processed, with the same link columns as the library | Required log of every new piece and revision; the same agent writes the library row immediately, then records completion and any remaining checks |
| **Vision Content Library Reports** (folder of reports) | Filtered view of the library | Browsing current content by use: patient-facing, practice marketing, clinical and operator, clinical training, production assets, operations and forms |

The Vision Content Library replaced Content Asset Catalog, Content Library Catalog and Content Library Placements. The library reports replaced the older "Content Hub" and "Customer Success" reports. All of these were deleted on 2026-12-28; do not look for them or recreate them.

In these guides, "the Catalog", "Catalog row" and "catalog row" mean the asset's row in the **Vision Content Library**.

### Vision Content Library columns

| Column | Meaning |
|---|---|
| `Asset Name` | Title of the asset, without a size, format or platform suffix |
| `Product`, `Category` | Where it is filed; `Category` is the OneDrive folder, for example `5 Sales` |
| `Asset Type`, `Audience` | What it is ([asset types](#asset-types)) and who it is for. Use `Patient` for B2C pieces ([audience labels](#audience-labels)) |
| `Control ID`, `Revision` | Lumenis document control number (for example `PB-00032060`) and revision letter, when known |
| `Language / Region` | Language or market edition, when it isn't the standard US English piece |
| `Digital`, `Digital - A4` | Screen files in SharePoint/OneDrive |
| `Print - Letter`, `Print - A4`, `Print - 11x17`, `Print - 24x36` | Print-ready files in SharePoint/OneDrive, by size |
| `PartnerZone`, `PartnerZone - Digital A4`, `PartnerZone - Print Letter`, `PartnerZone - Print A4`, `PartnerZone - Print 11x17`, `PartnerZone - Print 24x36` | The PartnerZone copy, by format and size |
| `Modus` | The digital copy in Modus |
| `Mimeo`, `Mimeo - A4`, `Mimeo - 11x17`, `Mimeo - 24x36` | The built document in Mimeo, by size. `Mimeo` holds the main or Letter size. Customer Print Portal links and Mimeo backend print files are left out |
| `Notes` | Open checks, exceptions and the Mimeo kits that hold the asset |

The library has no rows for source files (`6 Source Files`), items that exist only in Mimeo, or Mimeo kits and bundles ([how kits are recorded](adding-content.md#mimeo-kits-and-bundles)). `More Links` and `OneDrive Folder` were removed on 2026-12-29; don't add them back. Every link goes in the column for its platform and size.

In the library, `Category`, `Asset Type` and `Audience` are dropdowns that accept only the values in their lists (Kaelyn Gray, 2026-12-29). Pick from the list, don't type. `Category` lists the five library folders, `1 Patients` to `5 Sales`; the other two lists are below. If nothing fits, ask before adding a value to a list. In the archive these columns are still free text. `7 Archive` isn't on the library's `Category` list, so set it after the row has moved to the archive.

The **Vision Content Archive** has the same 27 columns in the same order, so a row can move straight across. The last one, `Archive Reason`, is blank in the library and filled in the archive: `Archive`, `Superseded (Rev <X> on file)`, or `Retired <YYYY-MM-DD>` for a piece someone asked to retire with no newer version. An asset is on one sheet or the other, never both. If a column is added or renamed, change both sheets and the library reports together.

#### Asset types

Use one of these 17 types in `Asset Type` (Kaelyn Gray, 2026-12-29). Don't add a file format such as `PDF`, an audience such as `Patient Brochure`, or a new type; ask if nothing fits. Older rows in the archive keep their old types.

| Type | Use for |
|---|---|
| `Brochure` | Brochures and trifolds, patient or B2B |
| `One Sheet` | Flyers, one-pagers, ROI sheets, treatment menus and study summaries |
| `Poster` | Clinic posters |
| `Roll-Up Banner` | Roll-up and stand-up banners |
| `Ad / Digital Graphic` | Ads, web and email banners, meeting backgrounds |
| `Social Post` | Social posts, carousels and their captions |
| `Video` | Any video, including training and testimonials |
| `Presentation` | Sales decks, business plans and patient conversation decks |
| `Training Guide` | Clinical in-services, operator training and set-up instructions |
| `Quick Reference` | Quick guides, code sheets and other short look-up sheets |
| `User Manual` | Device and accessory manuals |
| `Form` | Consent forms, assessments, questionnaires and treatment logs |
| `Guide / Playbook` | Practice launch kits, implementation guides, playbooks and eBooks |
| `Clinical Publication` | Studies, white papers and clinical compendiums |
| `Case Study / Casebook` | Case studies and before-and-after casebooks |
| `Web Link` | A link to a web page or social account, with no file |
| `Business Document` | Stationery, templates and other company documents |

The Post-Sale Hub's `Type` column uses the same names for Eye Care pieces that are in the library. Aesthetics rows with no library row still carry older names.

#### Audience labels

Use the labels already in the `Audience` column. `Patient` replaced `Patient-Facing` in the library on 2026-12-29 (Kaelyn Gray); older rows in the archive still say `Patient-Facing`.

| Label | Use for |
|---|---|
| `Patient` | B2C: brochures, posters, waiting-room and testimonial videos, and other pieces meant for patients |
| `Clinician / Practice owner (B2B)` | Pieces that sell to a practice |
| `Practice Marketing` | Material a practice uses to promote itself, such as social posts |
| `Customer Operations` | Forms and tools a practice runs on, such as consent forms, assessments and treatment logs, even when a patient fills them in |
| `Clinical / Operator` | Training, protocols, manuals and evidence |
| `Internal Only` | Lumenis staff only |
| `Needs Review` | Audience not settled yet |

### Post-Sale Hub links

An `Open in OneDrive` link opens the item's whole folder, so a customer-facing person sees every file in it, listed or not. Keep internal files (staff contact details, internal instructions, drafts) out of the folders the hub links to. Taking an item off the hub doesn't hide its file; the file has to leave the folder too. Before adding a hub row, look through the folder it will open.

### Equipment sales quotes

Quotes live only in Mimeo and have no row in any hub sheet. The **Mimeo Library** sheet that used to list them was deleted on 2026-12-28; don't recreate it.

1. In Mimeo **My Library**, open `Quotes` for US quotes (check for a `US` subfolder too) or `Quotes/Canada` for Canada quotes.
2. Find the product and configuration in the item names. Each name carries the quote date and deal number: `<Product and configuration> <M.D.YY> (<deal number>)`.
3. The latest date in the name is the newest quote. Go by that date, not `Modified`. If two copies share a name, use the one the [closing folders](mimeo-publishing.md#build-a-closing-folder-kit) use, or ask.

## Versions

A Lumenis controlled document keeps its control ID across revisions; the revision letter changes (Rev A, Rev B, Rev C). The newest revision is current; older ones are superseded and belong in the Vision Content Archive. The library doesn't have a control ID for every piece, so a piece without one can still have a newer version: check `Asset Name` and the modified dates.
