---
name: lumenis-webinar-clips
description: Turn a recorded Lumenis webinar (ON24 event or exported MP4) into branded 9:16 social clips of 15s to 2min, with synced captions, lists, pull quotes, the webinar-series header and end card, and music. Proposes candidates and stops for the content owner's approval; renders only approved clips. Use after the show for social clips, reels, shorts or cut-downs.
---

# Webinar social clips

Owner: Ted (content).
Status: draft procedure, written 2026-10-30 from the first webinar run (eight OptiLIGHT clips rendered and reviewed), updated 2026-11-03 from a round of caption and audio revisions and 2026-12-29 with the content owner's creative direction. Review required.

The editor (you) chooses the moments, writes the on-screen words and keeps them compliant. A local video toolkit does the mechanical work: download, transcription, cutting and rendering.

## Creative direction

These rules apply to every clip and to [trailers](../lumenis-webinar-trailer/SKILL.md).

1. **Open with a question on screen.** The first thing the viewer sees is a short, simple question that names the topic, such as "What do new device launches need?" Write it for someone who has never heard of the webinar, the speaker or the device. It doesn't have to be spoken.
2. **Use a graphic when it does the job better than the speaker's face.**
   - **When:** the speaker describes something you can picture (a schedule, a room, a sequence, a before and after), the idea is abstract and a picture makes it click, or the footage is weak. Leave the speaker on screen when the power is in their expression, a personal story or a line that lands by itself. A video with no graphic is fine.
   - **Invent.** Don't limit yourself to graphics that already exist. Ask what the viewer would need to see to understand the idea with the sound off. Think of three different ways to show it, drop the most obvious one unless it's clearly the best, and pitch your favorite.
   - **Check it before pitching.** Would it still make sense with the words removed? Does something change on screen that tells the story? If not, it's decoration, so cut it. Words animated on a plain card aren't a graphic.
   - **Pitch before building.** Describe each graphic to the content owner in one sentence with the clip proposal: what's on screen, what changes and when. If a clip doesn't need one, say why in a few words.
   - **Limits.** Illustrate what the speaker says: no invented numbers, results or real patient details. Stay within the clip's brand system. Hold a finished graphic about 1.5 seconds so a first-time viewer can take it in.
   - **Examples that work:** an appointment book whose empty new-device column shows the problem, and a calendar that fills with bookings to show the payoff. Copy the thinking, not the drawing.
3. **Set type in sentence case.** No all caps in questions, titles, quotes, lists or end cards. Product names keep their own capitals. For these videos this replaces the brand systems' uppercase headline rule.
4. **Keep the screen simple.** Give the viewer one thing to read at a time. When a graphic or card carries the point, drop the text competing with it. Don't put everything the speaker says on screen a second time. Required disclosures and disclaimers always stay.
5. **Edit ruthlessly.** Cut tangents, filler, repetition and anything that doesn't move the story forward. If someone's picture is weak but their words are good, keep the voice and put a graphic over it. Never cut in a way that changes what the speaker meant or removes a claim's qualifier.
6. **Keep the music in one style.** Every video uses high-energy electronic music in the style and mood of the toolkit's reference track, `2B`. Tracks can differ between videos, but the set should sound like one series.
7. **Make every video stand on its own.** Each one needs a clear hook, a takeaway the viewer can repeat, and a reason to keep watching between the two. Let the story set the length: if it works in 25 seconds, don't stretch it to 60.

The toolkit's ready-made graphics (appointment book, guest list, calendar) fit a launch-party story; other topics need new ones built. Ordinary 16:9 clips can't show opening questions or graphics yet. Tell the content owner which of these rules a render can't meet.

## Inputs

- **The recording:** an ON24 event ID, or an exported MP4.
- **The video toolkit** (FFmpeg, whisper.cpp and Remotion, with its own `README.md` and `make-clips` procedure). It isn't in this repository yet. Ask the content owner for it; without it, stop after proposing clips (a supplied transcript supports the proposal without running the toolkit).
- **Brand system:** OptiLIFT or OptiLIGHT ([brand systems](../../../assets/design-system/README.md)). Lumenis Corporate isn't built in the toolkit yet. Ask if it isn't established.
- **The webinar's title** and registered subtitle, and the speakers' names and titles ([KOL library](../../../assets/kol-library/index.md)).

## Release prerequisites

Confirm the selected brand fits the product and audience; do not apply OptiLIGHT or OptiLIFT branding to unrelated Aesthetics products. Unsupported brands can receive a proposal, but rendering waits for the appropriate brand template. Confirm speaker recording and promotional reuse permission, patient-image consent where relevant, headshot rights, claim review and any required testimonial disclosure before rendering or release. A webinar recording, paid-speaker disclaimer or public headshot alone is not approval. Hold the affected material when evidence is missing. Keep rights evidence and transcripts outside Git. Separate content-owner selection from final release approval; do not upload or post without authorization.

## Procedure

Run in two passes. Pass 1 ends at the approval gate.

