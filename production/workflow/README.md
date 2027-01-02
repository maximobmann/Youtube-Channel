# Before the next film

[Latest cut](../latest.json) · [Room 308 production notes](../room-308/README.md) · [Watch the process](https://github.com/maximobmann/Youtube-Channel/raw/refs/heads/main/production/room-308/process.mp4) · [Transcript](../room-308/transcript.md) · [Blank plan](plan.json) · [Worked examples](examples.md)

**Every new episode begins with an improvement phase.** The AI making the film must demonstrate at least **three major improvements and five smaller ones** before the full script, final narration, production renders or assembly begin. Keep each trial small. A useful comparison can take two sentences, two frames or four seconds of sound.

**Choose a story that fits in 8 to 12 minutes.** This is the [standing rule](../../AGENTS.md#standing-rule--every-video-runs-8-to-12-minutes) for every new video.

The current reference is *Room 308*, with the YouTube title *The Murder Between Two Timestamps*. Use the suspense mix, the 21:41 cover and the paired red channel icon. Read [the latest pointer](../latest.json) each time a project starts. The pointer moves forward as the channel improves.

## 1. Learn from the last edit

1. Read the linked brief and process transcript. Watch the process film when playback is available. If the full master is available, review the first minute, one middle section, the biggest reveal and the final minute. State which materials you could inspect. Use the shot log when the master is unavailable.
2. Write a short comparison. Which moment pulled us in? Where did the voice run ahead of the picture? Which cut felt predictable? Where did the sound either help the viewer or hide a word? Identify actual shots or timecodes.
3. Choose a subject with a visual question, independently supported discoveries and a human reason to care. Locate a primary record and a separate account. Confirm there is usable evidence for the turn before promising a story. Check what can be shown, who made it and what still needs clearance.
4. Write the question and tentative answer. Identify one detail that might overturn it. Use that detail to design a test. A proposed improvement must solve a problem in **this** episode.

## 2. Make eight real changes

Start a local plan from the repository root. Replace `next-film` with an unused short name. [Setup](../../tools/video/README.md) is needed once in a new checkout.

```bash
./video plan next-film
```

This creates `media/episodes/next-film/plan.json` and a `proof/` directory. These working files stay out of public Git. A second run protects the existing draft. A chat with read-only access can use the [same blank form](plan.json) and hand off the trials with it.

| Minimum | What must change | A useful trial |
| --- | --- | --- |
| 1 major story change | How the viewer reaches a discovery, how we establish a claim, or how we understand the person | Write two openings against the same record. Retain the one that invites a prediction the evidence can actually resolve. |
| 1 major picture change | How the camera, a reconstruction, an original diagram or a cut explains a relationship | Put two source frames beside a new moving study. Test it muted. State exactly what the eye can follow. |
| 1 major sound change | The role of narration, space, perspective, a recurring sound or silence across a sequence | Mix the same voice twice at matched loudness. Hear both on small speakers. Keep the version where the words and the change in meaning survive. |
| 5 distinct smaller changes | Five local refinements with separate benefits | Try a longer hold, an easier pronunciation, a quieter breath edit, better foreground separation or a more legible source crop. Check each independently. |

Use new trials on every episode. Retaining 24 fps, spelling a name correctly or including the required icon is routine production work. Dividing a single redesign into five cosmetic steps does not earn five improvements. If a trial fails, revise it or replace it. Save the failed idea separately if it explains a decision.

For each row, record the actual last-film detail in `baseline_detail`, what you **changed** in `change`, the comparison in `test`, the relative file in `evidence` and what you saw or heard in `observed`. Keep a unique sample in `proof/` for each row. A short written A/B, a frame pair, an audio comparison or a measurement log is suitable. A promise to try something later is incomplete. Leave `final_check` blank until the cut exists.

## 3. Pass the comparison before production

```bash
./video preflight next-film
```

If it fails, fix the trial and repeat the check. **Do not start production until this passes and the editor has assessed the actual results.** The command verifies the current reference, required fields, counts, major categories, distinct change descriptions, distinct observations, separate proof files and channel assets. It writes `preflight.json` with a fingerprint of the plan and samples. An AI editor can perform the comparison directly. No extra user sign-off is implied.

A passing form cannot judge whether a hook is fair, an inference holds, two sources are independent or a mix feels better. The person or AI editing the film remains responsible for those judgments.

## 4. Build from the winning tests

Use the episode command for production. It reruns preflight each time. Direct Blender, Python and FFmpeg commands are available for setup, small experiments, repairs and diagnostic checks. The episode launcher enforces the workflow on the production commands it runs.

```bash
./video episode next-film blender
./video episode next-film python media/episodes/next-film/assemble.py
./video episode next-film export 'renders/next-film/%04d.png' renders/next-film.mp4 media/episodes/next-film/mix.wav
```

The last two examples show alternative assembly routes using the episode’s own script or a prepared sequence and mix. The launcher sets `SEAM_EPISODE`. The editor supplies the project files.

- **Research and writing.** Build a source register with the claim, date, URL, page or time, evidence type, limitations, privacy and reuse status. Write in a conversational “we” voice. Listen to the [narration check](../../README.md#must-change-for-the-next-video) across joins. Let each reveal clarify a question the viewer already has.
- **Picture.** Hold photographs still. Use a fixed detail inset or cut to a new view when it teaches something. Move the camera through a built environment. Test the outgoing and incoming frames together. Use light, focus and a restrained colour scheme to guide attention. Disclose illustrations clearly at the beginning and in credits. Add a local label when the viewer could mistake a reconstruction for evidence.
- **Sound.** Lock the narration and map each breath before scoring. Layer room sound, a recurring texture, short accents and deliberate withdrawals. A/B the same line with and without a layer. Give ordinary life and the ending their own acoustic space. Listen through every edit for voice drift, mangled words or clipped tails.
- **Identity.** Whenever the name “seam” appears in a video, show the [actual red profile icon and name together](../../brand/README.md). Include spoken mentions. Apply one fade, crop and transform to the pair. Check all exports and previews.
- **Delivery.** Default to 1920 × 1080 progressive, 24 exact frames per second, Rec. 709 and 48 kHz stereo. Keep the approved audio stream in both the master and smaller upload copy. Verify duration, frames, audio sync, true peak, captions and playback. Compare title and thumbnail at phone size. The picture should supply a clue that the title leaves open.

## 5. Check what survived

Watch the finished export. In every `final_check` write the timecode, what the viewer can see or hear and the result. Revisit any change lost in the final edit. If the underlying proposal or evidence changes, retest it and update preflight before rebuilding. Fill in `brand_review` and the [credit coordinates](../../brand/README.md#checking-an-export) in `brand_spans`. Include the holds in all appearances. Review fades, narration and unlisted appearances manually.

```bash
./video review next-film renders/next-film.mp4
./video ffprobe -hide_banner renders/next-film.mp4
./video ffmpeg -v error -xerror -i renders/next-film.mp4 -map 0:v:0 -map 0:a:0 -f null -
./video ffmpeg -hide_banner -i renders/next-film.mp4 -vn -af ebur128=peak=true -f null -
```

Review verifies the preflight fingerprint, all final observations and the declared graphic holds. It saves a local `review.json` tied to that export’s SHA-256. Match that hash before using a report for delivery. Run the separate technical and listening checks too. Compare each video variant at the same timecodes.

## 6. Leave the next editor a record

Write a short handoff with the final title, thumbnail reasoning, source list, key cuts, tested improvements, rejected ideas, sound revisions and verification results. Include timecodes, a searchable transcript and a short process film made with publishable assets. Preserve earlier lessons in their own folder. When a new film becomes the approved reference, update `production/latest.json`, the [repository index](../../README.md), the [agent instructions](../../AGENTS.md) and the sample plan’s reference together.

Keep private review files, raw media, personal details, service links and credentials outside the public handoff. Publish only the material the owner authorised for that release.
