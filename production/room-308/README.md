# Room 308

**The Murder Between Two Timestamps** · Grace Millane · 11:02.042 · 1920 × 1080 · 24 fps

[![Making Room 308, with the red channel icon beside the name and the light around the door](poster.jpg)](https://github.com/maximobmann/Youtube-Channel/raw/refs/heads/main/production/room-308/process.mp4)

**[Watch or download the making-of film](https://github.com/maximobmann/Youtube-Channel/raw/refs/heads/main/production/room-308/process.mp4)** · 2:34 · [Transcript](transcript.md) · [English captions](process.en.srt) · [Start the next episode](../workflow/README.md)

The public MP4 is a narrated production walkthrough built from the original renders, camera geometry, timing data and two versions of the mix. It includes seven chapters and optional English captions. The full documentary, private edit kit and third-party archive images stay with the editor.

## What to carry forward

The reference cut uses the **suspense mix**, the **21:41 lift cover** and the [red channel icon beside the name](../../brand/README.md). The in-film title is *Room 308*. The YouTube title is *The Murder Between Two Timestamps*. Keep those roles separate.

The [Natalie McNally film](https://www.youtube.com/watch?v=uZgZN4h3b7U) worked because a camera, a journey and a broadcast could be compared. Its repeated pushes into photographs made the next camera move predictable. The [50 edit notes](mcnally-review.md) led to a different division of labour. Documents and photographs stay still long enough to inspect. The camera moves through an environment we built. A cut connects the two when a detail changes meaning.

For a new story, find two records the viewer can compare, a question they can answer together and one detail that matters to the person’s family. Keep the voice conversational. An unexplained, verifiable detail can do more for suspense than an ominous adjective.

## Where to start in the files

| File | What it answers |
| --- | --- |
| [Shot list](shots.csv) | Which of the 111 events is on screen, how many frames it lasts, which source starts it and how it enters. |
| [Archive register](sources.csv) | The 29 stills, including 16 distinct CCTV frames, with source pages, first use, repeat appearances and editorial limits. |
| [Voice timing](voice.csv) | The in, out, following gap and starting audio sample for all 30 passages. |
| [Credit coordinates](brand.json) · [Walkthrough coordinates](process-brand.json) | Which fully visible frames contain the combined profile image and lettering. |
| [Workflow examples](../workflow/examples.md) | How observations from this production become testable changes for the next one. |

Film times use **HH:MM:SS:FF** at 24 fps. The end frame is exclusive. Shot names such as `Blender/lift-signal.blend` identify files in the private edit kit. The media itself is stored separately. In the walkthrough, ordinary chapter times are minutes and seconds.

## Trace the story through the edit

| Film time | Editorial choice |
| --- | --- |
| 00:00 | Start with the recorder and the offer to hand over a suitcase. Let the viewer wonder why a simple offer would be difficult to check. The [reported interview](https://news.sky.com/story/grace-millane-murder-trial-cctv-shows-accused-take-backpackers-body-to-wood-11860174) is paraphrased. There is no police audio. |
| 00:55 | Give Grace a life outside the mystery through her travels and a message home. The lights are atmospheric. The graduation portrait stays still. [Profile](https://news.sky.com/story/grace-millane-a-gregarious-talented-student-who-wanted-to-travel-the-world-11938696) |
| 03:01 | Separate entry into the hotel at 21:40 from the lift image a minute later. Establish Camera 9 before the audience knows it will return. [Court record, paragraphs 2–3](https://www.courtsofnz.govt.nz/assets/cases/2021/2021-NZSC-74.pdf) · [Lift image sequence](https://news.sky.com/story/grace-millane-what-happened-in-the-last-hours-of-british-backpackers-life-11866557) |
| 04:29 | Return from the interview account to the shop image and the return to the hotel. Keep the approximate morning time approximate. [Trial report](https://www.1news.co.nz/2019/11/12/police-showed-man-accused-of-grace-millanes-murder-image-of-him-holding-suitcase-morning-after-date/) |
| 05:32 | Compare stills 25 and 34. The same camera and floor indicator let us recognise the space. Use fixed insets. A separate camera shows part of the trolley. Attribute the count of two cases to [the account heard in court](https://www.theguardian.com/world/2019/nov/13/grace-millane-trial-jury-shown-cctv-of-accused-transporting-suitcase-with-body-inside). |
| 07:40 | Measure the interval from 21:41 to 01:29. Midnight sits 139 minutes into a 228-minute scale. The search provides an upper limit. The precise time of death remains unknown. [Reasons, paragraph 3](https://www.courtsofnz.govt.nz/assets/cases/2021/2021-NZSC-74.pdf) |
| 08:16 | Return to the opening offer. The second studio model illustrates the [prosecution’s replacement theory](https://news.sky.com/story/grace-millane-murdered-by-man-seeking-total-domination-court-hears-11866017). The two cases on the trolley and a later replacement are separate questions. |
| 09:43 | Shift from the investigation to the [Love Grace Handbag Appeal](https://www.lovegrace.co.uk/about). Give the flower, handwriting and portrait room to finish the story. |

The register records provenance. Recheck publication rights and the notices attached to the original court documents before releasing or reusing archival material. Preserve existing blurs. Keep stock city views, symbolic light, original phone graphics and reported evidence distinct. The opening disclosure and end credits establish the reconstruction language without a persistent corner label.

## Build the door cut

![Two adjacent frames, with the edges of the red light matched](match-cut.jpg)

1. **Shot 87.** Start on Blender frame 4 of `lift-signal.blend`. The animated lens goes from 30 mm through 26 mm to 19.6 mm as the camera turns toward the door. Bring the red light up from floor level. Finish on source frame 214, film frame 11,915.
2. **Shot 88.** Set a 32 mm camera in `case-threshold.blend`. Place two slim emitters 0.337 m either side of centre. The top light sits 1.51 m above the deck. Start on source frame 2. The first studio frame is film frame 11,916, **00:08:16:12**.
3. **Cut cleanly.** Toggle the two frames on mute. The bright edges should keep the eye in place while the object changes. The following camera move reveals the case. The red is symbolic light. The process film shows the original mesh guides at 00:18.

The 34 Blender setups supply 40 picture events. Among the 110 boundaries, 61 are straight cuts. The others use 16 brief focus dips, 10 dissolves, 9 cool travelling wipes, 6 centre-opening reflections, 4 pale light transitions and 4 warm wipes. The [shot list](shots.csv) gives their exact frame counts. Use the transition that explains the relationship. A still can lead directly to a moving camera.

The palette uses deep blue-black `#090E13`, warm white `#F0ECE2`, cool labels `#9AB1BF`, amber `#F3C28D` and a red accent `#FF6157`. Newsreader carries editorial titles, Manrope handles explanatory text and IBM Plex Mono sets time and source details. Outfit belongs to the channel mark.

## Hear the difference

Play the [walkthrough](process.mp4) at **01:26.50** and **01:31.50**. Both excerpts use 00:11.15 through 00:15.25 from the same film clock, with the same spoken take. The original and revised passages measure approximately −15.59 and −15.60 LUFS before the walkthrough master. The difference is in the arrangement.

- Keep dialogue at the centre. Cut clean passages, check consonants across edits and leave time for the viewer to inspect an image. At 48 kHz each 24 fps frame occupies exactly 2,000 samples.
- Layer the original score, room tone and effects with a pulse, bowed texture, short detail sounds and metal accents. At **00:14.33** the accent follows “suitcase” as the picture cuts to the wheels. Give the words some space in the middle frequencies.
- Pull the background down by 9 dB from about **08:15.10 to 08:16.25**, bringing it back at the door cut. Let the pulse end before the family sequence. Bring in piano underneath the appeal.
- Reuse the same checked stereo stream for both picture encodes. The suspense export measured **−16.2 LUFS integrated, −2.3 dBTP and 6.0 LU range** after AAC encoding. Treat those as observations from this film. Listen to the next one on its own terms.

The narration, original score and sound-design recordings were generated with Sound. The edit used selected passages, individual repairs, level rides and a final stereo mix. A synthetic voice can drift between takes. Audition both sides of every join with and without the score.

## Choose the cover after the cut

The first cover put a clean suitcase in a glossy red doorway. It read like an advertisement. The replacement uses one familiar, low-resolution record from the story. Still 25 has a real **21:41:07** stamp. The cover restates **21:41** and obscures one face in red. Those two edits belong to the packaging. Keep the source unchanged in the evidence register. The title creates a question about the missing time. The film answers what can be known and states the limit.

## Deliver and verify

The documentary contains 15,889 progressive frames, 31,778,000 audio samples per channel and 176 English caption cues. Both 1080p exports use Rec. 709, square pixels, H.264 and 48 kHz stereo AAC. The approximately 3.73 GB suspense master preserves the higher-bitrate picture. The approximately 1.40 GB copy is easier to transfer. The revised audio is identical in both.

The [red icon and name](../../brand/README.md) fade together over the recorder and in the credits. The two suspense exports were decoded end to end after the update. The encoded audio in each matched its pre-branding copy byte for byte. Use the following checks on a checkout with the local master available.

```bash
./video check-brand production/room-308/process.mp4 production/room-308/process-brand.json
./video check-brand /path/to/Room-308-suspense-master.mp4 production/room-308/brand.json
```

**Next editor** · Read the [workflow](../workflow/README.md), test the new episode’s three major and five smaller improvements, then write a fresh handoff. Borrow the technique that fits the next discovery. Leave the hotel, red door and suitcase with this story.
