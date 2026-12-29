# Video production on Linux

Run these commands from the repository root on an x86-64 Linux desktop. Setup needs Bash, curl, tar, xz, unzip, sha256sum, an internet connection and about 4 GB of free space before rendering. It works without administrator access. Allow extra space for frames and footage.

```bash
./video setup
./video blender
```

Setup verifies downloads for Blender 5.3.1, FFmpeg 9.1 with FFprobe and uv. It creates a Python 3.12 environment with [pinned packages](requirements.txt) for graphics, compositing and sound. The software lives in `.video/` inside this checkout. Existing system installations stay in place. Run setup again in each fresh clone.

Keep local scenes and sources in `media/` and generated frames and masters in `renders/`. Git ignores these folders and `.video/`. Back up your media separately. The [first film’s edit and original scenes](../../first-video/production.md) are stored separately from this repository.

## Producing a channel episode

Start with the [latest handoff](../../production/latest.json) and [improvement workflow](../../production/workflow/README.md). Use the production wrapper for each new episode after testing three major and five smaller changes. Replace the example name and paths with those for the episode.

```bash
./video plan next-film
# Fill in the plan and save one prototype per change in media/episodes/next-film/proof/.
./video preflight next-film
./video episode next-film blender
./video episode next-film export 'renders/next-film/%04d.png' renders/next-film.mp4 media/episodes/next-film/mix.wav
# Watch and listen, then add final checks and credit coordinates to the same plan.
./video review next-film renders/next-film.mp4
```

[Channel artwork](../../brand/README.md) includes the paired red icon and name. To verify the installation against the actual process film, run the tests and the encoded-frame check.

```bash
./video python tools/video/test_episode.py
./video check-brand production/room-308/process.mp4 production/room-308/process-brand.json
```

The underlying tools below support experiments, setup and working on individual shots. The episode wrapper runs the pre-production checks before starting those tools.

## Verify the installation

```bash
./video check
CYCLES_DEVICE=OPTIX ./video check
```

The first command uses the CPU. The second tests a compatible NVIDIA GPU and needs access to the host driver. Each check renders a temporary Cycles frame, reads it with OpenCV and Pillow, adds silent stereo audio, then encodes, probes and decodes an MP4. Setup runs the CPU check automatically.

## Render a shot

Set the camera, lighting, frame range, samples and colour management in Blender. For the first film’s format, use 1920 × 1080 at 24 fps with 100% resolution. For a native UHD shot, use 3840 × 2160. Start with a short range to judge detail and noise.

```bash
mkdir -p renders/shot01
./video blender -b media/shot01.blend -E CYCLES -F PNG \
  -o "$PWD/renders/shot01/####" -s 1 -e 48 -a -- --cycles-device OPTIX
```

Use `CPU` in place of `OPTIX` on a machine without a compatible GPU. Keep the source scene and frames so a retake can replace just the affected range. For linear compositing, keep a separate OpenEXR master and apply the display transform before making the delivery PNGs.

## Export and inspect

```bash
./video export 'renders/shot01/%04d.png' renders/preview.mp4
./video export 'renders/shot01/%04d.png' renders/film.mp4 media/mix.wav
./video ffprobe -hide_banner renders/film.mp4
./video ffmpeg -i renders/film.mp4 -vn -af ebur128=peak=true -f null -
```

Use a complete, consecutively numbered PNG sequence starting at 0001 in its own folder. Check for gaps, which can end the encode early. Match the audio length to the picture before export. For 48 frames at 24 fps the mix should last two seconds.

Export preserves even frame dimensions and defaults to 24 fps. For another frame rate, prefix the command with `FPS=30` or the matching rate. The preset encodes SDR BT.709 H.264 at CRF 16 with optional 48 kHz stereo AAC. It refuses to overwrite an existing file. Check the duration and listen to the mix after encoding.

For a 10-bit DNxHR HQX picture reel for editing, use high-bit-depth source frames and run

```bash
./video ffmpeg -n -framerate 24 -i 'renders/shot01/%04d.png' \
  -vf scale=out_color_matrix=bt709:out_range=tv:out_transfer=bt709:out_primaries=bt709 \
  -c:v dnxhd -profile:v dnxhr_hqx -pix_fmt yuv422p10le renders/shot01.mov
```

Use `./video python script.py` for standalone Skia, OpenCV, Pillow, NumPy, SciPy and SoundFile work. Blender scripts that import `bpy` run with `./video blender -b --python script.py`.
