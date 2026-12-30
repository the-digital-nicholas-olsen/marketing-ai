# Trade show tracking in Smartsheet and Asana

- Division: US Vision Marketing only. Do not apply this procedure to Aesthetics or Hospital.
- Scope: keeping a trade show's basic details the same in both trackers. Creating the show's planner folder is separate; see [trade show planner](trade-show-planner.md).
- Systems: the `<year> Event Schedule` sheet in the Vision Marketing Events workspace in Smartsheet, and the **VISION TRADESHOWS** project in Asana. Links and IDs remain in the internal work system.
- Subject owner: Kaelyn Gray; maintainer: @the-digital-nicholas-olsen.
- Status: draft for review.
- Source and review: the two-tracker rule is Kaelyn Gray's instruction, 2026-12-30. The field mapping was observed by reading both 2027 trackers the same day. Revalidate column, field and option names before operational use.

## Use this when

- Someone adds a new trade show.
- A detail held in both trackers changes for an existing show, for example the exhibitor registration is confirmed or the dates move.

## Rules

1. **A new trade show goes in both trackers.** Add the row in Smartsheet and the task in Asana as one job.
2. **An update to one goes in the other too.** This covers every field in the mapping below.
3. **Trade shows only.** On the 2027 trackers, Accelerates, webinars and internal meetings are on the event schedule but not in the Asana project. Don't add them to Asana unless asked.
4. **If the trackers already disagree, stop and ask** which one is right. Don't overwrite either one by guessing.

## Required inputs

For a new show: name, dates, city, tier and registration status. Ask for anything missing; don't guess it. Venue, booth size, devices and website can follow when known.

## Field mapping

| Smartsheet column | Asana field | Notes |
|---|---|---|
| `EVENT` | Task name | Use the same show name in both |
| `WHEN` | Start date and due date | First and last day of the show |
| `CITY` | `Location` | City and state |
| `TIER` | `Tier` | 1, 2 or 3 |
| `REG?` star on | `Registered?` = Confirmed | Exhibitor registration is confirmed |
| `REG?` star off | `Registered?` = Not confirmed, or Not yet published | Star off doesn't say which one applies; ask if it isn't clear |
| None | `Quarter` | Work it out from the show's start date |
| None | `Shows website` | The show's public site |
| `VENUE`, `BOOTH`, `DEVICES`, `CLINICAL`, `TREATMENT` | None | Smartsheet only |

`Tier` in Asana also has a "Cut" option for a show the team isn't attending that year. Ask how to show the cut in Smartsheet before changing or removing the row.

## Procedure

1. Open the event schedule for the year the show happens and find the show. Match on name **and** city, because a series name can repeat.
2. Find the same show in the Asana project, in that year's section.
3. For a new show, check that it isn't already in either tracker. Then add the row in date order, and add the task to that year's section. If the year has no sheet or section yet, stop and ask.
4. For an update, change the mapped field in both trackers.
5. Read both back and compare every mapped field.
6. Report what changed in each tracker. If only one could be updated, say which one is still out of date.

If the session has no connector for one of the systems, use the browser. See [Smartsheet working tips](smartsheet-working-tips.md).

## Examples (fictional)

**Update:** "We're registered for Example Eye Expo." Turn on the `REG?` star in Smartsheet and set `Registered?` to Confirmed in Asana.

**Missing input:** "Add Example Optometry Congress, June 3-5 in Example City." The tier and registration status are missing, so ask for both before adding the show to either tracker.

## Mistakes to avoid

- Updating one tracker and reporting the job as done.
- Adding an Accelerate or webinar to the Asana project because it's on the event schedule.

## Open items

- Edits made directly in either tracker don't carry over by themselves. No automatic sync is set up.
- How to show a cut show in Smartsheet is undecided.
