"""Exercise a Cycles frame, compositing libraries, stereo audio and MP4 delivery."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

import cv2
import fontTools
import numpy as np
from PIL import Image
from scipy import signal
import skia
import soundfile as sf


def run(*args):
    result = subprocess.run(args, capture_output=True, text=True, timeout=180)
    if result.returncode:
        print(result.stdout, result.stderr)
        result.check_returncode()
    return result.stdout


video = Path(__file__).resolve().parents[2] / "video"
device = os.getenv("CYCLES_DEVICE", "CPU")
# Keep desktop audio services out of the headless render.
os.environ.update(SDL_AUDIODRIVER="dummy", ALSOFT_DRIVERS="null", PULSE_SERVER="unix:/nonexistent")
with tempfile.TemporaryDirectory() as directory:
    folder = Path(directory)
    print(run("blender", "--version").splitlines()[0], "Cycles", device, flush=True)
    print(run("ffmpeg", "-version").splitlines()[0], flush=True)
    run("blender", "-b", "--factory-startup", "-noaudio", "-E", "CYCLES", "--python-exit-code", "1",
        "--python-expr", "import bpy; s=bpy.context.scene; s.render.resolution_percentage=25; "
        "s.cycles.samples=4; s.cycles.use_denoising=False",
        "-F", "PNG", "-o", folder / "####", "-f", "1", "--", "--cycles-device", device)
    frame = cv2.imread(str(folder / "0001.png"))
    if frame is None or frame.shape != (270, 480, 3) or frame.std() < 1:
        raise RuntimeError("Missing, blank or incorrectly sized Cycles frame")
    with Image.open(folder / "0001.png") as image:
        image.verify()
    mix = folder / "mix.wav"
    sf.write(mix, np.zeros((2000, 2)), 48000, subtype="PCM_24")
    movie = folder / "test.mp4"
    os.environ["FPS"] = "24"
    run(video, "export", folder / "%04d.png", movie, mix)
    streams = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-of", "json", movie))["streams"]
    picture, audio = streams
    if any(picture.get(key) != "bt709" for key in ("color_primaries", "color_space", "color_transfer")):
        raise RuntimeError("Expected BT.709 colour metadata")
    if (picture["codec_name"], picture["pix_fmt"], picture["r_frame_rate"],
            audio["codec_name"], audio["sample_rate"], audio["channels"]) != (
            "h264", "yuv420p", "24/1", "aac", "48000", 2):
        raise RuntimeError("Unexpected MP4 stream settings")
    run("ffmpeg", "-v", "error", "-xerror", "-i", movie, "-f", "null", "-")
    print(f"Verified Cycles, OpenCV {cv2.__version__}, Skia {skia.__version__}, "
          "24 fps H.264 and 48 kHz stereo AAC.")
