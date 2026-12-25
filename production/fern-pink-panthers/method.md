# Clocks, measurements and limits

[Study](README.md) · [Scene log](timeline.md) · [Shot list](shots.csv) · [Sound](sound.md)

## What the files contain

The three user-supplied files named `videoplayback - Part 1 of 3.mp4`, `Part 2` and `Part 3` were reviewed in numerical order. “Pink Panthers” describes the subject. No claim is made about the official upload title or a higher-resolution master. The files contain H.264 picture at 640 × 320, 25 frames per second, and 44.1 kHz stereo AAC.

| File | Start on film clock | First frame | Frames | Length | Coded views |
| --- | --- | ---: | ---: | --- | ---: |
| 1 | 00:00.00 | 0 | 10,676 | 07:07.04 | 197 |
| 2 | 07:07.04 | 10,676 | 10,680 | 07:07.20 | 142 |
| 3 | 14:14.24 | 21,356 | 10,751 | 07:10.04 | 122 |
| Total | | | 32,107 | 21:24.28 | 461 |

The first join changes stills in the middle of a sentence. The second moves from a print to the group on the street. Both are counted once. The timeline follows the picture. Small audio offsets and AAC tails can shift signal readings by a few hundredths of a second. Treat sound times as approximate, especially around a join.

**How to seek** — Times are minutes and decimal seconds. At 25 fps a frame lasts 0.04 seconds. For 10:52.96 take 652.96 seconds minus 427.04 for Part 2. That gives 225.92 seconds, or **03:45.92** locally. The corresponding frame is 16,324 in the film and 5,648 in Part 2. All frame numbers are zero-based. The time after the final frame is the exclusive end.

## Picture

The first pass followed each numbered file from start to finish with one image per second, **1,287 samples**. Detailed passes used closer intervals and frame-by-frame checks around selected transitions, labels, repeated actions and focus changes. This method measured every frame. The visual review used samples throughout, without continuous real-time playback.

1. Decode all frames in order as 128 × 64 RGB proxies. Measure mean absolute difference between consecutive frames and compare with a local nine-frame median. Review candidate pairs visually, including secondary peaks and checks within longer intervals. Frame stepping helps reject a bright shard, motion blur or the next frame of a low-rate surveillance camera as a spurious edit.
2. Count a continuous camera move on a board as one view even when several images appear. Treat small TV content inside a physical set as part of that set. Mark ambiguous transitions or major changes inside a large inset, screen demonstration or fixed layout as **interpretive**. A lens refocus alone does not break the view.
3. The CSV contains 1 opening, 424 conventional cuts, 2 joins and 34 interpretive starts, including 22 in the sponsor section. The `note` field describes non-obvious boundaries. A soft transition requires a judgment about where to put the marker. These are estimates from the finished film. The original editing timeline was unavailable.
4. Check possible repeats with mean-centered 16 × 8 color thumbnails, compare normalized dot products at distant times, then inspect at higher resolution. The green counter comparison uses the first eight matching frames after the selected moment. Similarity does not identify the original project file.
5. For the focus check, compare average absolute four-neighbor Laplacian on grayscale crops of the customer and jewel in the supplied raster. In pixels from top left, the fixed crops are x 157–291, y 23–129 and x 346–503, y 82–180. From 04:02.12 to 04:02.40 the first falls from about 6.8 to 2.3 and the second rises from 4.4 to 13.2. This supports the visible transfer of fine detail. It cannot give a lens aperture.

Each scene-log observation spans 5–10 seconds, from the listed time to the next or the end of the film. These are **reading intervals**, independent of cut points. A row may start during a shot or refer to several shots. The HTML embeds the observations, shot data and speech intervals. Its local file controls use the browser’s media decoder. Seeking in a browser is approximate. Use the frame indexes in an editor for precise comparison.

## Duration checks

| Duration | Views | Time in seconds | Share of playback |
| --- | ---: | ---: | ---: |
| Under 1 s | 165 | 103.24 | 8.0% |
| 1 to under 2 s | 114 | 165.72 | 12.9% |
| 2 to under 4 s | 96 | 270.24 | 21.0% |
| 4 to under 8 s | 57 | 311.36 | 24.2% |
| 8 to under 16 s | 21 | 233.48 | 18.2% |
| 16 s or longer | 8 | 200.24 | 15.6% |

Mean 2.79 seconds, median 1.52. Excluding 06:00.68–07:00.72 gives 433 views, mean 2.83 and median 1.60. Removing all 34 interpretive starts instead yields 427 views, median 1.60. The 27 consecutive subsecond views beginning at 01:01.08 last only 15.20 seconds together. The 52.60-second board move alone lasts more than three times as long.

To check the shot list without any video files, run this Python from the study folder.

```python
import csv, statistics
with open("shots.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
start = [int(r["frame"]) for r in rows] + [32107]
length = [int(r["duration_frames"]) for r in rows]
assert start[0] == 0 and length == [b-a for a, b in zip(start, start[1:])]
for row, n in zip(rows, length):
    offset = [0, 10676, 21356][int(row["part"])-1]
    assert int(row["frame"]) == offset + int(row["part_frame"])
    assert n > 0 and n / 25 == float(row["duration_s"])
print(len(length), sum(length)/25, statistics.median(length)/25)
```

## Speech and audio

- Local English speech recognition used faster-whisper, the base English model, word timestamps and mono audio at 16 kHz. Count recognized words by their starts and divide by elapsed time for each interval. Repetition, names, foreign words, a clipped final syllable and speech near seams can all be wrong. The on-screen names take precedence over guessed spellings. No verbatim transcript is distributed.
- A separate Silero speech detector used threshold 0.5, minimum speech 140 ms, minimum silence 250 ms and zero padding. Coverage is the sum of overlaps with the selected interval. For comparison with cuts, round to the 25 fps grid and check the frames on both sides. Music and effects can confuse a classifier. Neither test isolates the narrator.
- FFmpeg EBU R128 analysis on the ordered decoded mix gives momentary and integrated loudness, loudness range and true peak. For local levels, divide stereo into 40 ms blocks and average squared amplitudes. Stereo power is the mean of left and right powers. Convert to dBFS with ten times the base-10 logarithm. For frequency comparisons use Hann-windowed transforms of these blocks.
- For the repeated-layer check decode each part to 8 kHz stereo, trim to its picture length and concatenate in order. Compare sample-aligned windows of (L−R)/2 and (L+R)/2 using Pearson correlation. For the first two short repeats use 11.400000, 658.278625 and 946.313375 seconds. Other locations are in the [sound table](sound.md). The search favors strong matches and cannot identify a stem.
- The 911 comparison uses the current silent export, its actual SRT and the frame and overlay routines from the rough-cut source. Its spoken-script document contains longer lines. Caption occupancy is the sum of cue durations, about 711.35 seconds. It measures text availability and says nothing about actual gaze.

The review used the supplied files locally. The [illustrated study](Fern-Type-and-Language.pdf) includes 18 selected frames for commentary and comparison. The original video files, soundtrack and transcription remain outside the repository. Reusing another filmmaker’s material in a production would need a separate source and rights review. The 911 proposal uses original layouts.
