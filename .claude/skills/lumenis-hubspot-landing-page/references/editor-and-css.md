---
title: HubSpot page editor, template and verification lessons
summary: Editor sequence, template and CSS overrides, and render checks for one-module pages.
status: source-derived (moved from the Accelerate page reference 2026-10-26)
owner: marketing operations
reviewed: 2026-09-07
---
# Editor, template and verification lessons

These come from Accelerate source builds but apply to any one-module HubSpot page. Where an example names an event page, adapt it to your page.

## Reliable editor sequence

- Set internal name, page title, then valid content slug, metadata and campaign association. A temporary slug or empty title blocked unrelated saves in source builds despite Autosaved.
- Recorded editor path: `https://app.hubspot.com/pages/278427/editor/<PAGE_ID>/content`. Use current UI navigation if the route changes.
- Verify association again in Settings after cloning; clone-dialog selection failed to persist.
- Replace the actual Custom HTML source; do not append. For large modules prefer a supported bulk editor/API operation. Typing tens of thousands of characters as keystrokes froze CodeMirror.
- Where the authorized browser exposes CodeMirror, `cm.setValue(text); cm.refresh()` worked. Read `cm.getValue()` back and compare full content before saving. Do not rely on character count alone. A supported authenticated CMS API write can also work; verify schema and scope first rather than replaying an undocumented internal endpoint.
- If a local transfer server is necessary, serve only the intended output directory, bind to 127.0.0.1, restrict CORS to the necessary origin, stop it afterward, and verify fetched content before replacing the editor. Historical wildcard-CORS snippets are not a default requirement.
- If clipboard is the available route, copy and paste consecutively into the focused source box, then compare the content. Another app overwrote the clipboard twice in earlier builds. An undo can restore the previous module; preserve a local previous version before replacement.
- UTF-8 corruption occurred in clipboard transport. Numeric entities in HTML text avoid that path; they do not work inside style/script blocks. Prefer verified UTF-8 transfer and inspect punctuation visibly.
- Use Page contents → module → menu → Delete for leftover Rich Text/Custom Button modules. A blank-looking canvas may be a failed preview frame; inspect the direct preview before concluding content is empty.
- Work from one editor per object. A stale tab can overwrite newer saved work or hold an editing lock. Reopen and read back after a retry. Repeated blind clicks can duplicate search text and objects.

## Template and CSS lessons

Avoid editing global header/footer resources from a single page: that can change every page. When a full-page approved design includes replacements, scope local hiding of global elements to that page and preserve required legal/consent controls. Do not hide legal content unless its approved replacement is present.

Recorded template overrides: remove extra padding/background/max-width from the relevant dnd section/column/module; avoid leaking the changes outside the intended page. The auto-injected `#branded-footer` can produce a duplicate; use `id="page-footer"` for the replacement. Preserve Privacy Statement, Terms of Use, Safety Information, Patents and My Privacy Choices from the current approved footer. The OneTrust `optanon-toggle-display` hook must continue to open privacy choices.

Use low-specificity resets such as `.section :where(p, dl)`. A `.section img {height:auto}` rule beat `.faculty-avatar {height:96px}` and produced oval portraits; use a correctly scoped stronger selector when fixing dimensions. Put full-bleed backgrounds on sections, not max-width inner wrappers. Reset list markers for custom numbered layouts, provide gaps for multiline day-tab buttons, and include units on calculator labels. For anchor behavior provide an instant-scroll fallback if smooth scrolling fails.

HubSpot reads the Custom HTML module as HubL template code before it renders the page. In HubL, `{#` starts a comment, so compact CSS such as `@media(min-width:900px){#page .wrap{…}}` cuts the module off at that brace: every later rule, the markup, the replacement footer and the scripts disappear. The editor saves without an error; the canvas and preview show a blank or truncated page. `{{` and `{%` also start HubL. Before pasting, search the module for `{#`, `{{` and `{%` and put a space after the brace (`{ #page`); space doubled closing braces too (`} }`). If a preview is blank, check whether the rendered module stops partway through its `<style>` block. Observed 2026-12-15 on a Vision landing page draft: the module ended at the first `@media` rule, and adding the spaces restored the full page.

## Verify

Inspect desktop and mobile render before authorized publication, then the public URL afterward. Source builds observed an edge cache up to 180 seconds; inspect current headers and retry after its window before concluding failure. A query string does not bypass that cache: a new `?param=` value still returned `x-hs-cf-cache-status: HIT` (observed 2026-12-04, header `x-hs-cache-config: BrowserCache-5s-EdgeCache-180s`). To see which version is live, compare the response's `x-hs-prerendered` or `Last-Modified` time with the publish time. Don't publish again because a check inside the window still shows old content. Check a marker unique to the new content, exact intended slug, every link that points to this page from emails, no stale campaign copy (city, date, venue or offer), one visible legal footer, no leftover module buttons, no placeholder URLs and all critical fonts/images loaded.

At 375x812 confirm document scrollWidth does not exceed clientWidth; test the form separately. Check video usability, not merely existence. A zero-size tracking beacon can appear in broken-image lists without being content. Inspect cookie overlays separately; do not change visitor consent merely to take a screenshot. Preserve browser same-origin restrictions during iframe checks.

A published status is not proof the public content is current, and a passing preview is not proof the published content matches.
