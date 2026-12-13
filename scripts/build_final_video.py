"""Assemble the final demo video aligned to the recorded narration audio."""
import subprocess
import sys
from pathlib import Path

from build_demo_video import (
    FFMPEG, PAD, FIG, MAT, STILL, W, H, FPS, make_title_png,
)

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "docs" / "video_build"
BUILD.mkdir(parents=True, exist_ok=True)
AUDIO = Path(r"C:\Users\hyfgg\Desktop\学期大作业\音频素材")
OUT = MAT / "ProjectSem3_2025_Demo_final.mp4"

FFPROBE = FFMPEG.parent / "ffprobe.exe"
TITLE_HOLD = 3.5
PAD_TAIL = 0.6

SEGMENTS = [
    {
        "audio": "1. Opening.m4a",
        "clips": [
            {"kind": "title", "title": "1. Opening", "subtitle": "Raspberry Pi moisture sensor project"},
            {"kind": "image", "src": FIG / "fig_repo_placeholder.png"},
            {"kind": "image", "src": MAT / "微信图片_20261213132513_40_14.jpg"},
        ],
    },
    {
        "audio": "2. Agile Process.m4a",
        "clips": [
            {"kind": "title", "title": "2. Agile Process", "subtitle": "Scrum sprint, backlog and burndown"},
            {"kind": "image", "src": STILL / "still_product_backlog.png"},
            {"kind": "image", "src": STILL / "still_sprint_backlog.png"},
            {"kind": "image", "src": FIG / "fig_burndown.png"},
        ],
    },
    {
        "audio": "3. Hardware and Wiring.m4a",
        "clips": [
            {"kind": "title", "title": "3. Hardware and Wiring", "subtitle": "FC-28 sensor on Raspberry Pi 5"},
            {"kind": "image", "src": MAT / "微信图片_20261213132513_40_14.jpg"},
            {"kind": "image", "src": MAT / "微信图片_20261213150825_44_14.jpg"},
            {"kind": "image", "src": FIG / "fig_wiring_placeholder.png"},
            {"kind": "image", "src": MAT / "微信图片_20261213144204_41_14.jpg"},
            {"kind": "video", "src": MAT / "干燥状态.mp4"},
            {"kind": "image", "src": MAT / "微信图片_20261213150047_42_14.jpg"},
            {"kind": "video", "src": MAT / "湿润状态.mp4"},
            {"kind": "image", "src": MAT / "微信图片_20261213150048_43_14.jpg"},
        ],
    },
    {
        "audio": "4. Data Collection.m4a",
        "clips": [
            {"kind": "title", "title": "4. Data Collection", "subtitle": "Cleaned sensor data rows"},
            {"kind": "image", "src": STILL / "still_csv_head.png"},
        ],
    },
    {
        "audio": "5. Preprocessing and Analysis.m4a",
        "clips": [
            {"kind": "title", "title": "5. Preprocessing and Analysis", "subtitle": "Denoising, normalization and statistics"},
            {"kind": "image", "src": FIG / "fig_timeseries.png"},
            {"kind": "image", "src": FIG / "fig_normalized.png"},
            {"kind": "image", "src": FIG / "fig_scatter.png"},
        ],
    },
    {
        "audio": "6. Models.m4a",
        "clips": [
            {"kind": "title", "title": "6. Models", "subtitle": "Linear regression and LSTM forecast"},
            {"kind": "image", "src": STILL / "still_code_tree.png"},
            {"kind": "image", "src": FIG / "fig_regression.png"},
            {"kind": "image", "src": FIG / "fig_lstm_loss.png"},
            {"kind": "image", "src": FIG / "fig_lstm.png"},
        ],
    },
    {
        "audio": "7. Evaluation.m4a",
        "clips": [
            {"kind": "title", "title": "7. Evaluation", "subtitle": "MAE, RMSE and R2 comparison"},
            {"kind": "image", "src": FIG / "fig_model_comparison.png"},
        ],
    },
    {
        "audio": "8. Challenges and Improvements.m4a",
        "clips": [
            {"kind": "title", "title": "8. Challenges and Improvements", "subtitle": "Limitations and future work"},
            {"kind": "image", "src": STILL / "still_challenges.png"},
        ],
    },
    {
        "audio": "9. Repository and Commit History.m4a",
        "clips": [
            {"kind": "title", "title": "9. Repository and Commit History", "subtitle": "GitHub ProjectSem3_2025"},
            {"kind": "image", "src": FIG / "fig_repo_placeholder.png"},
        ],
    },
    {
        "audio": "10. Closing.m4a",
        "clips": [
            {"kind": "title", "title": "10. Closing", "subtitle": "Final report cover and contents"},
            {"kind": "image", "src": STILL / "still_report_cover.png"},
            {"kind": "image", "src": STILL / "still_report_contents.png"},
        ],
    },
]


