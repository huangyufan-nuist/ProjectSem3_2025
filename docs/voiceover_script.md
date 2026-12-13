# English Voice-over Script

Target: one MP4 under ten minutes, English voice-over with English subtitles.
This script aligns with the rough cut in `docs/video_materials.md`.
Read each segment slowly. Pause one to two seconds between points.

## 1. Opening (0:00-0:35)

Visual: repository screenshot, Raspberry Pi full view.

Hello, I'm Huang Yufan, a student of IoT. This project uses a Raspberry Pi to read temperature, humidity and soil moisture from a plant. It then predicts temperature for the next twelve hours. We compare a simple regression model with a small LSTM model. The project runs in one two-week Scrum sprint. All code is stored on GitHub.

## 2. Agile Process (0:35-1:30)

Visual: Product Backlog table, Sprint Backlog table, burndown chart.

The project follows a single Scrum sprint. The product backlog lists twelve user stories. Each story follows the As a, I want, So that format. The sprint backlog picks these stories and breaks them into tasks. Each task has estimated and actual hours. The burndown chart shows how many hours remain, and compares the plan with the real progress. Excel keeps the backlog and burndown. Git and GitHub save every version of the code.

## 3. Hardware and Wiring (1:30-2:45)

Visual: Pi full view, GPIO header close-up, English wiring diagram, terminal False then True, dry clip and dry photo, wet clip and wet photo.

The hardware uses a Raspberry Pi 5 and an FC-28 soil moisture probe. The sensor VCC connects to Pin 1 at 3.3 volts. GND connects to Pin 6. The digital output DO connects to GPIO 17 at Pin 11. The AO pin is not used. We do not have an ADC module, so the sensor only reports a dry or wet level. In the terminal test, the dry probe reads False, and the wet probe reads True. The first clip shows the dry pot with a weak green LED. After watering, the second clip shows the green LED turn on clearly.

## 4. Data Collection (2:45-3:25)

Visual: cleaned CSV first rows.

Readings are taken every thirty minutes. The device loses power at night, so we could not collect two full days of data on the Pi. Temperature and relative humidity come from the UCI public dataset. The soil moisture series is a generated drying curve. The report states this source honestly.

## 5. Preprocessing and Analysis (3:25-4:20)

Visual: time series plot, normalized series plot, temperature to humidity scatter plot.

First, missing values are filled by the time sequence. A middle-value filter and a moving average remove noise. Then every series is scaled between zero and one. The analysis shows the mean, standard deviation, minimum, median and maximum. The time series, scaled series and scatter plot show the data and the link between the two signals.

## 6. Models (4:20-5:30)

Visual: code file tree, regression forecast, LSTM training loss, LSTM forecast.

The two models predict temperature for the next twelve hours, which is twenty-four steps of half an hour. The basic model is a Ridge regression. It takes the last twenty-four samples and gives the next twenty-four steps. The LSTM has one hidden layer of sixteen units and one output layer. The earlier part of the series trains the models, and the later part tests them. The data is not shuffled, so the time order stays unchanged.

## 7. Evaluation (5:30-6:15)

Visual: model comparison plot and metrics.

Performance is measured with MAE, RMSE and R squared. The regression model reaches MAE 0.967, RMSE 1.426 and R2 0.299. The LSTM reaches MAE 1.022, RMSE 1.273 and R2 0.441. The LSTM has a higher R2 and a lower RMSE, so it follows the regular temperature changes better. The regression model stays simple and fast.

## 8. Challenges and Improvements (6:15-7:00)

Visual: report challenges section.

Some limits still remain. The sensor was shared with another student, so the test time was fixed and short. Without an ADC, the sensor cannot read exact moisture values. The series is short, and the small LSTM may fit the training data too closely. Future work can collect analog data over several days, add weather features, tune the model settings and add an automatic watering device.

## 9. Repository and Commit History (7:00-7:30)

Visual: GitHub repository page.

All source code, processed data, figures and the final report are stored in the GitHub repository ProjectSem3_2025. The commit history is listed in Appendix A of the report. Every change can be traced back to a commit.

## 10. Closing (7:30-8:00)

Visual: report cover and table of contents.

The final report covers the agile process, the hardware, the data and preprocessing, the two models, the results, the repository screenshots and this video link. Thank you for watching.
