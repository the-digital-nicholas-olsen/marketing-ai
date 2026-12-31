---
name: lumenis-content-hub
description: Find Lumenis content in the Vision Content Repository Hub, or process new content and intake rows through OneDrive filing, selected platform checks and verified catalog updates. Use for asset lookup, latest revisions, post-sale collateral, Mimeo quotes, adding and retiring content, or building a new print piece in Mimeo to its print spec and publishing it to the Customer or Employee Marketplace.
---
# Content hub: find and process content

Owner: Nicholas Olsen (marketing operations).
Status: draft procedure; one-pass cataloging revision requested by the subject owner 2026-11-04.

The **Vision Content Repository Hub** catalogs Lumenis content for Eye Care and Aesthetics and records its copies in OneDrive (SharePoint), Mimeo, PartnerZone and Modus. Use this single entry point to find content or process a new piece from intake through verified library updates. OneDrive and the **Vision Content Library** sheet are required; other platforms depend on the requested distribution. The same agent that accepts new content writes the final searchable library row in that run. Every new piece or revision also gets a Content Intake row in that run. Intake is an audit/work record, not a separate handoff queue.

Read [how the hub is organised](references/hub-structure.md) before the first search in a session. For adding content, read [adding and retiring content](references/adding-content.md), and for a print piece going to Mimeo, [build and publish in Mimeo](references/mimeo-publishing.md). Every new brochure revision also needs a check of the offline trade show kiosk; see [trade show brochure kiosk](references/tradeshow-kiosk.md), which also covers a kiosk brochure that shows without zoom.

For a piece going to Modus, choose its category with the [Modus mapping](references/modus-mapping.md).

## Prerequisites

- Smartsheet access to the **Vision Content Repository Hub** workspace (ask Nicholas). With an AI client, the Smartsheet connector signed in as yourself.
- To open files: access to the Lumenis Vision US MKT SharePoint site (the **Sales & Success Assets** library), and a Mimeo login for print items.
- Never request, store or type passwords. If a system asks you to sign in, the person signs in.

## Find an asset

1. **Start with the Vision Content Library sheet.** One row per asset, market/language and revision, with its digital, print, A4 and platform links in columns on that row. Search by product plus a few words of the title, or by control ID (for example `PB-00032060`). With the connector, use `get_sheet_summary` filtered on `Product`, or `search` for the words; call `get_columns` first for exact column names.
2. **Check it is current** before you share it. Current material is in the **Vision Content Library**; superseded, old-brand and legacy material is in the **Vision Content Archive**, with the reason in `Archive Reason`.

   | Where it is | What to do |
   |---|---|
   | Vision Content Library | Read `Revision` and `Notes`, and check for another row with the same `Control ID` and a later revision. |
   | Vision Content Archive, `Superseded (...)` | A newer revision exists. Find and use its row in the library. |
   | Vision Content Archive, `Archive` or `Retired <date>` | Old brand, legacy, past-event or retired material. Do not share it as current; say it is archived. |

   A row in the library means the asset is on file, not that it is approved or that every link was checked. Never present a supplied-but-unverified link as checked. Never send a superseded or archived piece without saying so.
