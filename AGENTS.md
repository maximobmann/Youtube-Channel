# Channel production references

## Standing rule · Every video runs 8 to 12 minutes

**Plan, write and cut every new video to finish between 8 and 12 minutes, with the intro and end screen included.** The owner set this rule on January 2, 2027 to save narration credits while the channel is small. It stays until the channel has substantial viewership, and only the owner lifts it.

- Write about 5,600 to 8,400 characters of narration. The narrator uses roughly 700 characters per minute of finished film.
- Time a rough version before recording. If it runs over 12 minutes, cut the script first. Record the final narration once, then redo only the weak lines.

## Start here for a new video

1. Read [the latest cut](production/latest.json), its linked brief and [the episode workflow](production/workflow/README.md) before planning a new film. For “latest video”, “Room 308”, “Grace Millane”, “the two timestamps” or “the improved one”, use [The Murder Between Two Timestamps](production/room-308/README.md). The [narrated MP4](production/room-308/process.mp4), [searchable transcript](production/room-308/transcript.md), [111 shots](production/room-308/shots.csv) and [mix notes](production/room-308/README.md#hear-the-difference) record how it was made. Use the revised suspense mix and 21:41 cover as the reference.
2. **Whenever the name “seam” appears in any video, show the real red profile icon alongside it for the full appearance.** Use [the combined graphic](brand/seam-lockup.png) or [the channel compositor](brand/README.md). Keep both parts together in every fade, title, credit, crop and preview. Include spoken channel mentions in this review.
3. **The AI must make and test improvements before production.** Compare with the latest film. Run `./video plan NAME` and prototype at least three substantial changes, covering story, picture and sound, plus five separate small refinements. Record a distinct sample, test and observed result for each. Research and short prototypes belong here. Wait for `./video preflight NAME` to pass before writing the full script, recording final narration, rendering production shots or assembling the episode. Replace failed experiments. A generic checklist cannot stand in for the trials.
4. Use `./video episode NAME …` for production. Default to 1920 × 1080 at 24 fps and 48 kHz stereo. Hold real photographs steady. Use movement in motivated shots, light and transitions. Check each source and distinguish reconstructions from documentary images. Preserve intelligible speech and enough room to hear the sound design. Retain the shared voice rule below.
5. Watch and listen through the finished export. Log a timecoded result for every change, verify every appearance of the channel mark and run `./video review NAME MOVIE`. Leave a handoff and update the latest reference when a film becomes the new standard. Keep unreleased media and private working files outside public Git. An upload or public release needs the owner’s authorization.

## Must change for the next video

Apply the [channel’s narration rule](README.md#must-change-for-the-next-video) to the script and voice performance. The narrator and viewer follow the evidence together. Use “Let’s take a look at…” in place of “Look at…” when an invitation helps. Otherwise let the discovery lead. Check the rough narration by ear for direct commands and repeated “let’s” cues before recording the final take.

## First video · seam

For “first video”, “911 film”, “The Night 911 Went Quiet” or “How a Software Bug Disrupted 911 in Seven States”, start with [the finished film brief](first-video/README.md). It records the final decisions and what to carry into a new episode. [Production notes](first-video/production.md) cover timecodes, graphics, sound and verification. The [upload copy](first-video/youtube-description.txt) includes credits and sources.

The 911 film covers the April 2014 routing outage. The [aviation pilot](PILOT.md) is a separate outline. The earlier [911 edit plan](production/fern-pink-panthers/911.md) documents proposals. Use the finished brief for the final local master.

## Reference studies

“Fern Pink Panthers” refers to the two studies in [production/fern-pink-panthers/](production/fern-pink-panthers/README.md). Start there when a chat asks about the reference film or its editing style. The [second study](production/fern-pink-panthers/typography.md) covers typography, phrasing, document reveals and interfaces. The [illustrated PDF](production/fern-pink-panthers/Fern-Type-and-Language.pdf) opens with six frame comparisons.

The [scene log](production/fern-pink-panthers/timeline.md) has both joined and part-local times. The studies can be read without the original MP4s. The [911 edit plan](production/fern-pink-panthers/911.md) and [layout tests](production/fern-pink-panthers/type-tests.md) are original proposals for the channel. Use the reference film for craft. Check historical claims about the outage against independent sources.