def run(args):
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stderr)
        raise SystemExit(proc.returncode)


def probe_dur(path: Path) -> float:
    r = subprocess.run(
        [str(FFPROBE), "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


def render_clip(clip, dur, out: Path):
    if clip["kind"] == "video":
        run([
            str(FFMPEG), "-y", "-i", str(clip["src"]),
            "-vf", PAD, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out),
        ])
        return
    if clip["kind"] == "title":
        png = BUILD / f"title_{out.stem}.png"
        make_title_png(clip, png)
        src = png
    else:
        src = clip["src"]
    run([
        str(FFMPEG), "-y", "-loop", "1", "-t", f"{dur:.3f}", "-i", str(src),
        "-vf", PAD, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out),
    ])


def build_segment(idx, seg):
    audio = AUDIO / seg["audio"]
    audio_dur = probe_dur(audio)
    video_dur = sum(probe_dur(c["src"]) for c in seg["clips"] if c["kind"] == "video")

    n_title = sum(1 for c in seg["clips"] if c["kind"] == "title")
    n_still = sum(1 for c in seg["clips"] if c["kind"] == "image")
    target = max(audio_dur + PAD_TAIL, video_dur + TITLE_HOLD)
    single_title = n_title == 1 and n_still == 0
    title_dur = target if single_title else TITLE_HOLD
    img_budget = max(target - video_dur - n_title * title_dur, 2.0 * n_still)
    per_img = img_budget / max(n_still, 1)

    parts = []
    for j, clip in enumerate(seg["clips"]):
        out = BUILD / f"final_s{idx:02d}_{j:02d}.mp4"
        if clip["kind"] == "video":
            render_clip(clip, None, out)
        elif clip["kind"] == "title":
            render_clip(clip, title_dur, out)
        else:
            render_clip(clip, per_img, out)
        parts.append(out)

    silent = BUILD / f"final_seg{idx:02d}_silent.mp4"
    list_file = BUILD / f"final_seg{idx:02d}.txt"
    list_file.write_text("\n".join(f"file '{p.as_posix()}'" for p in parts), encoding="utf-8")
    run([
        str(FFMPEG), "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", str(silent),
    ])

    seg_av = BUILD / f"final_seg{idx:02d}.mp4"
    run([
        str(FFMPEG), "-y", "-i", str(silent), "-i", str(audio),
        "-af", "apad", "-t", f"{probe_dur(silent):.3f}",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
        str(seg_av),
    ])
    print(f"segment {idx:02d} audio {audio_dur:.2f}s -> {seg_av.name}")
    return seg_av


def main():
    seg_files = [build_segment(i, seg) for i, seg in enumerate(SEGMENTS)]
    list_file = BUILD / "final_concat.txt"
    list_file.write_text("\n".join(f"file '{p.as_posix()}'" for p in seg_files), encoding="utf-8")
    run([
        str(FFMPEG), "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c:v", "copy", "-c:a", "copy", str(OUT),
    ])
    print(f"final video: {OUT}")


if __name__ == "__main__":
    sys.exit(main())
