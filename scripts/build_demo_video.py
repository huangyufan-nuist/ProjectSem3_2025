"""Assemble a silent rough-cut demo video from existing figures and clips.

Missing screen recordings are left as English title cards to replace later.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "docs" / "figures"
MAT = Path(os.environ.get("MEDIA_DIR") or (ROOT / "media"))
MAT.mkdir(parents=True, exist_ok=True)
BUILD = ROOT / "docs" / "video_build"
BUILD.mkdir(parents=True, exist_ok=True)


def _tool(name: str) -> Path:
    found = shutil.which(name)
    if not found:
        raise SystemExit(f"{name} was not found on PATH")
    return Path(found)


FFMPEG = _tool("ffmpeg")
FFPROBE = _tool("ffprobe")
FONT = "C:/Windows/Fonts/arial.ttf"
FONT_BOLD = "C:/Windows/Fonts/arialbd.ttf"

W, H, FPS = 1920, 1080, 30
PAD = (
    f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
    f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,"
    f"fps={FPS},format=yuv420p"
)

STILL = FIG / "stills"

SEGMENTS = [
    {"kind": "title", "title": "1. Opening", "subtitle": "Raspberry Pi moisture sensor project", "dur": 4},
    {"kind": "image", "src": FIG / "fig_repo.png", "dur": 6},
    {"kind": "image", "src": MAT / "微信图片_20261213132513_40_14.jpg", "dur": 6},

    {"kind": "title", "title": "2. Agile Process", "subtitle": "Scrum sprint, backlog and burndown", "dur": 4},
    {"kind": "image", "src": STILL / "still_product_backlog.png", "dur": 8},
    {"kind": "image", "src": STILL / "still_sprint_backlog.png", "dur": 8},
    {"kind": "image", "src": FIG / "fig_burndown.png", "dur": 8},

    {"kind": "title", "title": "3. Hardware and Wiring", "subtitle": "FC-28 sensor on Raspberry Pi 5", "dur": 4},
    {"kind": "image", "src": MAT / "微信图片_20261213132513_40_14.jpg", "dur": 6},
    {"kind": "image", "src": MAT / "微信图片_20261213150825_44_14.jpg", "dur": 6},
    {"kind": "image", "src": FIG / "fig_wiring_diagram.png", "dur": 8},
    {"kind": "image", "src": MAT / "微信图片_20261213144204_41_14.jpg", "dur": 6},
    {"kind": "video", "src": MAT / "干燥状态.mp4", "dur": None},
    {"kind": "image", "src": MAT / "微信图片_20261213150047_42_14.jpg", "dur": 5},
    {"kind": "video", "src": MAT / "湿润状态.mp4", "dur": None},
    {"kind": "image", "src": MAT / "微信图片_20261213150048_43_14.jpg", "dur": 5},

    {"kind": "title", "title": "4. Data Collection", "subtitle": "Cleaned sensor data rows", "dur": 4},
    {"kind": "image", "src": STILL / "still_csv_head.png", "dur": 8},

    {"kind": "title", "title": "5. Preprocessing and Analysis", "subtitle": "Denoising, normalization and statistics", "dur": 4},
    {"kind": "image", "src": FIG / "fig_timeseries.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_normalized.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_scatter.png", "dur": 6},

    {"kind": "title", "title": "6. Models", "subtitle": "Linear regression and LSTM forecast", "dur": 4},
    {"kind": "image", "src": STILL / "still_code_tree.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_regression.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_lstm_loss.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_lstm.png", "dur": 6},

    {"kind": "title", "title": "7. Evaluation", "subtitle": "MAE, RMSE and R2 comparison", "dur": 4},
    {"kind": "image", "src": FIG / "fig_model_comparison.png", "dur": 8},

    {"kind": "title", "title": "8. Challenges and Improvements", "subtitle": "Limitations and future work", "dur": 4},

    {"kind": "title", "title": "9. Repository and Commit History", "subtitle": "GitHub ProjectSem3_2025", "dur": 4},
    {"kind": "image", "src": FIG / "fig_repo.png", "dur": 6},

    {"kind": "title", "title": "10. Closing", "subtitle": "Final report cover and contents", "dur": 4},
]


def run(args):
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stderr)
        raise SystemExit(proc.returncode)


def _hex(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def _gradient(img, top, bottom):
    t, b = _hex(top), _hex(bottom)
    px = img.load()
    for y in range(H):
        k = y / H
        row = tuple(int(t[i] + (b[i] - t[i]) * k) for i in range(3))
        for x in range(W):
            px[x, y] = row


def make_title_png(seg, out_png):
    img = Image.new("RGB", (W, H), "#0a0f1c")
    _gradient(img, "#0a0f1c", "#132033")

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse([1380, -120, 2020, 520], fill=(56, 189, 248, 22))
    od.ellipse([1460, -40, 1940, 440], outline=(56, 189, 248, 60), width=3)
    od.ellipse([-180, 720, 380, 1280], outline=(27, 42, 65, 255), width=3)
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)

    num = seg["title"].split(".")[0]
    water_size = 220 if len(num) > 1 else 300
    f_water = ImageFont.truetype(FONT_BOLD, water_size)
    f_tag = ImageFont.truetype(FONT_BOLD, 18)
    f1 = ImageFont.truetype(FONT_BOLD, 66)
    f2 = ImageFont.truetype(FONT, 30)
    f3 = ImageFont.truetype(FONT, 20)

    d.text((1260, 360), num, font=f_water, fill="#1b2a41")

    x = 190
    d.text((x, 250), "PROJECT SEM 3  ·  PLANT MOISTURE PREDICTION",
           font=f_tag, fill="#38bdf8")
    d.rectangle([x, 430, x + 84, 440], fill="#38bdf8")
    d.text((x, 470), seg["title"], font=f1, fill="#f8fafc")
    d.text((x, 575), seg["subtitle"], font=f2, fill="#cbd5e1")

    d.line([(x, H - 150), (W - x, H - 150)], fill="#1e293b", width=2)
    d.text((x, H - 120), "Raspberry Pi Plant Moisture Sensor Prediction",
           font=f3, fill="#64748b")
    repo = "ProjectSem3_2025"
    rb = d.textbbox((0, 0), repo, font=f3)
    d.text((W - x - (rb[2] - rb[0]), H - 120), repo, font=f3, fill="#64748b")
    img.save(out_png)


def image_seg(idx, seg, out):
    run([
        str(FFMPEG), "-y", "-loop", "1", "-t", str(seg["dur"]), "-i", str(seg["src"]),
        "-vf", PAD, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out),
    ])


def video_seg(idx, seg, out):
    run([
        str(FFMPEG), "-y", "-i", str(seg["src"]),
        "-vf", PAD, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out),
    ])


def main():
    list_file = BUILD / "concat.txt"
    lines = []
    for i, seg in enumerate(SEGMENTS):
        out = BUILD / f"seg_{i:03d}.mp4"
        if seg["kind"] == "title":
            png = BUILD / f"title_{i:03d}.png"
            make_title_png(seg, png)
            image_seg(i, {"src": png, "dur": seg["dur"]}, out)
        elif seg["kind"] == "image":
            image_seg(i, seg, out)
        else:
            video_seg(i, seg, out)
        lines.append(f"file '{out.as_posix()}'")
        print(f"built segment {i:03d} {seg['kind']}")

    list_file.write_text("\n".join(lines), encoding="utf-8")
    final = MAT / "ProjectSem3_2025_Demo_silent.mp4"
    run([
        str(FFMPEG), "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", str(final),
    ])
    print(f"final video: {final}")


if __name__ == "__main__":
    sys.exit(main())
