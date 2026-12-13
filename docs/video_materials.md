# Demo Video Material and Recording Checklist

成片要求：10 分钟以内，英文旁白配英文字幕，导出 MP4 后传 Bilibili。本清单中文说明，旁白用英文。

## 1. Existing materials already on disk

本地素材目录：`C:\Users\hyfgg\Desktop\学期大作业\图片视频素材`

| File | Content | Used in segment |
| --- | --- | --- |
| 微信图片_20261213132513_40_14.jpg | Pi, FC-28 board and probe full view | 3 Hardware |
| 微信图片_20261213150825_44_14.jpg | GPIO header close-up, three jumper wires | 3 Hardware |
| 微信图片_20261213144204_41_14.jpg | Terminal readout, False then True | 3 Hardware test |
| 微信图片_20261213150047_42_14.jpg | Dry pot, weak green LED | 3 Dry versus wet |
| 微信图片_20261213150048_43_14.jpg | Watering probe, green LED on | 3 Dry versus wet |
| 干燥状态.mp4 | Dry state clip | 3 Dry versus wet |
| 231cde18a725c3e8d43a761f90d88d65.mp4 | Wet state clip, rename to 湿润状态.mp4 | 3 Dry versus wet |

仓库图表目录：`docs\figures`

| File | Content | Used in segment |
| --- | --- | --- |
| fig_repo_placeholder.png | GitHub repository home page | 9 Repository |
| fig_wiring_placeholder.png | English wiring diagram | 3 Hardware |
| fig_burndown.png | Burndown chart | 2 Agile |
| fig_timeseries.png | Temperature and humidity over time | 5 Analysis |
| fig_normalized.png | Normalized series | 5 Analysis |
| fig_scatter.png | Temperature versus humidity | 5 Analysis |
| fig_regression.png | Linear regression forecast | 6 Models |
| fig_lstm_loss.png | LSTM training curve | 6 Models |
| fig_lstm.png | LSTM forecast | 6 Models |
| fig_model_comparison.png | Model comparison | 7 Evaluation |

## 2. Screen recordings you still need to capture

Record these on the Pi or the laptop that holds the repository. Keep each clip short, 10 to 30 seconds.

1. Open `docs\burndown.xlsx`. Flip through Product Backlog, Sprint Backlog, the burndown table and the burndown chart.
2. Open the code editor on the `src` folder. Show the file list, then open `prepare_dataset.py`, `preprocess.py`, `analyze.py`, `model_regression.py`, `model_lstm.py` and `evaluate.py` one by one.
3. Open `data\raw\sensor_data.csv` or `data\processed\clean.csv`, show the first rows.
4. Scroll through the GitHub repository page, show folders and the commit list.
5. Open the final report PDF, show the cover page and table of contents for the closing shot.

The terminal False/True shot already exists, so you do not need to re-record the sensor reading test.

## 3. Segment order and visuals

| Time | Segment | Visual | English narration point |
| --- | --- | --- | --- |
| 0:00-0:40 | Opening | Repository screenshot and Pi full view | Raspberry Pi with soil moisture sensor, regression and LSTM forecast temperature trends, managed in one two-week Scrum sprint. |
| 0:40-1:40 | Agile | Burndown Excel clips, then fig_burndown.png | 12 user stories in As a I want So that format, sprint backlog with estimated and actual hours, burndown compares estimated and actual remaining hours. Excel for management, Git and GitHub for version control. |
| 1:40-3:00 | Hardware | Full view, header close-up, wiring diagram, dry and wet clips | Raspberry Pi 5, FC-28 probe in a potted plant. Sensor VCC to Pin 1 3.3 V, GND to Pin 6, DO to GPIO17 Pin 11. AO left unconnected because no ADC module was available. Digital level read dry False and wet True. |
| 3:00-4:20 | Data collection | CSV first rows clip | Sampled every 30 minutes. Device loses power at night, so two day continuous field collection was not feasible. Temperature and humidity come from the UCI public dataset, soil moisture series is a generated drying curve. Source is stated honestly in the report. |
| 4:20-5:40 | Preprocessing and analysis | Code clips, fig_timeseries.png, fig_normalized.png, fig_scatter.png | Time interpolation fills missing values, median and moving average remove noise, min-max scaling maps series to 0 to 1. Statistics are mean, standard deviation, minimum, median and maximum. |
| 5:40-7:20 | Models | Code clips, fig_regression.png, fig_lstm_loss.png, fig_lstm.png | Baseline direct multi-output linear regression takes the last 24 samples and outputs the next 24 steps, a 12 hour forecast. LSTM has one 16 unit layer and a dense output layer. Earlier portion trains, later portion tests, no shuffling. |
| 7:20-8:20 | Evaluation | fig_model_comparison.png and metrics table | Metrics are MAE, RMSE and R2. Regression MAE 0.967, RMSE 1.426, R2 0.299. LSTM MAE 1.022, RMSE 1.273, R2 0.441. LSTM keeps the ability to capture periodic patterns. |
| 8:20-9:10 | Challenges | Report challenges page | Sensor shared with another student, fixed test time limited. No ADC, analog moisture not read directly. Short series, small LSTM may overfit. Future work: multi day analog collection, weather features, hyperparameter tuning, automatic watering actuator. |
| 9:10-9:40 | Repository | GitHub page scroll and commit list | All code, processed data, figures and report are in repository ProjectSem3_2025. Commit history is listed in Appendix A. |
| 9:40-10:00 | Closing | Report PDF cover and contents | Final report covers Agile process, implementation, model results, screenshots, source code and the video link. |

## 4. How to record the voice-over

The current machine has no ffmpeg and the cloud video tools do not assemble a multi clip timeline, so a no narration rough cut cannot be rendered here. Use Jianying or another desktop editor instead.

1. Import all clips and figures in the order in section 3.
2. Set each static figure to stay long enough for its narration point.
3. Record the English narration segment by segment in a quiet room, speak slowly, pause 1 to 2 seconds between points.
4. Add English subtitles matching the narration.
5. Export MP4, then upload to Bilibili. Put the full video URL on the report cover.

Do not show unrelated account names, private paths or personal information in the video.
