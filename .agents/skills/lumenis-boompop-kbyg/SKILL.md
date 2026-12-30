---
name: lumenis-boompop-kbyg
description: Build a US Vision Marketing trade show Know Before You Go, the BoomPop guest website where the team reads the details and RSVPs. Pull the show from Smartsheet, mirror the latest completed same-tier page, build the agenda, set up the RSVP and file the invite link in Fast Facts. Also adds a single session to a show's agenda. Use for requests like "create a BoomPop page for [show]" or "create KBYG". Does not send invitations.
---

# BoomPop Know Before You Go

Owner: Kaelyn (Vision event marketing).
Status: draft, written 2026-10-30 from Kaelyn's working guide. Not yet run from this repository. Review required.
Scope: US Vision Marketing trade shows. Not Aesthetics or Hospital. For Accelerate staff invites, use [BoomPop staff invites](../lumenis-boompop-invite/SKILL.md).

The Know Before You Go is the guest-facing page attendees land on from the invite link. BoomPop calls it the guest website.

**You are correcting a generated page, not building one.** BoomPop generates the page from the event's name, dates, city and guest list. That copy is generic offsite text, in places with literal `[EventType]` and `[TIME]` placeholders. The work is replacing it with ours, filling the sections that matter and hiding the rest.

## Rules

