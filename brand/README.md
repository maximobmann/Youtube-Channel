# The channel mark

**Every time the channel name “seam” appears in a video, the original red profile icon must appear beside it for the entire shot.** This includes the opening, titles, lower thirds, credits, end screens, previews, vertical edits and process videos. When the voice names the channel, put the paired graphic on screen for that beat too. Review captions and any screen recordings of the channel. A constant corner watermark is unnecessary.

[![The red profile icon beside the lowercase channel name on the Room 308 opening card](../production/room-308/poster.jpg)](seam-lockup.png)

[Transparent PNG for editors](seam-lockup.png) · [Original 800 × 800 channel profile image](seam-profile.jpg) · [Channel](https://www.youtube.com/@madebyseam)

## In an editor

Place `seam-lockup.png` as one layer with alpha. The file includes both the red avatar and the name. Keep the proportions, the gap and the original icon colours. Use one transform, mask and opacity curve so neither part appears early or vanishes alone. Keep the whole graphic clear of captions, mobile controls and crops. On a bright shot, switch the lettering to dark ink or shade the background locally. Keep the icon red.

The default is Outfit at weight 650 in warm white, with an icon-to-letter gap of 22% of the icon diameter. The [font](Outfit.ttf) comes from [Google Fonts](https://github.com/google/fonts/tree/main/ofl/outfit) under its [OFL](OFL.txt). The font licence applies to the typeface. The image is the channel’s own profile artwork.

## In code

Install with `./video setup` once per checkout. These commands create fresh transparent assets.

```bash
./video brand renders/credit.png --diameter 320
./video brand renders/credit-on-light.png --diameter 320 --ink 090E13
```

The compositor takes an 8-bit BGR frame. The left coordinate is the icon’s left edge unless `center=True`, which centres the whole pair. The vertical coordinate is always the icon centre. The return value is the bounding box `x, y, width, height`. Use this to record the steady portion of each appearance.

```python
from tools.video.seam_brand import place

# First card of Room 308. Animate opacity from 0 to 1 on the whole layer.
box = place(frame, x=164, cy=408, diameter=110, opacity=opacity)
```

The [helper](../tools/video/seam_brand.py) verifies the original image and font. If the files go missing, restore the tracked originals before exporting. A plain red dot or a newly drawn letter loses the channel identity.

## Checking an export

[Room 308](../production/room-308/brand.json) and the [walkthrough](../production/room-308/process-brand.json) provide real examples. Record **every occurrence**, using a fully visible hold for the pixel check. `first` is zero-based, `stop` is exclusive. `x` and `y` are the icon’s upper left in output pixels. `diameter` is its height. Add `"ink": "090E13"` when using dark lettering.

```bash
./video check-brand production/room-308/process.mp4 production/room-308/process-brand.json
```

The checker compares both the icon and the letters in each declared frame. Animated entrances and exits, undeclared channel mentions, spoken credits, partially cropped layers and screen recordings need a second visual and audio pass. Scrub both sides of the fade and search the script, titles and SRT for the channel name. Record what was checked in `brand_review`. Use an empty `brand_spans` array only after confirming the episode contains no channel appearance.
