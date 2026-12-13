"""Assemble a silent rough-cut demo video from existing figures and clips.

Missing screen recordings are left as English title cards to replace later.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "docs" / "figures"
MAT = Path(r"C:\Users\hyfgg\Desktop\学期大作业\图片视频素材")
BUILD = ROOT / "docs" / "video_build"
BUILD.mkdir(parents=True, exist_ok=True)

FFMPEG = Path(r"C:\Users\hyfgg\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe")
FONT = "C:/Windows/Fonts/arial.ttf"

W, H, FPS = 1920, 1080, 30
PAD = (
    f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
    f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,"
    f"fps={FPS},format=yuv420p"
)

SEGMENTS = [
    {"kind": "title", "title": "1. Opening", "subtitle": "Raspberry Pi moisture sensor project", "dur": 4},
    {"kind": "image", "src": FIG / "fig_repo_placeholder.png", "dur": 6},
    {"kind": "image", "src": MAT / "微信图片_20261213132513_40_14.jpg", "dur": 6},

    {"kind": "title", "title": "2. Agile Process", "subtitle": "Scrum sprint, backlog and burndown", "dur": 4},
    {"kind": "image", "src": FIG / "fig_burndown.png", "dur": 8},

    {"kind": "title", "title": "3. Hardware and Wiring", "subtitle": "FC-28 sensor on Raspberry Pi 5", "dur": 4},
    {"kind": "image", "src": MAT / "微信图片_20261213132513_40_14.jpg", "dur": 6},
    {"kind": "image", "src": MAT / "微信图片_20261213150825_44_14.jpg", "dur": 6},
    {"kind": "image", "src": FIG / "fig_wiring_placeholder.png", "dur": 8},
    {"kind": "image", "src": MAT / "微信图片_20261213144204_41_14.jpg", "dur": 6},
    {"kind": "video", "src": MAT / "干燥状态.mp4", "dur": None},
    {"kind": "image", "src": MAT / "微信图片_20261213150047_42_14.jpg", "dur": 5},
    {"kind": "video", "src": MAT / "湿润状态.mp4", "dur": None},
    {"kind": "image", "src": MAT / "微信图片_20261213150048_43_14.jpg", "dur": 5},

    {"kind": "title", "title": "4. Data Collection", "subtitle": "Screen recording to be added", "dur": 4},

    {"kind": "title", "title": "5. Preprocessing and Analysis", "subtitle": "Denoising, normalization and statistics", "dur": 4},
    {"kind": "image", "src": FIG / "fig_timeseries.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_normalized.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_scatter.png", "dur": 6},

    {"kind": "title", "title": "6. Models", "subtitle": "Linear regression and LSTM forecast", "dur": 4},
    {"kind": "image", "src": FIG / "fig_regression.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_lstm_loss.png", "dur": 6},
    {"kind": "image", "src": FIG / "fig_lstm.png", "dur": 6},

    {"kind": "title", "title": "7. Evaluation", "subtitle": "MAE, RMSE and R2 comparison", "dur": 4},
    {"kind": "image", "src": FIG / "fig_model_comparison.png", "dur": 8},

    {"kind": "title", "title": "8. Challenges and Improvements", "subtitle": "Screen recording to be added", "dur": 4},

    {"kind": "title", "title": "9. Repository and Commit History", "subtitle": "GitHub ProjectSem3_2025", "dur": 4},
    {"kind": "image", "src": FIG / "fig_repo_placeholder.png", "dur": 6},

    {"kind": "title", "title": "10. Closing", "subtitle": "Report cover to be added", "dur": 4},
]


def run(args):
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stderr)
        raise SystemExit(proc.returncode)


def make_title_png(seg, out_png):
    img = Image.new("RGB", (W, H), "#111827")
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(FONT, 54)
    f2 = ImageFont.truetype(FONT, 30)
    b1 = d.textbbox((0, 0), seg["title"], font=f1)
    d.text(((W - (b1[2] - b1[0])) / 2, H / 2 - 70), seg["title"], font=f1, fill="white")
    b2 = d.textbbox((0, 0), seg["subtitle"], font=f2)
    d.text(((W - (b2[2] - b2[0])) / 2, H / 2 + 20), seg["subtitle"], font=f2, fill="#9ca3af")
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
