# Youtube Channel

Faceless video essays about how things work and what happened when people put them to the test.

## Latest film · The Murder Between Two Timestamps

[![Making Room 308 · The channel mark and a red edge of light around the hotel door](production/room-308/poster.jpg)](https://github.com/maximobmann/Youtube-Channel/raw/refs/heads/main/production/room-308/process.mp4)

**[Watch or download Making Room 308](https://github.com/maximobmann/Youtube-Channel/raw/refs/heads/main/production/room-308/process.mp4)** · 2:34 · 1080p · 24 fps · [Transcript](production/room-308/transcript.md) · [English captions](production/room-308/process.en.srt)

The red light around a hotel door becomes the frame around a suitcase. [Inside the edit](production/room-308/README.md) shows how that cut works, where the two timestamps came from and what changed in the suspense mix. The [shot list](production/room-308/shots.csv) and [source register](production/room-308/sources.csv) make the film searchable by timecode.

## Making the next episode

**Every video runs 8 to 12 minutes until the channel has substantial viewership.** [Read the standing rule](AGENTS.md#standing-rule--every-video-runs-8-to-12-minutes)

**[Start the improvement phase](production/workflow/README.md)** · [Eight examples](production/workflow/examples.md) · [Plan template](production/workflow/plan.json) · [Latest reference](production/latest.json)

Before full production the AI must test three major changes across story, picture and sound and five smaller changes. Each needs its own comparison and result. Run `./video plan NAME` to start. Run `./video preflight NAME` before production and `./video review NAME MOVIE` after the final cut.

**Whenever “seam” appears in a video, pair it with the actual red profile icon for the whole appearance.** [Download the combined transparent graphic](brand/seam-lockup.png) or [use the compositor and check the exported video](brand/README.md).

## Getting recommended and gaining viewers

> [!IMPORTANT]
> **No setting guarantees a push.** Give a stranger a reason to click, show the promised scene in the opening, then return to it once the viewer can explain what happened.

For the [aviation pilot](PILOT.md), put four waiting planes in the thumbnail. Open on the same approach. By the replay, the viewer should understand how a taxiway could look like a runway.

[Read the Radde video summary and Studio checks](production/youtube-growth.md) · [Use impressions, clicks and retention to decide what to change](production/youtube-growth.md#what-to-change-after-publishing)

## Must change for the next video

**The narrator and the viewer are figuring it out together.** Write and deliver the script as if we’re sitting side by side with the same evidence. When a detail deserves a closer look, invite the viewer in with “let’s” or “we.” When the picture already draws the eye, go straight to the discovery.

| Direct instruction | How it should sound |
| --- | --- |
| “Now have a look at the bike outside the police station.” | “Let’s take a look at the bike outside the police station.” |
| “Go back to the park, to the two bikes by the gate. Now cross this little bridge.” | “We’ve seen the two bikes by the gate. Just across the bridge, three people saw a third.” |
| “Take a look at the date on the report of that last interview.” | “The interview was on the ninth. The report is dated the eighteenth.” |

**Required before the final recording** — Read the transitions aloud with the rough cut. Rewrite any line that gives the viewer a task, such as “look at,” “notice,” or “try finding.” Vary the phrasing so “let’s” stays natural. In the recording, let the emphasis fall on the clue and give the viewer a beat to spot it.

## Video production

[Install Blender, FFmpeg and the Python tools](tools/video/README.md) on Linux with `./video setup`. Open Blender with `./video blender` or test a render with `./video check`.

## Finished films

**[Room 308 · The Murder Between Two Timestamps](production/room-308/README.md)** · [The McNally review that shaped it](production/room-308/mcnally-review.md) · [Process film](production/room-308/process.mp4)

**[First video · How a Software Bug Disrupted 911 in Seven States](first-video/README.md)**

The [production brief](first-video/README.md) records the finished **seam** film, including the visual reference, investigation, edit decisions and handoff for future chats. [Production notes](first-video/production.md) · [Seattle comparison](first-video/seattle-thursdays.csv) · [YouTube description and credits](first-video/youtube-description.txt)

[Browse the 15 episode ideas](IDEAS.md) · [Read the aviation pilot outline](PILOT.md)

## Fern Pink Panthers · production reference

[Start with the study index](production/fern-pink-panthers/README.md) · [Read the illustrated 34-page PDF](production/fern-pink-panthers/Fern-Type-and-Language.pdf)

- [Pacing and shot design](production/fern-pink-panthers/craft.md) · [Scene log](production/fern-pink-panthers/timeline.md) · [Sound](production/fern-pink-panthers/sound.md)
- [Typography](production/fern-pink-panthers/typography.md) · [Narration](production/fern-pink-panthers/language.md) · [Documents](production/fern-pink-panthers/documents.md) · [Interfaces](production/fern-pink-panthers/screens.md)
- [Original direction for the 911 film](production/fern-pink-panthers/911.md) · [Three layout tests](production/fern-pink-panthers/type-tests.md)

## What the channel should feel like

Each episode starts with something a viewer can see but can't quite explain. Why is that plane lined up with four other planes? How do you get a broken cable off the bottom of the Atlantic? Why did a volcano explode sideways?

The subjects can range from aviation and internet infrastructure to history, engineering and everyday objects. The common thread is a real question with a satisfying visual answer. Avoid hypothetical catastrophes and speculation presented as history.

## Format to test

- **Length** — 8 to 12 minutes, with the intro and end screen included. [This is a standing rule](AGENTS.md#standing-rule--every-video-runs-8-to-12-minutes).
- **Voice** — Calm, curious and conversational. Assume a smart viewer with no technical background. Introduce jargon only when it helps explain something.
- **Look** — Dark backgrounds, warm white type, one accent color for the important detail. Mix archival material, maps, simple diagrams and occasional cinematic 3D reconstructions.
- **Sound** — Keep the words clear over a layered score, room sound and timed accents. Let a recurring sound disappear just before a reveal.
- **Packaging** — One intriguing idea in the title and a complementary clue in the thumbnail. A viewer should be able to recognize the subject on a phone.

## A repeatable way to make an episode

Use this outline with the [required pre-production trials and final review](production/workflow/README.md).

1. Write the question and a provisional one-sentence answer. Find the strongest original record and an independent account. Change the premise if the evidence disagrees.
2. Sketch the one visual that would make the answer click. If that fails, rethink the angle before writing a full script.
3. Open on a specific moment. Give viewers enough context to make a prediction, then show the evidence that explains what happened.
4. Use AI to organize sources, compare accounts, propose storyboards, draft animation code and check captions. Verify claims against the originals. Keep a record of the source, page or timestamp, and usage rights for every borrowed asset.
5. Record a rough narration and cut it against sketches. Run the [required narration check](#must-change-for-the-next-video) before the final take. Spend time on polished animation only where motion, scale or perspective matters. Label reconstructions and distinguish documented facts from interpretation.
6. Watch the cut on a phone. Check names, dates, units, pronunciation, legibility and audio. Publish sources in the description. Track where viewers leave and which questions they ask afterward.

Keep the production notes for each film. Use viewer response and the time each took to decide which subjects deserve a second episode.
