# Demo Video Script and Bilibili Upload Guide

> 注意：本文件是早期录屏规划稿，最终旁白以 `docs/voiceover_script.md` 和已上传的 B 站视频为准。若两者措辞冲突，以 voiceover_script.md 为准。

视频总长控制在 10 分钟以内。老师是外教，建议旁白用英文，配英文字幕。画面可以直接录屏加实物拍摄。脚本时间是建议值，按实际讲解速度调整。

## 一、分镜脚本

### 0:00 到 0:40 Opening

画面展示仓库首页和树莓派实物。

旁白要点。This project uses a Raspberry Pi with a soil moisture sensor to collect environmental data, and builds linear regression and LSTM models to forecast temperature trends. The project was managed with a single two-week Scrum sprint.

### 0:40 到 1:40 Agile Process

画面切到 docs/burndown.xlsx，依次展示 Product Backlog，Sprint Backlog，燃尽表和燃尽图。

旁白要点。The product backlog lists 12 user stories in the As a, I want, So that format. The sprint backlog records estimated and actual hours per task. The burndown chart compares estimated remaining hours with actual remaining hours across ten working days. Excel was used for project management, and Git with GitHub was used for version control.

### 1:40 到 3:00 Hardware and Wiring

画面拍树莓派，传感器，探针插入盆栽，面包板接线特写。

旁白要点。The hardware is a Raspberry Pi 5 and an FC-28 soil moisture sensor with jumper wires and a breadboard. The sensor VCC connects to 3.3V, GND to GND, and the digital output to GPIO17. The buzzer and button are code-only pins and were not wired in this demo. The FC-28 digital output is used because no ADC module was available.

### 3:00 到 4:20 Data Collection

画面展示 data/raw 目录里的 CSV 文件和前几行。

旁白要点。Data was sampled every 30 minutes. The collection script logs timestamp and digital soil state to a CSV file. The final run uses mixed data. Temperature and humidity come from the UCI public dataset, and soil moisture is a generated drying curve. The actual data source is stated in the report.

### 4:20 到 5:40 Preprocessing and Analysis

画面切到 preprocess.py 和 analyze.py，展示 clean.csv，normalized.csv，描述统计表和时序图。

旁白要点。Missing values are filled by time interpolation. Median filtering and moving average remove noise. Min-max scaling maps each series to the 0 to 1 range. Descriptive statistics include mean, standard deviation, minimum, median and maximum. The time series plot shows temperature and humidity over time, and the scatter plot shows their correlation.

### 5:40 到 7:20 Models

画面依次展示 model_regression.py，model_lstm.py，两张预测图和对比图。

旁白要点。The baseline is a direct multi-output linear regression model. It takes the last 24 samples and outputs the next 24 steps, which is a 12 hour forecast at 30 minute intervals. The LSTM has one 16 unit layer and one dense output layer. Both models are trained on the earlier portion and tested on the later portion, without shuffling.

### 7:20 到 8:20 Evaluation

画面展示 model_metrics.csv 和 Figure 4.7 对比图。

旁白要点。Metrics are MAE, RMSE and R2. The regression has a slightly lower MAE, while the LSTM has a lower RMSE and a higher R2. The LSTM keeps the ability to capture recurrent periodic patterns, and its advantage should become clearer on a longer and more variable real dataset.

### 8:20 到 9:10 Challenges and Improvements

画面回到报告 Challenges 小节。

旁白要点。The sensor was shared with another student, so fixed hardware testing time was limited. No ADC was available, so analog moisture values could not be read directly. The current series is short and a small LSTM can overfit. Future work could collect analog values over several days, add outdoor weather features, tune hyperparameters and connect an automatic watering actuator.

### 9:10 到 9:40 Repository and Commit History

画面展示 GitHub 仓库目录和 git log --oneline 输出。

旁白要点。All source code, processed data, figures and the report are stored in the GitHub repository ProjectSem3_2025. The commit history is listed in Appendix A of the report.

### 9:40 到 10:00 Closing

画面展示报告 PDF 封面和目录。

旁白要点。This ends the demo. The final report includes the Agile process, implementation details, model results, screenshots, source code and the video link.

## 二、录屏准备

1. 关闭无关通知和微信弹窗。
2. 浏览器只留 GitHub 页面，代码编辑器只留项目目录。
3. 字体调到清晰可读，图表放大到坐标轴和图例能看清。
4. 实物拍摄光线充足，接线标签拍清楚。
5. 先完整跑一遍管线，确认图表和指标文件都在。
6. 录音用安静环境，语速放慢，每条停顿 1 到 2 秒。

## 三、Bilibili 上传步骤

1. 视频先导出为 MP4，文件名建议 ProjectSem3_2025_Demo_Name。
2. 登录 Bilibili 网页版，点击投稿视频。
3. 上传 MP4。标题写 Project Semester 3 Demo, Raspberry Pi Moisture Prediction。
4. 简介里写课程名，姓名，学号，仓库链接。
5. 分区选科技或计算机技术。
6. 封面选报告里的硬件或对比图。
7. 提交后等转码完成，打开视频设置为公开或仅登录可见。老师能访问即可。
8. 复制浏览器地址栏的完整视频 URL，填进报告封面 Demo Video URL 一栏，正文 Appendix 附近再贴一次。
9. 视频链接必须在提交 PDF 之前确定。如果先导出 PDF 再改链接，需要重新跑 convert_pdf.ps1。

## 四、注意事项

视频不要出现未打码的个人隐私信息。代码里的邮箱和路径可以保留在仓库，但视频画面里避免露出无关账号。报告封面的 GitHub URL 和视频 URL 必须和实际仓库一致。