1. **Start from Smartsheet.** A show name and city are enough. Look up the dates and venue instead of asking.
2. **Check that the event doesn't already exist,** in both **My Events** and **Lumenis Hub**. A duplicate means a second invite link and guests split across two pages.
3. **Hidden beats empty.** Anything left unfilled must be hidden before invites go out. Placeholder text reaching a guest is this page's main failure.
4. **Enter only what you were told.** Times, room names and policies go on exactly as given. Don't infer a detail from a neighboring show.
5. **The page is the guests' single source of truth.** When a detail changes, update the page.
6. **Mark internal pages as internal.** Team pages carry a line in the opening section saying the page is for internal team members only and isn't to be shared.
7. **Preview as Guest before you finish.** Edit Mode shows hidden sections and placeholders guests never see, so it always looks more complete than the real page.
8. **Every page gets the full finish, unasked, from the first request.** As soon as the BoomPop page is started (or step E6 of the show's sprint plan is run), do all of it in one pass without waiting to be reminded: the hotel lookup and Lodging section for the show's tier (step 6a), the agenda, the RSVP and its Tier 1 room block question, the invite link and filing it in Fast Facts. The page isn't done until they are. This doesn't widen what needs approval: sending invitations, booking and the other limits in Boundaries still need a person.
9. **Mirror the reference page, and never touch it.** Copy structure, wording, formatting and hidden sections from the page picked in step 2. That page is view only: never click a pencil, eye, arrow or Save on it. Put only the new show's own details into its slots. Leave out items the new show has no information for, and add nothing the reference lacks.
10. **Devices come from the event schedule.** The `DEVICES` column fills whichever devices slot the reference uses:
    - Tier 3: a *Devices Onsite* item in Important Information.
    - Tiers 1 and 2: a *Participating KOLs & Devices* section (the repurposed Welcome Note). Put `@ Booth` in bold and underlined, then a bulleted list of the devices as listed. Hide the section's logo image, as the references do. Add no counts the schedule doesn't give. Add *Confirmed KOLs* only when the Agenda sheet names them.
11. **Always include Lodging; never hide it.** Fill it from step 6a, which overrides the reference's wording. Set *Key Details → Location* to the venue, not the hotel. If the section already has a hotel someone chose, leave the hotel and dates. Bracket only what you couldn't find: `[Hotel Name]`, `[X] miles`, `[Date]`. These placeholders show on the live page, so list them in your report to be filled before invites go out. **Tier 1: assume the hotel is not booked** unless this event's Smartsheet has a hotel name or rooming link, or the requester says it's booked. Until then, instead of `[Hotel Name]`, set the *Hotel name* field to `Room Block Details Coming Soon` and use the Tier 1 body in step 6a. Make sure the section isn't hidden. Replace the notice as soon as either one shows it's booked.

## Inputs

- The show's name and city.
- The **Vision Marketing Events** Smartsheet workspace: the `<year> Event Schedule` row, and the show folder's `Fast Facts` and `Agenda` sheets.
- For Tiers 2 and 3, Brex travel search, signed in by the person running this. The nightly limits are in step 6a.
- Organizer access to BoomPop, signed in by the person running this. Never ask for or type a password. If an event opens as a guest RSVP page, open it from **Lumenis Hub** (top nav) → All Events.

Guest lists, invite links, hotel details and real show data stay in BoomPop and Smartsheet, never in this repository.

## Procedure

### 1. Pull the show from Smartsheet

Open the `<year> Event Schedule` for the year the show falls in. Match the row on EVENT **and** LOCATION: EVENT holds only the series name, which can repeat across cities.

| Column | Feeds |
|---|---|
| EVENT | The event name |
| LOCATION | *Where is the event?* |
| DATES | *When is the event?* (no year; the year comes from the sheet) |
| VENUE | Event Venue Information |
| DEVICES | Devices slot (Rule 10) |
| Tier | Reference page (step 2) |

BoomPop event names don't match EVENT exactly. Recurring series are usually series plus city, and the big conferences carry the year. Follow what existing events do, and confirm the name if the show fits neither pattern.

If VENUE is blank, check the show folder or ask. Don't leave the venue section empty.

Then open the show folder's `Fast Facts` sheet for the venue address, rooming link and cutoff date, and the valet and WiFi policies. A rooming link is a hyperlink on display text, so copy the link target, not the words.

### 2. Pick the reference page

1. Read the show's **Tier**: `1` large, `2` small, `3` tabletop. `-` means no tier, so stop and ask. If that year's schedule has no Tier column, use the same series' tier on the newest schedule that has one.
2. In BoomPop → **My Events** → **Past**, take the latest-dated completed event from the same tier. An upcoming event never counts, even if its page looks finished.
3. Open it read-only: the show → **Guest Management** → **View & edit**. Note the text, the formatting (bold, underline, lists, blank lines) and which sections say *Section hidden*. Leave without changing anything.

Say which reference page you used in your report.

### 3. Find or create the event

Check all three before creating anything:

1. **My Events:** **Live & Upcoming**, then **Past**.
2. **Lumenis Hub** (top nav) → **All Events.** An event a teammate created may not show in My Events.
3. The show's `BoomPop URL` row in Fast Facts.

A match in either list, or a link in Fast Facts, means the event exists. Open that event instead of creating a new one.

If it's genuinely missing, click **+ New Event** and enter the city, the dates with the year, and the event name. Skip the other setup prompts, then **Create Event**.

### 4. Open the editor

The show → **Guest Management** (left nav) → **Guest Website & RSVPs**.

- **New event:** click **Get started** twice. BoomPop generates the page in about half a minute. **Continue** opens Edit Mode.
- **After that:** **View & edit** under *Manage your guest website*.

The top bar holds **Manage Guest Experience**, **Preview as Guest**, **Invite** and **Done**. At a narrow window it's pushed off screen, so widen the window.

Section saves can start failing ("Your section failed to save") about a minute after the editor loads, because the session token doesn't refresh. Reload the editor right before each section save; the guest-website edit URL deep-links back to the editor. A reload discards unsaved text, so keep the section's text ready to re-enter. In the rich-text body, bold and underline carry over to the next line after Enter: turn them off before typing on.

### 5. Set up the hero

The logo, event name, city and dates come from **Event Details**, so fix wrong values there. On the page, set the **cover photos** (replace the stock images when you have real venue or brand imagery) and **Edit color theme**. A new page usually carries the house palette already; check it against a recent show before changing it.

### 6. Fill and hide the sections

Hover a section for its controls: ↑ / ↓ to move, pencil to edit, eye to show or hide.

| Generated section | What it becomes |
|---|---|
| Event Overview | Retitle to the show name + *Know Before You Go*. Body: the welcome line, the RSVP ask and the internal-only notice |
| Who's Going | Leave as is |
| Point of Contact | Leave as is, but check the mobile number |
| Workspace | **Event Venue Information.** Put the venue in *Meeting space name* and *Key Details → Location*. Body: travel guidance, rooming, huddles and exhibit hours |
| Hotel | **Lodging Information.** Never hide it (Rule 11). Fill it from step 6a |
| Agenda | Hide while empty; show it after step 7 |
| Welcome Note | **Participating KOLs & Devices** (Rule 10). Hide it only if the schedule lists no devices |
| Frequently Asked Questions | **FAQ FOR ATTENDEES.** Cut the generated questions down to the reference's |
| Important details | **IMPORTANT DETAILS.** Replace the items with the reference's (full agenda, what to bring, dress code, confirmed KOLs, food onsite), then move it above the FAQ |
| Activities & Meals, Agenda details, Weather, Explore, Playlist | Hide |

If the reference doesn't use the generic FAQ or Important details section, hide that too.

Editing notes:

- **The field names read backwards.** *Section title* is the small kicker line and *Callout/Highlight* is the large headline.
- **Check the eye actually took.** The first click often lands only as a hover. The section must grey out and show **Section hidden**.
- **Dropdown sections** (FAQ, Important details) are a list of items. Delete from the bottom up so the panel doesn't jump.
- **Save Changes** commits a section. Look for the green *Your section is saved!* toast. If the section snaps back to placeholder copy, reopen it and save again.
- **Saves can fail shortly after a page loads** ("Your section failed to save"). Reload the editor right before saving. The unsaved draft is lost on reload, so copy your text first.
- **Bold and underline carry to the next line** after Enter. Turn them off before typing on.

Exhibit hours go only in the Event Venue Information body, never on the agenda. Use bold headings, one line per block and a blank line between groups:

```text
**Exhibitor Move-In**
Thursday, March 4: 4-10 PM

**Main Exhibit Hours**
Friday, March 5
12-2 PM
5-6:45 PM

**Exhibitor Move-Out**
Saturday, March 6: 3-10 PM
```

### 6a. Fill the Lodging section

**Look in Smartsheet first, every time you build or update a page.** Check this event's `Agenda` and `Fast Facts` sheets and its rows in the live sprint plan for two things, and report the status of each:

- **Sales Bootcamp room:** booked only when a specific location (a named room or venue) is listed. Smartsheet may call it "Sales Huddle": look at that row's Location on the `Agenda` sheet and at `Huddle room:` in the sprint plan's Key Info. A time, a task title, a purchase requisition or "TBD" without a location isn't booked or official, so leave that row out when you build the agenda in step 7.
- **Hotel room block (Tier 1):** booked only when a hotel name or rooming link is listed, as explained below.

**Check-in and check-out days (every show, every tier).** Always list both, as dates with no times. Check Out is the last exhibit day. Check In depends on when people first need to be onsite:

| Tier | What sets it | 1 PM or later | Before 1 PM |
|---|---|---|---|
| 1 | Sales Bootcamp start | Same day as the bootcamp | The day before the bootcamp |
| 2 and 3 | Exhibit hours start on the first exhibit day | Same day exhibits open | The day before exhibits open |

**Tier 1 always has a Sales Bootcamp.** If Smartsheet has no specific location for it yet, it's still coming and not official, even if a time is listed; never treat that as no bootcamp. Until then, estimate:

- Exhibits open early in the day: the bootcamp is likely late afternoon the day before, so people check in that same day.
- Exhibits open later in the day: the bootcamp is likely that morning, so people check in the night before.

Either way, the estimated Check In is **the day before exhibits open**. Report it as an estimate, and don't put the bootcamp on the page or its agenda. Once Smartsheet lists both a location and a time, recheck Check In against the table and add the bootcamp to the page as a mandated arrival (see **Tier 1 with the bootcamp confirmed** below).

If a Tier 2 or 3 show has no exhibit hours yet, use the day before the first exhibit day and report it as an estimate.

**Tier 1:** the team stays in a room block. Check this event's own Smartsheet (its `Fast Facts` sheet and its rows in the sprint plan). A hotel name or rooming link there counts as booked, and so does the requester saying so: put that hotel and link on the page. Otherwise assume it isn't booked and use the "coming soon" notice in Rule 11, without asking. Check the event name and year first: another show's sheet or last year's page doesn't count. Neither does the sprint plan's E3 task title, "A hotel room block is booked for the team": that's the goal, so look for an actual hotel name or link in the row's Key Info.

Use this body on every Tier 1 page, with the first line bold and underlined. Once the hotel is booked, replace the "coming soon" line with the hotel name and booking link, and keep the rest:

```text
ROOMING INSTRUCTIONS
Hotel room block details are coming soon.

Check In: [Date]
Check Out: [Date]

Please do not depart the event until exhibit hours conclude.
```

**Tier 1 with the bootcamp confirmed** (Smartsheet lists its location and time). Do all of this in the same pass, without being asked. It follows the AAO Ophthalmology 2026 page:

1. In the Lodging body, replace the "Please do not depart" line with this block. The heading is bold and underlined, the two lines are bullets, and `Mandated Arrival` and `Mandated Departure` are bold:

```text
Travel Guidance for Sales Team
- Mandated Arrival: Arrive at [Venue] in [Room] on [Date] at [Time] for Sales Bootcamp.
- Mandated Departure: Depart after [Show] concludes on [Day, Date] at [Time exhibits close].
```

2. If the bootcamp isn't at the team's hotel or the show venue, add a bold line under the block saying where it is and how far, but only once the hotel is booked.
3. Add a **Sales Bootcamp** item to Important Information: `Sales Bootcamp will be on [Day, Date] from [Start-End] at [Venue] in [Room].` Add AV, check-in or walking details only if Smartsheet gives them.
4. Add the bootcamp to the agenda (step 7) with its times and location.

If the bootcamp later moves, update all of these places and recheck Check In.

**Tiers 2 and 3:** attendees book their own rooms in Brex, so recommend one hotel. This replaces show housing sites such as onPeak, unless the event owner asks for one.

1. **Work out the dates** from the check-in table above.
2. **Search Brex, view only.** Go to Travel → Add booking → hotels, and enter the venue and those dates. Never book, save, request a limit or change a setting.
3. **Filter** to 3 and 4 stars. Leave **Show out of policy** off. Start with a radius of 3 miles, sort by **Closest distance**, and widen to 5, then 10 miles only if nothing fits. The radius runs a new search; other filters may only sort through hotels already loaded, so don't trust "closest" on a wide radius.
4. **Pick the closest hotel** whose nightly rate before taxes is at or under the city's limit in the table below. Brex's own policy cap can be lower than the limit, so a closer hotel under the limit may be hidden. If nothing qualifies, leave the brackets in and report the closest options.
5. **Fill the section.** *Hotel name* (the headline): `Book your hotel independently via Brex`. Body, with the first line bold and underlined:

```text
Rooming Information
Please book your room via Brex. We recommend [Hotel Name] — [X] miles away from the venue — or another suitable hotel in reasonable distance that aligns with the company travel policy. Please try to coordinate with your team mates.

Check In: [Date]
Check Out: [Date]

Please do not depart the event until exhibit hours conclude.
```

6. **Tier 2 only:** start the last paragraph with `Booth Captain will be in touch with sales reps to schedule Sales Bootcamp.`
7. **Photos:** the hotel is only a recommendation, so don't show photos of one hotel. Use generic city photos, or the map alone. The Hotel section has no photo control of its own: when it's linked to a BoomPop hotel listing, it shows that hotel's gallery and a **View Details** link. Changing the name or location doesn't unlink it. If a gallery of the wrong hotel appears, report it so BoomPop support can unlink it. Clearing the location makes the page show the linked hotel's address, so always set the venue.

**Nightly limits, before taxes** (from Kaelyn, 2026-12-30):

| City | Limit per night |
|---|---|
| New York, NY | $320 |
| Washington, DC | $320 |
| San Francisco, CA | $290 |
| San Jose, CA | $290 |
| Hawaii | $260 |
| Boston, MA | $240 |
| Chicago, IL | $240 |
| Los Angeles, CA | $240 |
| San Diego, CA | $240 |
| Anywhere else | $200 |

Report the hotel's rate, distance and star rating to the requester. Keep hotel rates off the page and out of this repository.

### 7. Build the agenda

The agenda feeds the page, and it's edited outside the page editor. Click **Done**, then **Agenda** in the event's left nav.

1. On a new event, choose **Or create from scratch** in the template dialog.
2. Read the show's `Agenda` sheet. Skip `Exhibit Hall Open` rows and all exhibit-hours or move-in and move-out times, even if a request says to add them.
3. For each remaining session, click an empty slot in the right day's column and set:
   - **Title:** `<Activity> w/ <Who's Involved>`, for example `Meet The Expert w/ Dr. Example`
   - **Start and End time** from the sheet, in the event's local time zone (shown above the grid)
   - **Type:** see the table below
4. **Save Changes**, then **Close** and check the block is on the grid.
5. Back in the guest website, un-hide the **Agenda** section.

| Session | BoomPop Type |
|---|---|
| Meet The Expert, Sales Bootcamp | Work/meeting time |
| Treatments | Service |
| Dinner | Meal |
| Wet Lab | Activity |

For anything else, match the nature of the session: working sessions are `Work/meeting time`, meals are `Meal`, hands-on or social sessions are `Activity`, and patient- or client-facing services are `Service`. Use `Other` only when nothing fits.

Time fields ignore pasted strings. Click the hour segment, then press keys one at a time; if digits don't register, use the arrow keys. If *End time is before start time* sticks after a correct value, nudge the minutes up and back down.

Don't press **Publish to Guest Calendars** unless asked. The page picks up saved entries without it.

### 8. Check it as a guest

Run **Preview as Guest** and confirm:

- No placeholder text, especially `[EventType]`, `[TIME]`, `Write something...` or `123 Main St, City, State`. Rule 11's lodging brackets are the only allowed exception, and they go in your report.
- Every empty section is hidden. Count them against step 6.
- Point of Contact is a real person with a reachable mobile.
- The hero's dates and city match the show.
- Links open.
- The internal-only notice is present on an internal page.

### 9. Set up the RSVP and file the link

1. Click **Invite**. BoomPop says *You haven't set up your guest experience!* Click **Set-up RSVP**.
2. **Questions:** uncheck everything except *How can we contact you?* The form ships with dietary, shirt size and other questions we don't collect.
   - **Tier 1 only:** under *Custom Questions*, click **Add question** and enter `Will you be in our room block? If so, please list your check-in and check-out dates.` Keep the answer type on *Short answer* and check **Required Question**. Tier 2 and 3 shows have no room block, so leave it off.
   - Leave BoomPop's own *When are you checking in and out?* off. Kaelyn has seen glitches with the built-in questions, so guests write their dates in instead.
   - **Next**.
3. **Ticketing:** not used. **Next**.
4. **Settings:** defaults are fine, but check guest-list visibility and sharing match what the event owner wants. Set an RSVP deadline only when the show has a hard cutoff. **Done**.
5. **Invite** → **Invite and Share** → **Copy invite link**. Open it once to confirm it lands on the right show.
6. Paste it into the `BoomPop URL` row of the show's `Fast Facts` sheet: URL only, no label or trailing spaces. If the row is missing, add it directly below the Main POC rows, after checking the whole sheet for a duplicate. If the cell already holds a link, it's stale: overwrite it and say so in your report.
7. Read the cell back. It must start with `https://app.boompop.com/invitation/` and match the event you were just in.

**Adding a question to an event that already has an RSVP form:** open **Guest Management** → **Manage guest experience** → **Questions**, add it, then **Save & Close**. BoomPop warns that guests who RSVP'd "Going" will get an email about the new questions. Check the guest list first. If anyone besides the requester is marked Going, stop and ask before pressing **Continue**. Wait for the panel to close before leaving the page, then reopen it to confirm the question saved.

The invite code differs from the event code in the BoomPop header, so copy the link rather than building it.

Leave the Email addresses box empty and don't press **Preview & Continue**. That's the send path, and it isn't part of this job.

## Add one session to an existing show

Both systems get the item in the same pass. Check each agenda for a matching session first so nothing is added twice. If only one system saves, say so in the report.

- **BoomPop:** add it as in step 7, using the title exactly as given. Fill vendor, room and notes only if you were given them.
- **Smartsheet:** add a row to the show's `Agenda` sheet, chronologically within its day. Position it with `siblingId` set to the session it follows, then check the order. Adding with `parentId` and `toBottom` lands it at the top of the day.

| Column | Value |
|---|---|
| Activity | The session type, such as `Meet The Expert`, not the presenter |
| Who's Involved | The presenter, such as `Dr. Example` |
| Start Time, End Time | Text in `H:MM AM/PM` form |
| Location, Notes | Only if given |

## When an input is missing (fictional examples)

- **Successful run.** "Create KBYG for Example Eye Expo, Springfield." The schedule row gives the dates, venue, Tier 2 and two devices. The agent mirrors the latest completed Tier 2 page, builds the agenda, previews as guest, files the invite link in Fast Facts and reports the reference page used.
- **No hotel qualifies.** For a Tier 2 show, Brex has no 3 or 4 star hotel within 10 miles at or under the limit. The Lodging section stays visible with the dates filled and `[Hotel Name]` and `[X] miles` in brackets, and the report lists the closest options for the event owner to choose from.
- **No tier.** The show's Tier is `-`. The agent stops and asks which reference page to use.
- **Blank venue.** The VENUE cell is empty and the show folder doesn't name it. The agent asks and leaves the venue details out until it has an answer.

## Boundaries

- Never edit, hide or save anything on the reference page.
- Don't send invitations, or press **Preview & Continue** or **Publish to Guest Calendars**, unless explicitly asked. A repository merge authorizes neither.
- In Brex, search and read only. Never book a room.
- Add no product claims. Devices appear only as listed on the schedule.

## Report

Say what you built and link it: the reference page used, the invite link filed, the hotel recommended (rate, miles, stars), the sections hidden, any placeholders still on the page and anything you couldn't confirm.

## Review limitations

Kaelyn should review this before production use. BoomPop's screens can change, so treat the labels above as observed in October 2026 and check them on the live app. The steps have not been run from this repository.
