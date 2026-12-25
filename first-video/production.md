# First video · Production notes

[Finished film brief](README.md) · [Visual reference](frames.jpg) · [Upload copy and credits](youtube-description.txt) · [Seattle counts](seattle-thursdays.csv)

## How the story unfolds

Times are elapsed minutes and seconds, rounded down to match the player. Historical times are Pacific.

| Start | Scene | Editorial purpose |
|---|---|---|
| 00:00 | 23:54 over Washington | The time comes from the investigation. The satellite image is a daily observation. A field of 120 × 55 marks plus a “+” conveys more than 6,600 attempts. |
| 00:16 | Everett | The caller reported 37 tries. The state report also mentions 37 attempts by a wireless customer. Their identities cannot be linked from these accounts. |
| 00:54 | Heavy rescue | Seattle Fire logged a rescue at 00:11. The entry gives no route into dispatch. Hold that question for the ending. |
| 01:13 | Two kitchens | A fictional county boundary separates neighbors. Use landline addresses to explain how a router chooses a call center. |
| 02:11 | Colorado and Florida | Show one possible route. CenturyLink provided the state network and Intrado operated the two hubs. The map shows logical connections. Physical cable paths are unknown. |
| 02:57 | The ticket machine | A model stops at 99. The actual cumulative limit was 40 million line assignments. Free lines could still exist. |
| 04:18 | The reset | Investigators never established the last reset date. Persistence through software updates is an inference. |
| 04:38 | The spare | First remove power. Then keep the motor running and stop the tickets. The power lamp is an analogy. The real system raised low-priority alarms at 00:54. |
| 05:59 | Reports from dispatch | Kitsap heard of failed calls at 00:19. The King County report followed at 00:25. The trouble ticket opened at 00:45, before the alarms. |
| 06:38 | The quiet desk | Hold on the operator to let the viewer notice how little silence reveals. |
| 06:57 | Two requests | Routing requests continued while expected location queries fell away. The mismatch exposed the problem. Operators switched to Miami manually around 06:00. Washington reports restoration at 06:06. |
| 07:45 | Incident records | The four hourly totals are 3, 9, 11 and 3. Two entries at 02:55 are 41 seconds apart with different IDs. Keep both. |
| 08:21 | All 52 Thursdays | Expand from eight nearby Thursdays to a year on one scale. August 14 also had 26 incidents. |
| 09:01 | The same minute | A fire record and a failed police test call both appear at 01:58. Different desks, with no evidence of a shared call. |
| 09:35 | First estimate | Show the April 24 filing and label its roughly 4,500 failed calls in Washington as preliminary. |
| 09:54 | The missing interval | A later state list grew from 4,324 to 5,840. Its first version missed the opening 56 minutes. The cause of the entire increase remains unresolved. |
| 10:33 | Calling back | A temporary mobile identifier complicated follow-up. The first wireless callback numbers reached centers a week later. |
| 11:30 | Notification | Fifty-one centers reported hearing about the outage from someone other than CenturyLink. |
| 11:56 | California | Explain Verizon’s wireless routing trial and the three separate FCC settlements. |
| 12:16 | A new alarm | The new measure tracked the share of calls processed over 15 minutes. |
| 12:36 | The other witness | Count inputs and outputs on the machine. Return to the rescue at 00:11. A missing call needs evidence from upstream. |
| 13:14 | Credits | Separate filmed material, reconstructions, records, data and generated audio. |

