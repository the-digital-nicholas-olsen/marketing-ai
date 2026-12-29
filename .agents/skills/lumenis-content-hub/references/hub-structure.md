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
- **Product (Aesthetics):** triLIFT, UltraPulse, AcuPulse, Stellar M22, Shared.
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
| **Post-Sale Hubs by Product** (folder of reports) | Product | One report per product, grouped by section, each row with an `Open in OneDrive` link |
| **Content Intake** | Asset submitted or processed, with the same link columns as the library | Required log of every new piece and revision; the same agent writes the library row immediately, then records completion and any remaining checks |
| **Vision Content Library Reports** (folder of reports) | Filtered view of the library | Browsing current content by use: patient-facing, practice marketing, clinical and operator, clinical training, production assets, operations and forms |

The Vision Content Library replaced Content Asset Catalog, Content Library Catalog and Content Library Placements. The library reports replaced the older "Content Hub" and "Customer Success" reports. All of these were deleted on 2026-12-28; do not look for them or recreate them.

In these guides, "the Catalog", "Catalog row" and "catalog row" mean the asset's row in the **Vision Content Library**.

### Vision Content Library columns

| Column | Meaning |
|---|---|
| `Asset Name` | Title of the asset, without a size, format or platform suffix |
| `Product`, `Category` | Where it is filed; `Category` is the OneDrive folder, for example `5 Sales` |
| `Asset Type`, `Audience` | What it is and who it is for |
| `Control ID`, `Revision` | Lumenis document control number (for example `PB-00032060`) and revision letter, when known |
| `Language / Region` | Language or market edition, when it isn't the standard US English piece |
| `Digital`, `Digital - A4` | Screen files |
| `Print - Letter`, `Print - A4` | Print-ready files. `Print - Letter` also holds any other size, such as posters and roll-ups |
| `More Links` | Extra copies and source files, one link per line |
| `OneDrive Folder` | The folder that holds the files |
| `PartnerZone`, `Modus`, `Mimeo` | The link on each platform. Customer Print Portal links and Mimeo backend print files are left out |
| `Notes` | Open checks, exceptions and the Mimeo kits that hold the asset |

The library has no rows for items that exist only in Mimeo, or for Mimeo kits and bundles ([how kits are recorded](adding-content.md#mimeo-kits-and-bundles)).

The **Vision Content Archive** has the same columns plus `Print - Other Size` and `Archive Reason`: `Archive`, or `Superseded (Rev <X> on file)`.

### Equipment sales quotes

Quotes live only in Mimeo and have no row in any hub sheet. The **Mimeo Library** sheet that used to list them was deleted on 2026-12-28; don't recreate it.

1. In Mimeo **My Library**, open `Quotes` for US quotes (check for a `US` subfolder too) or `Quotes/Canada` for Canada quotes.
2. Find the product and configuration in the item names. Each name carries the quote date and deal number: `<Product and configuration> <M.D.YY> (<deal number>)`.
3. The latest date in the name is the newest quote. Go by that date, not `Modified`. If two copies share a name, use the one the [closing folders](mimeo-publishing.md#build-a-closing-folder-kit) use, or ask.

## Versions

A Lumenis controlled document keeps its control ID across revisions; the revision letter changes (Rev A, Rev B, Rev C). The newest revision is current; older ones are superseded and belong in the Vision Content Archive. The library doesn't have a control ID for every piece, so a piece without one can still have a newer version: check `Asset Name` and the modified dates.