### Pass 1: propose

1. **Ingest and transcribe** with the toolkit, or use a supplied transcript for a proposal when the toolkit is unavailable. If ON24 credentials or the speech model are missing, stop and say what the owner must set up. Never ask for credential values in chat.
2. **Read the whole transcript.** Use ON24's own transcript, when there is one, to correct names, product names and clinical terms.
3. **Propose 3 to 8 clips.** Each runs only as long as its story needs (15 to 120 seconds), starts on the first word of a sentence and ends after a complete thought. It must stand alone: no "as I said earlier", no unexplained "this slide". It opens with an on-screen question, reaches the speaker's strongest line within the first 3 seconds of speech and leaves one takeaway. List the cuts for each, and pitch a graphic in one sentence or say why it doesn't need one. In order of preference: patient stories, specific practice numbers, how-to or workflow advice, quotable lines. Skip slide-dependent passages.
4. **Check compliance before anyone sees it,** with the [claims check](../lumenis-claims-check/SKILL.md): every headline, list item, quote, caption and post copy. A speaker's practice experience appears as experience ("In my practice..."), with "One practice's experience. Individual results vary." where needed, never as a product claim. Write `OptiLIFT` and `OptiLIGHT`. No hype, exclamation points or emoji. Flag earnings, payback and "why we chose Lumenis" lines for legal review rather than dropping them quietly. Note that testimonial disclosure is needed if the speakers were paid.
5. **Stop for approval.** Show a table: id, timestamps, length after cuts, opening question, takeaway, graphic pitch (or why none), what's cut, why it works, compliance flags. Only clips the owner approves go on.

### Pass 2: build and render approved clips

6. **Time everything to the phrase.** Re-transcribe each approved clip on its own and take every time for lists, quotes and cuts from that, never from the full-webinar transcript, which drifts by up to a second. Animated text comes up evenly over the time the speaker takes to say the whole phrase, never word by word as it's said.
7. **Frame the speaker.** Crop to the speaker's own tile, so other participants and black bars never show, with the head centred.
8. **Keep the camera calm.** Change the shot at cuts and otherwise at most every 8 seconds. Frequent punch-ins on a webcam look nervous.
9. **Apply the webinar-series look.** The header shows "Lumenis Webinar Series", the webinar title and "Watch now". The end card shows the series label, the title large and "Watch the full webinar on demand". A final pull quote holds to the cut so no video flashes before the end card. Don't end on a full-screen graphic that doesn't land. On OptiLIGHT, rays radiate from just outside a corner, never mid-frame. Use only the selected brand system and its permitted logos and motifs; do not mix systems merely by flagging the mixture.
10. **Proofread the captions.** At most six words per card, no um or uh, longer phrases held longer, and no card too short to read. Never repeat on-screen graphic text in a caption. Word paired list items in parallel and in full ("make the most" pairs with "make less", not a fragment). When a full-screen card cuts off the start of a phrase, drop the fragment and carry the key word into the next caption. Fix punctuation, capitals and spacing yourself. After any caption edit, re-read the captions on both sides of it, not only the one you changed. A caption that starts a new thought on screen gets a capital, even when the speaker runs on from the sentence before, and the first caption after the header always does. Deleted words can take their punctuation with them, so put it back. Removing a caption removes only the text: the audio stays, and lists and quotes stay timed to the spoken phrase.
11. **Add music.** Choose a track in the style set by the creative direction. It must be cleared for commercial use, leveled to the speech and sitting at about 0.16 under it. Keep the license and permitted-platform evidence; verify any required attribution and Content ID clearance or whitelisting before posting.
12. **End the audio cleanly.** End before an audible in-breath; a breath after the last word sounds like the speaker is about to say more. When the last word runs straight into the next one, fade it out over a few tens of milliseconds at the boundary, found on a 10 ms spectrum (voicing against hiss) rather than from transcript word times, and let the picture run on. Never start the clip's closing fade before the last word has ended. If you can't listen, measure: transcribe the finished file and confirm it ends on the last word with nothing after it, check the boundary on the spectrum, report what you measured and ask the owner to listen.
13. **Render stills, check, then render video.** For a new graphic, show the content owner stills of its start, middle and finish, and wait for an OK before the full render. Look at every still: face in frame, headline on two lines at most, callouts readable, captions clear of the face. After rendering, pull frames from the MP4 at every list, quote and cut, and look at them. Pilot a new treatment on one clip before rolling it out. Render a webinar from one session at a time unless the toolkit keeps each run's working files separate.
14. **Hand over.** The review folder holds only the newest MP4 of each clip; superseded versions go to an archive, never deleted. Post copy stays with the working files. Report what you checked and what you didn't verify. Approved clips go to the [content hub](../lumenis-content-hub/SKILL.md); posting is the owner's call.

## Missing inputs

- No toolkit: propose clips from the transcript and stop before step 6.
- No brand decision: propose, but don't render.
- A cue word isn't heard in the clip's own transcript: fix the cue. Don't accept a fallback time.