**Source map.** The [FCC report](https://docs.fcc.gov/public/attachments/DOC-330012A1.pdf) covers timing on pp. 7–9, routing on pp. 10–13 and changes on p. 16. [Washington staff](https://apiproxy.utc.wa.gov/cases/GetDocument?docID=35&year=2014&docketNumber=140597) cover the counter on pp. 11–12 and local reports, notifications and callbacks on pp. 18–25. Compare the [April 24 filing](https://apiproxy.utc.wa.gov/cases/GetDocument?docID=6&year=2014&docketNumber=140597) with the later findings. The Oregon outage had a separate cause.

**Reproduce the comparison.** Filter [Seattle Fire](https://data.seattle.gov/Public-Safety/Seattle-Real-Time-Fire-911-Calls/kzjm-xkqj) to local Thursdays in 2014 from 00:00 inclusive to 04:00 exclusive. Group by date, count distinct incident numbers and retain the hourly breakdown. Compare with the [saved aggregates](seattle-thursdays.csv). Keep a common zero and fixed scale while the chart expands. These are incidents recorded by Seattle Fire. There is no one-to-one correspondence with 911 calls.

## Picture and sound

- **Opening.** Start on the time, then cut to the caller, headset, desk, server racks, disappearing contacts and the West Coast from orbit. The title runs from frame 312 through 395. Three ticks, corridor ambience, rack noise, a pressure swell and a switch click carry the sequence. No emergency-call recording appears.
- **Motion.** Let a new clue determine the cut. Move from a full document to its relevant line, keep the highlight on the page as it turns, then pause for reading. In the graphics project, the standard page starts near 1.6° of tilt and 4.6° of yaw. Alternate full frames with detail shots. Return to a set when something changes.
- **Type.** Set headlines in Outfit, with medium-weight support lines and light italic Poppins for attribution. Supersample the letters and blur a separate glow layer to preserve sharp edges. Ice `#E3F7FE` carries text, amber `#FFBE6C` picks out the decisive number. A filled contact starts a request. The open ring marks the reply we expected.
- **Blender.** Eight editable 5.3 scenes with 48 camera markers cover the caller and doorway, dispatch room, roadside account, records and callbacks, ticket machine and spare, headset desk, landline and neighboring houses. Gray interiors keep the blue subject and red intruder legible. The render used Cycles on a Radeon RX 9070 XT with HIP, HIP RT and GPU denoising.
- **Compositing.** Python, Skia and OpenCV combined camera frames, real pages, charts, photographs, footage and maps. FFmpeg handled media assembly and encoding. Satellite imagery, dispatch footage and server footage provide context. The [credits](youtube-description.txt) identify sources, edits and licenses.
- **Mix.** OpenAI Sound generated narration, score, effects and ambience. Speech was timed to picture, with corrective EQ between takes. Score and ambience were trimmed and faded at their original speed. Four 48 kHz, 24-bit stereo WAVs sum at unity gain. Measured mix levels were −16.6 LUFS integrated, 4.1 LU range and −2.1 dB true peak.
- **Listen again.** The synthetic voice shifts accent in the Everett section and some later passages. On a revision, compare replacement takes across adjacent scenes before locking picture.

## Edit handoff and checks

The following locations are relative to the local delivery folder. The full media package is separate from GitHub.

| Local item | How to use it |
|---|---|
| Film MP4 and English SRT | 1920 × 1080, 24 fps, H.264 with stereo AAC. Duration 13:31.417. The smaller full-length copy is 720p. |
| `Watch and sources.html` | Open beside the film for the linked transcript, citations, chapters, credits and interactive Seattle chart. |
| `Edit/` | The Resolve XML links 19 DNxHR HQX picture reels and four audio stems. The timeline starts at 01:00:00:00 and ends just before 01:13:31:10. The folder also holds the timed script, timeline CSV and Lua project builder. |
| `Edit/Graphics/` | Use the picture edit list and `retake.py` for replacements. For example, `python retake.py --shot 8` renders the 84-frame title. Place the silent replacement at 01:00:13:00. |
| `Edit/Blender/` | Use the camera guide to find a setup. Rerender the affected frames before rebuilding the composite. Blender camera ranges include the final frame. Graphics time ranges exclude it. |
| `Research/` | The local extracts retain incident IDs, the outage morning and all 52 Thursday totals. |
| `Press kit/` and `Channel/` | Opening preview, Seattle excerpt, stills, title, description, cover, profile icon and wordmark. |

**Verified.** Independently reconstructing the XML timeline from 176 picture sections reproduced all 19,474 source picture packets byte for byte. Four stems summed across 38,948,000 samples per channel with a residual of −136.7 dBFS RMS. Both MP4s were decoded and compared against the picture reference. Their 321 caption cues and 22 chapter starts were checked. The title replacement preserved the audio and subtitle data.

**Resolve limitation.** The local application session offered no usable window or scripting connection during the build. The XML and optional Lua builder are the handoff. Native project creation, DRP export and Resolve GPU preferences remain unverified.

## Identity and publication

The lowercase **seam** identity pairs a dark split disc on vermilion `#FD420E` with an Outfit wordmark. The curved gap stayed visible in a 24-pixel circular crop. The thumbnail uses a separate AI-generated dispatch-room illustration. Its headline uses outlined Outfit at weight 630 in white and red. The upload JPEG is 1600 × 900. It was checked at feed size and at 160 pixels wide.

The [YouTube draft](youtube-description.txt) has 15 viewer-facing chapters, condensed from the master’s 22 markers. It includes 31 links, media attribution, license links and the audio disclosure. The intended audience is general. The upload recommendation was to select “No, it’s not made for kids”, leave the separate adult restriction off, disclose generated media, and declare any real sponsorship. The upload status is unconfirmed.

[Back to the first video](README.md) · [Earlier design proposal](../production/fern-pink-panthers/911.md)
