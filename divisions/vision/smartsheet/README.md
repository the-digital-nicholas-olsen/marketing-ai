# Vision Smartsheet procedures

Scope: US Vision Marketing procedures using Smartsheet. Do not apply these rules to Aesthetics or Hospital. The one exception is the Accelerate flight approval check, which also covers Aesthetics when asked.

Conventions:
- One procedure per file, named with lowercase hyphens (`topic-name.md`), using the fields from the [guidance contribution template](../../../templates/guidance-contribution.md).
- Sheet links, sheet IDs, cost center codes, payment-provider details and actual purchase records stay in the internal work system. Examples are fictional.
- Record the date layouts or form values were observed and guidance reviewed; revalidate live values before operational use.

## Sprint plan: check the templates and the live plan together

"The sprint plan" means the *Vision Marketing Sprint Plans* workspace in Smartsheet, found by name with Smartsheet search. It holds two linked places: the **Campaign Templates** folder (the *TEMPLATE - …* sheets for Webinar, Accelerate and the trade show tiers) and **Sprint Plan (Live)**, where those templates are copied for each campaign.

First decide whether the request is about one project or about how a campaign type works:

- **Project-specific** (the request names one show, event, webinar or campaign, or only makes sense for it): change only that project's rows on the live plan. Don't change the template or other projects, and don't suggest it. The person almost always wants that one project changed and nothing else.
- **Broad** (it changes how every webinar, Accelerate or trade show of a tier works, or names no project): read both the Campaign Templates folder and Sprint Plan (Live) before answering or changing anything.
  - **A template change** (a step, owner, timing, wording or column) usually also applies to campaigns already copied onto the live plan from that template. List the affected live projects and ask before changing their rows. Never change a live row a teammate has edited without asking.
  - **A broad correction requested on the live plan** (for example "the venue booking step should always be owned by events, not marketing") means the template is wrong too. Say so and ask before changing the template.
  - Report what changed in each place, and what was left alone and why.
- **Unclear** whether it's one project or every project: ask before changing anything beyond the named project.

Example (broad): "From now on the KOL approves the webinar flyer, not the product manager." Claude changes the owner in *TEMPLATE - Webinar*, finds two active webinars on the live plan whose matching row is still Not Started, and asks whether to move those two as well. A webinar where the row is already Complete is left alone.

Example (project-specific): "Move the booth shipping step for the spring Accelerate to the 3rd." Claude changes that one row on the live plan and nothing else.

Mistake to avoid: fixing a template and assuming the live plan follows. A copy made with [sprint plan setup](../../../.agents/skills/lumenis-sprint-plan-setup/SKILL.md) doesn't stay linked to its template.

Contents:
- [Purchase requisition form rules](purchase-requisition-form.md): preparing event and non-event Vision Marketing requests.
- [Trade show PO-to-budget reconciliation](po-budget-reconciliation.md): finding missing POs and allocating trade show budget lines against shared PO pools, with a separate optional SAP balance check.
- [Accelerate flight approval check](accelerate-flight-approval-check.md) (draft): matching Vision or Aesthetics travelers on the shared flight sheet against that division's rep approval sheet, requiring RSM approval, then filling rep, RSM and cost center details after review.
- [Sales org chart update](../../../.agents/skills/lumenis-org-chart-update/SKILL.md) (draft): refreshing the VIS Sales and AES Sales org chart sheets from each monthly org chart PDF; runs whenever the PDF is shared, even with no message.
- [BoomPop Know Before You Go](../../../.agents/skills/lumenis-boompop-kbyg/SKILL.md) (draft): building a trade show's guest page in BoomPop from the event schedule and show folder, then filing the invite link in Fast Facts.
- [Trade show planner from a template](trade-show-planner.md) (draft): looking a show up on the event schedule, matching its tier to a template, duplicating that template folder into the right year's Trade Shows folder and entering the event dates in Fast Facts.
- [Trade show tracking](trade-show-tracking.md) (draft): adding each trade show to both the Smartsheet event schedule and the Asana project, and keeping the two matched.
- [Invoice filing](invoice-filing.md) (draft): one process for trade show, KOL and Accelerate invoices: checking KOL invoices against the PR and PO, filing the PDF, logging it on the event's Master Budget (Accelerates in the Accelerate Marketing Events workspace) and syncing actuals to the budget tracker.
- [Trade show finals close-out](trade-show-finals-close-out.md) (draft): syncing the budget tracker from a show's Master Budget once final actuals are in, marking the show done and running one last audit.
- [Vision budget tracker and dashboard](budget-tracker.md) (draft): how the yearly budget tracker and its dashboard charts are built, and the rules for changing them.
- [Sprint intake](../../../.agents/skills/lumenis-sprint-intake/SKILL.md) (draft): turning a transcript, note or request into sprint plan rows, with context saved in OneDrive and one name across Smartsheet, OneDrive, HubSpot and Salesforce.
- [Intake filing](../../../.agents/skills/lumenis-intake-filing/SKILL.md): creating OneDrive folders for new sprint plan projects and filing Daily Brief box requests into _Context; runs on any teammate's computer with OneDrive synced.
- [Sprint plan setup](../../../.agents/skills/lumenis-sprint-plan-setup/SKILL.md) (draft): copying a campaign template onto Sprint Plan (Live) with real due dates.
- [Sprint cleanup](../../../.agents/skills/lumenis-sprint-cleanup/SKILL.md) (draft): the Monday upkeep of the sprint plan, placeholder-date flags and archiving.
- [Daily brief](../../../.agents/skills/lumenis-daily-brief/SKILL.md) (draft): each teammate's day from the sprint plan, in chat or as the team brief page.
- [Smartsheet working tips](smartsheet-working-tips.md) (draft): Agenda sheet formats and browser fixes for what the connector can't do (view switch, folder moves, column widths, updating many rows at once).
