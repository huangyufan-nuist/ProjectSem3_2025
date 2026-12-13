"""Transcribe narration audio and write a global SRT aligned to the final video."""
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

from build_final_video import SEGMENTS, AUDIO, BUILD, FFPROBE, FFMPEG

ROOT = Path(__file__).resolve().parent.parent
SRT = BUILD / "subtitles.srt"
MODEL_SIZE = "small"

# Standard narration text keyed by subtitle index, overrides ASR errors.
REWRITE = {
    1: "Hello, I'm Huang Yufan, a student of IoT.",
    2: "This project uses a Raspberry Pi to read temperature, humidity and soil moisture from a plant.",
    3: "It then predicts temperature for the next twelve hours.",
    4: "We compare a simple regression model with a small LSTM model.",
    5: "The project runs in one two-week Scrum sprint.",
    6: "All code is stored on GitHub.",
    7: "The project follows a single Scrum sprint.",
    8: "The product backlog lists twelve user stories.",
    9: "Each story follows the As a, I want, So that format.",
    10: "The sprint backlog selects these stories and breaks them into tasks.",
    11: "Each task has estimated and actual hours.",
    12: "The burndown chart shows how many hours remain,",
    13: "and compares the plan with the real progress.",
    14: "Excel keeps the backlog and burndown.",
    15: "Git and GitHub save every version of the code.",
    16: "The hardware uses a Raspberry Pi 5 and an FC-28 soil moisture probe.",
    17: "The sensor VCC connects to Pin 1 at 3.3 volts.",
    18: "GND connects to Pin 6.",
    19: "The digital output DO connects to GPIO 17 at Pin 11.",
    20: "The AO pin is not used.",
    21: "We do not have an ADC module, so the sensor only reports a dry or wet level.",
    22: "In the terminal test, the dry probe reads False, and the wet probe reads True.",
    23: "The first clip shows the dry pot with a weak green LED.",
    24: "After watering, the second clip shows the green LED turn on clearly.",
    25: "Readings are taken every thirty minutes.",
    26: "The device loses power at night, so we could not collect two full days of data on the Pi.",
    27: "Temperature and relative humidity come from the UCI public dataset.",
    28: "The soil moisture series is a generated gradual drying curve.",
    29: "The report states this source honestly.",
    30: "First, missing values are filled by the time sequence.",
    31: "A middle-value filter and a moving average remove noise. Then every series is scaled between zero and one.",
    32: "The analysis shows the mean, standard deviation, minimum, median and maximum. The time series, scaled series and scatter plot show the data and the link between the two signals.",
    33: "The two models predict temperature for the next twelve hours, which is twenty-four half-hour steps.",
    34: "The basic model is a Ridge regression.",
    35: "It takes the last twenty-four samples and gives the next twenty-four steps.",
    36: "The LSTM has one hidden layer of sixteen units and one output layer.",
    37: "The earlier portion of the series trains the models, and the later portion tests them.",
    38: "The data is not shuffled, so the time order stays unchanged.",
    39: "Performance is measured with MAE, RMSE and R squared.",
    40: "The regression baseline reaches MAE 0.967, RMSE 1.426 and R2 0.299.",
    41: "The LSTM reaches MAE 1.022, RMSE 1.273 and R2 0.441.",
    42: "The LSTM has a higher R2 and a lower RMSE, so it follows the regular temperature changes better.",
    43: "The regression stays simple and fast.",
    44: "Some limits still remain.",
    45: "The sensor was shared with another student,",
    46: "so the test time was fixed and short.",
    47: "Without an ADC, the sensor cannot read exact moisture values.",
    48: "The series is short,",
    49: "and the small LSTM may fit the training data too closely.",
    50: "Future work can collect analog data over several days,",
    51: "add weather features, tune the model settings,",
    52: "and add an automatic watering device.",
    53: "All source code, processed data, figures and the final report are stored in the repository ProjectSem3_2025.",
    54: "The commit history is listed in Appendix A of the report. Every change can be traced back to a commit.",
    55: "The final report covers the agile process, the hardware, the data and preprocessing, the two models, the results, the repository screenshots and this video link.",
    56: "Thank you for watching.",
}


def load_audio(path: Path) -> np.ndarray:
    r = subprocess.run(
        [str(FFMPEG), "-i", str(path), "-ar", "16000", "-ac", "1",
         "-f", "s16le", "-"],
        capture_output=True,
    )
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def probe_dur(path: Path) -> float:
    r = subprocess.run(
        [str(FFPROBE), "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


def srt_time(t: float) -> str:
    ms = round(t * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def split_line(text: str, width: int = 48) -> str:
    words = text.split()
    if len(text) <= width:
        return text
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return "\n".join(lines[:3])


def main():
    seg_files = sorted(BUILD.glob("final_seg??.mp4"))
    offsets = []
    acc = 0.0
    for f in seg_files:
        offsets.append(acc)
        acc += probe_dur(f)

    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
    entries = []
    index = 1

    for i, seg in enumerate(SEGMENTS):
        audio = AUDIO / seg["audio"]
        samples = load_audio(audio)
        segments, _ = model.transcribe(
            samples, language="en", word_timestamps=True, vad_filter=True,
        )
        offset = offsets[i]
        for part in segments:
            text = REWRITE.get(index, part.text.strip())
            if not text:
                continue
            start = offset + part.start
            end = offset + part.end
            entries.append((index, start, end, split_line(text)))
            index += 1

    lines = []
    for idx, start, end, text in entries:
        lines.append(str(idx))
        lines.append(f"{srt_time(start)} --> {srt_time(end)}")
        lines.append(text)
        lines.append("")
    SRT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {len(entries)} subtitles to {SRT}")


if __name__ == "__main__":
    sys.exit(main())
