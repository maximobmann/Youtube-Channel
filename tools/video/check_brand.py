"""Check the declared steady portions of channel credits in the encoded picture."""
from pathlib import Path
import argparse
import json
import cv2
import numpy as np
from seam_brand import lockup, verify_assets


def errors(crop, ref, diameter):
    # Check the colours of the mark and its lettering separately. Ignore the
    # translucent edges where 4:2:0 encoding blends the art with the picture.
    delta = cv2.absdiff(crop, ref[:, :, :3]).mean(axis=2)
    mask = cv2.erode((ref[:, :, 3] >= 250).astype(np.uint8), np.ones((3, 3), np.uint8))
    cols = np.arange(ref.shape[1])
    return tuple(float(delta[(mask > 0) & region].mean())
                 for region in (cols < diameter, cols >= diameter))


def scan(movie, spans):
    verify_assets()
    if not isinstance(spans, list):
        raise ValueError("Expected a list of steady spans")
    if not Path(movie).is_file():
        raise ValueError("Choose an existing video")
    cap = cv2.VideoCapture(str(movie), cv2.CAP_FFMPEG, [cv2.CAP_PROP_N_THREADS, 2])
    try:
        if not cap.isOpened():
            raise ValueError("Could not open the video")
        width, height, length = [int(cap.get(k)) for k in
                                  [cv2.CAP_PROP_FRAME_WIDTH, cv2.CAP_PROP_FRAME_HEIGHT, cv2.CAP_PROP_FRAME_COUNT]]
        if length < 1:
            raise ValueError("No frames")
        if not spans:
            print("No credit declared. Only a human playback review can confirm that.")
            return
        for span in spans:
            keys = ("first", "stop", "x", "y", "diameter")
            if not isinstance(span, dict) or not all(type(span.get(k)) is int for k in keys):
                raise ValueError("Each credit needs integer first, stop, x, y and diameter")
            first, stop, x, y, d = (span[k] for k in keys)
            ink = span.get("ink", "F0ECE2")
            if not isinstance(ink, str):
                raise ValueError("Supply a six-digit hex colour for lettering")
            ref = lockup(d, ink)
            h, w = ref.shape[:2]
            if not 0 <= first < stop <= length or not (0 <= x <= width-w and 0 <= y <= height-h):
                raise ValueError("Invalid span or clipped channel mark")
            cap.set(cv2.CAP_PROP_POS_FRAMES, first)
            for n in range(first, stop):
                ok, frame = cap.read()
                if not ok:
                    raise ValueError(f"Could not decode frame {n}")
                e = errors(frame[y:y+h, x:x+w], ref, d)
                if not all(v <= 26 for v in e):
                    raise ValueError(f"Inspect frame {n}. Mean icon and type errors were {e[0]:.1f}, {e[1]:.1f}")
            print(f"Paired mark present in frames {first}–{stop-1}.")
        print("Check fades, speech and undeclared credits manually.")
    finally:
        cap.release()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("report", type=Path, help="JSON file with brand_spans")
    args = p.parse_args()
    try:
        data = json.loads(args.report.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Expected an object with a brand_spans array")
        scan(args.movie, data["brand_spans"])
    except (KeyError, ValueError, OSError) as e:
        p.error(str(e))