3. **Open it.** `Digital` and `Digital - A4` open the screen versions. The `Print - …` columns (Letter, A4, 11x17, 24x36) open the print-ready files. `PartnerZone`, `Modus` and `Mimeo` hold the links on those platforms, with separate columns for the other sizes ([all columns](references/hub-structure.md#vision-content-library-columns)); the `Modus` link is to the digital copy unless `Notes` records a no-digital exception.
4. **If the library has no match**, search the Vision Content Archive, then Mimeo (items that exist only in Mimeo, and kits, have no library row), then ask Nicholas. Equipment sales quotes are in Mimeo's `Quotes` folder ([how](references/hub-structure.md#equipment-sales-quotes)). Do not guess a file from a similar title.
5. **Report** the asset name, product, revision, whether it is current or archived, and the link. If several versions or languages exist, list them and say which is current.

| Question | Where to look |
|---|---|
| "Do we have X for product Y?" | Vision Content Library, filter Product, search Asset Name |
| "What can I give a customer after the sale?" | Post-Sale Hub Dashboard, then the product hub report |
| "Is this the latest version?" | Vision Content Library: Control ID and Revision; then Archive Reason in the Vision Content Archive |
| "What are the latest OptiLIFT sales quotes in Mimeo?" | Mimeo, not the hub: **My Library** > `Quotes`, find the product, compare the dates in the names ([how](references/hub-structure.md#equipment-sales-quotes)) |
| "Where are all the copies of this file?" | The asset's row in the Vision Content Library: format, size and platform columns |
| "What can we claim, and what must the copy say?" | Not the hub: [claims](../../../assets/claims-reference/index.md) and [regulatory](../../../assets/regulatory/README.md) |

## Process new content or an intake row

Short version (full rules in [adding and retiring content](references/adding-content.md)):

1. Read the supplied file or existing intake row and search the Vision Content Library and Vision Content Archive for its control ID and title. Confirm revision, language, market, audience and replacement relationship.
2. **Before uploading anything, ask where it needs to go**, with [the destination question](references/adding-content.md#ask-where-it-goes): Modus or not, and Mimeo or not, with where in Mimeo it should be listed. Vision brochures skip the Mimeo part: they are always published by audience ([rule and exceptions](references/mimeo-publishing.md#authorization)). Skip what the person already answered. OneDrive and the content library always happen, so say so and don't ask. If the piece is a verified new revision, ask in the same question whether to archive the old one (OneDrive `7 Archive`; Mimeo active folders and marketplace products), even if nobody mentioned it; see [retire an old version](references/adding-content.md#retire-an-old-version). Distinguish checking an existing platform copy from publishing a new one. **Modus gets the digital PDF, not the print-ready version**, even when both are supplied. Only when no digital version exists may the print-ready PDF go to Modus, with the person's explicit OK recorded on the row. Upload through Modus Media Manager ([how](references/adding-content.md#add-to-modus)).
3. Verify the file in its correct OneDrive folder, uploading only if needed and authorized. Do not duplicate a correctly filed copy.
4. Check each selected platform for the exact asset and revision. Inspect the actual file, not only the listing title. Record verified links; keep older revisions separate. Complete authorized uploads where supported, or record the specific remaining platform action. For Mimeo, build the piece from the print-ready PDF only (never the digital version) to its print spec and list it only where the person chose (brochures are always published), with [Build and publish in Mimeo](references/mimeo-publishing.md): library only, employee portal, customer portal or both. Recommend by audience (B2C both, B2B employee only). Quotes stay in the library.
5. Create or update the asset's single **Vision Content Library** row now, with each size, format and platform link in its own column; read it back. Record any unfinished platform check in its `Notes`. Then log the piece in **Content Intake** (required): reuse its row or add one row for the asset, with the same link columns, and set it to `Catalogued` once the library row is saved, without implying that every platform check is complete ([how](references/adding-content.md#update-the-library-and-close-intake)). Synchronize maintained inventory copies in the same run where accessible; never defer final cataloging solely to a later inventory refresh.
6. **Brochure revisions: check the trade show kiosk.** For every new revision of a brochure, check whether the offline kiosk holds the older revision. If it does, swap it with [trade show brochure kiosk](references/tradeshow-kiosk.md#add-a-brochure-or-swap-in-a-new-revision), or record the swap as a remaining action. A brand-new brochure doesn't need this check. Report the kiosk result either way ("kiosk updated", "kiosk swap pending" or "not on the kiosk"); the kiosk isn't in the library sheet, so nothing else will flag it.
7. **Any revision of existing material: swap it where it's ordered.** Replace the old revision in the Print Planner's **Internal Draft** and **Mimeo Cart** sheets (Vision Marketing Events workspace), and in each Mimeo closing folder, Tradeshow in a Box and rep kit that holds it. Then, once the requester has said yes to the archive question in step 2, archive the old version in Mimeo. See [swap a revision everywhere it's ordered](references/adding-content.md#swap-a-revision-everywhere-its-ordered-vision).

Example request: “Process this new content using the content-hub procedure. It is already in OneDrive; check PartnerZone and update the library.” Continue through the authorized steps without repeated approval questions. Ask only for missing choices, unresolved identity/approval, or access that blocks the affected step. The Intake row is a required record that the agent adds itself, not the finished result or a second request the user has to make. A missing platform login does not prevent cataloging a known asset with explicit verification caveats. Invoking this skill does not schedule an unattended background job.

## Send out a new campaign asset

When a finished campaign asset is approved (for example a webinar flyer at T-30, or webinar clips after the show), it goes to the hub and to everyone who passes it on, in one pass. Drafts only; the asset's owner sends.

1. **Process it into the hub** with [Process new content](#process-new-content-or-an-intake-row), including the Content Intake record.
2. **One email to the partner channels:** the Modus owner (so reps find it in Modus) and the social team. Give the social team the **clean** link with no UTMs and ask them to add their own, so they can measure their channels ([lumenis-utm-links](../lumenis-utm-links/SKILL.md) explains why).
3. **Sales email:** to the RSMs through the usual sales channel, with the sales tracking link and one line on who the asset is for.
4. **Website:** for events, a request to add it to the Lumenis upcoming events page, with the date, title and registration link.
5. **Accelerate flyers and agendas:** also add them to the Vision Sales Hub page for that show, with the hotel booking link, so reps have everything in one place. Release to sales only when the sales VPs say (usually six to eight weeks out).
6. **Tradeshow flyer, landing page and email:** send each to the BU and the Modus owner as soon as it's ready, and post the flyer to the Sales & Marketing Hub on SharePoint. Release to sales five weeks out (T-35).
7. **Update the campaign's Smartsheet rows** with the hub row and where each draft is.

Check before sending: the asset passed its check (for a webinar flyer, [lumenis-webinar-asset-check](../lumenis-webinar-asset-check/SKILL.md); for an Accelerate flyer, [lumenis-accelerate-asset-check](../lumenis-accelerate-asset-check/SKILL.md)), and each link is the right one for its channel.

## Do not

- Replace live library data with a historical export or defer a known asset solely because an offline inventory is unavailable. Apply targeted row updates and preserve them in future refreshes as described in [adding content](references/adding-content.md#update-the-library-and-close-intake).
- Delete, move or rename files in OneDrive or Mimeo that other people use. Ask Nicholas. The exceptions are archiving a superseded revision after the requester says yes to the archive question, and [archiving a named file](references/adding-content.md#archive-a-file-with-no-newer-version) someone explicitly asks to archive (approved by Nicholas, 2026-12-28); never delete.
- Put files, file links, sheet links or sheet IDs in this repository. This repository is public; the hub and the files stay in Smartsheet, SharePoint and Mimeo.
- Treat a file's presence in the hub as approval to use it. Check the claims and regulatory references, brand review and the piece's own revision.

For a proposed Vision Mimeo reorganization, use [library and portal cleanup](../../../guides/mimeo-library-and-portal-cleanup.md). Historical folder examples here are lookup hints; inspect current approved structure rather than recreating an old layout.

For Vision Mimeo print-order staging, use [print-order staging](../../../guides/mimeo-print-ordering.md); inspect current approved items and stop at the documented order handoff.

For Vision Mimeo Tradeshow in a Box ordering, use [Tradeshow in a Box ordering](../../../guides/mimeo-order-tsiab.md); inspect current approved items and stop at the documented order handoff.

To check whether customers on the weekly Mimeo kit lists were ordered, shipped and delivered, use [Mimeo kit order check](../lumenis-mimeo-order-check/SKILL.md).
