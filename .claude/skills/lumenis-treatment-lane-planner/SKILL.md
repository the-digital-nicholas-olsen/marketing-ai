---
name: lumenis-treatment-lane-planner
description: Plan a tradeshow booth's treatment capacity - how many lanes are open, how many hours clinical can cover with breaks, and (Tier 1 only) how many KOL treatment hours must be backfilled, or (Tier 2/3) when KOLs are at the booth to talk with customers - then build the show and treatment schedule. Use at E9 (T-100 at Tier 1-2, T-75 at Tier 3), E7 (T-80 at Tier 1-2, T-65 at Tier 3) and D9 (Calendly: T-50 at Tier 1-2, T-37 at Tier 3) of a tradeshow. Drafts the plan; Kaelyn and Nicholas approve.
---

# Treatment lane planner

Owner: Kaelyn, with Nicholas.
Status: draft procedure, written 2026-11-03 from the Vision tradeshow planning session; not yet run. Review required.

## Inputs

- Show hours per day (exhibitor portal), and the booth layout and lane count: B2 at Tier 1, B3 at Tier 2. Tier 3 is one lane at a table.
- Clinical trainers attending, and how long each is willing to treat per day. At Tier 1-2 the lane plan (T-100) comes before attendance is confirmed (E1, T-75), so plan with the clinical trainers expected and update the plan when E1 confirms them. At Tier 3, E9 waits for E1.
- The show's tier and type (R1): optometry or ophthalmology.

## Tier 2 and Tier 3 shows: KOLs don't treat

At Tier 2 (small) and Tier 3 (tabletop) shows, KOLs are only at the booth or table to talk with customers (Meet the Expert). Only clinical trainers do treatments, and they cover each other's breaks; sales reps never treat. So for these tiers:

- Skip steps 4 and 5 below. Size the lanes to what clinical can cover; with one trainer, the lane closes during breaks. Don't plan KOL treatment hours.
- At Tier 3, if no clinical trainer attends, there are no treatments: tell EJ so the Calendly schedule (D9) and sign-up QR (L3) are skipped.
- Plan **KOL booth hours** instead: 1-2 hour blocks around peak traffic, recorded in E9 Key Info as "KOL booth hours" (Tier 3: "KOL table hours").
- Marketing usually isn't on site, so the schedule (E7) names the booth captain or attending rep as the KOLs' on-site contact.

Steps 4 and 5 apply to Tier 1 shows only.

## E9 Lane plan (T-100 at Tier 1-2, T-75 at Tier 3)

1. **Lanes.** With sales and clinical, decide how many lanes are open at once (usually 1-3).
2. **Hours needed** = open lanes x show hours, per day.
3. **Clinical coverage.** Hours each trainer treats per day, minus breaks. Clinical can't treat all day. Sales reps never treat, at any tier.
4. **(Tier 1 only) KOL hours to fill** = hours needed - clinical coverage. Only LIFT-trained KOLs. No IPL at shows: it needs an enclosed space.
5. **(Tier 1 only) KOL role.** Decide per show and write it in Key Info:
   - **Treat:** multi-lane optometry shows (Vision Expo, Vision Source Exchange), where trainers tire and KOLs can fire the device.
   - **Talk:** ophthalmology shows (AAO), where KOLs cost about $1,000/hour and don't treat in their own practices. Clinical treats; KOLs talk with customers, prospects and leadership (Hannah's recommendation).
6. **Block length** follows the gap: up to 4-hour blocks at Vision Expo or Vision Source Exchange (Tier 1). At Tier 2/3 shows, KOL booth blocks are 1-2 hours.

Output: one table per day (time slots x lanes, clinical or "KOL needed"), saved to the project folder; totals in E9 Key Info.

## E7 Show and treatment schedule (T-80 at Tier 1-2, T-65 at Tier 3)

Build it from the E9 grid before the KOL invites go out (K2), so each invite offers a real time slot. Add the treatment blocks to the show's `Agenda` sheet in the lane row format in [Smartsheet working tips](../../../divisions/vision/smartsheet/smartsheet-working-tips.md#agenda-sheets). Mark each KOL block as open, then add every other item: Meet the Experts, dinner (N6), education sessions, wet labs. Fill in each KOL's name as they confirm (K4), and avoid KOL overlap. Send to everyone attending; EJ and Hannah confirm it works for clinical. At Tier 3, the Calendly slots (D9) are built from this schedule.

## D9 Calendly schedule (T-50 at Tier 1-2, T-37 at Tier 3)

Owner: EJ. At Tier 1 and Tier 2, build it from the E9 lane plan in the show notes, not from E7, because the landing page form redirects to it from T-35. Tier 3 has no landing page: build one column from the E7 schedule.

1. One bookable calendar per lane (or one event with as many slots per time as there are lanes), covering show hours only, with breaks blocked. Slots follow the clinical treatment hours, not KOL hours.
2. Required fields: name, email, practice, city and state, so on-site and pre-show bookings both come through complete.
3. Test: book and cancel one slot; record the link in Key Info.
4. On site, attendees book themselves from Calendly QR codes in stanchions at the booth (L3); no calendar exports are needed. Keep Calendly signed in and live through the show.

## Example (fictional)

Tier 1: two lanes, 8 hours a day for 2 days = 32 hours. Two trainers treat 6 hours a day each = 24 hours. KOL hours to fill = 8, offered as four 2-hour blocks.

Tier 2/3: a one-lane show, 8 hours a day for 2 days. Two clinical trainers alternate so the lane is always covered (with one trainer, the lane closes during their breaks). KOLs are booked for two 2-hour booth blocks a day at peak traffic, to talk with customers.

## Boundaries

- Drafts only. KOL invites (K2) offer the open KOL blocks from the E7 schedule and go through [lumenis-kol-comms](../lumenis-kol-comms/SKILL.md).
- KOL rates come from the row's Key Info, never from memory.
