#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
if [[ $(uname -sm) != "Linux x86_64" ]]; then
    echo "These builds require Linux x86-64." >&2
    exit 1
fi
for cmd in curl sha256sum tar xz unzip; do
    command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 1; }
done

mkdir -p .video/{bin,downloads} media renders
download() {
    local dest=".video/downloads/$1" url="$2" checksum="$3"
    if [[ ! -f "$dest" ]]; then
        echo "Downloading $1"
        curl --fail --location --show-error --silent --retry 3 --proto '=https' \
             --output "$dest.part" "$url"
        mv "$dest.part" "$dest"
    fi
    printf '%s  %s\n' "$checksum" "$dest" | sha256sum -c -
}

blender=blender-5.3.1-linux-x64
ffmpeg=ffmpeg-n9.1-7-gb19b76de55-linux64-gpl-9.1
if [[ ! -f .video/$blender/.installed || ! -x .video/$blender/blender ]]; then
    download "$blender.tar.xz" "https://download.blender.org/release/Blender5.3/$blender.tar.xz" \
        32949925325bb85ee4273ea4c05841aa7abad81c5549c1543409f6824bc182fe
    tar -xJf ".video/downloads/$blender.tar.xz" -C .video
    touch ".video/$blender/.installed"
fi
if [[ ! -f .video/$ffmpeg/.installed || ! -x .video/$ffmpeg/bin/ffmpeg || ! -x .video/$ffmpeg/bin/ffprobe ]]; then
    download "$ffmpeg.tar.xz" \
        "https://github.com/FFmpeg-Builds/FFmpeg-Builds/releases/download/autobuild-2026-11-30-12-45/$ffmpeg.tar.xz" \
        1baa4ab43583a6c9882e7c7e61ed3bf16f8f09254c9a4265d616c30fe1fdf173
    tar -xJf ".video/downloads/$ffmpeg.tar.xz" -C .video
    touch ".video/$ffmpeg/.installed"
fi
ln -sfn "../$blender/blender" .video/bin/blender
for program in ffmpeg ffprobe; do
    ln -sfn "../$ffmpeg/bin/$program" ".video/bin/$program"
done

if [[ ! -x .video/bin/uv ]]; then
    download uv.whl \
        'https://files.pythonhosted.org/packages/82/2e/71128f4d8235d7d82560f0c9ab305f26880a2122e4402f464dff7aae14f1/uv-0.14.0-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl' \
        db600d1278ae358b79cad74f956e1e147a9d234303dbf67c2749bb9f0446bb66
    unzip -jo .video/downloads/uv.whl '*/scripts/uv' -d .video/bin
fi
export UV_CACHE_DIR="$PWD/.video/cache" UV_PYTHON_INSTALL_DIR="$PWD/.video/python"
export UV_PYTHON_BIN_DIR="$PWD/.video/bin" UV_NO_CONFIG=1
if [[ ! -x .video/venv/bin/python ]]; then
    .video/bin/uv venv --python 3.12.16 --managed-python .video/venv
fi
.video/bin/uv pip install --only-binary :all: --python .video/venv/bin/python \
    -r tools/video/requirements.txt
./video check
