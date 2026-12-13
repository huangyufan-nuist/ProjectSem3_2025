# 项目状态快照（内部记录，不提交给老师）

最后更新 2026-12-13。

## 基本信息

- 项目名 Raspberry Pi Plant Moisture Sensor Prediction。
- 学生 黄宇帆（Huang Yufan），NUIST ID 与 SETU ID 均为 20119455，学校邮箱 202583890010@nuist.edu.cn，封面 Email 填这个。
- GitHub 账号 huangyufan-nuist（绑学校账号，弃用旧号 huang-723）。远程仓库 https://github.com/huangyufan-nuist/ProjectSem3_2025 ，Public，已推送 main，6 个提交，最新 c0a877e。全部提交作者与提交者已统一为 Huang Yufan / 202583890010@nuist.edu.cn。本机 git 走系统代理 127.0.0.1:7892（仓库级 http.proxy/https.proxy），旧 huang-723 凭据已从凭据管理器清除，gh CLI 未安装。仓库主页截图已覆盖 docs/figures/fig_repo_placeholder.png。

## 已完成

- 通读 Project Assignment、Tech Report Structure、Cover Page、Agile 课件、Lab、Quiz。
- 仓库骨架与全部 Python 管线就绪，模拟数据跑通。
- Excel 燃尽簿含 Product Backlog 12 条用户故事、Sprint Backlog、燃尽表和折线图。
- 英文报告 report.docx 与 report.pdf 初稿生成，30 页，附录 B 收录全部源码。
- 当前模拟数据指标 Linear Regression MAE 0.452，RMSE 0.571，R2 0.995。LSTM MAE 0.656，RMSE 0.803，R2 0.990。换数据源后必须重跑。
- Raspberry Pi OS 64-bit 已写入 microSD，主机名 piplant，用户名 hyfgg，已配 WiFi 与 SSH。

## 当前步骤

系统已进桌面并联网，键鼠可用，gpiozero 已确认可用。FC-28 三根线已接好，用户复核线序无误。VCC Pin1 3.3V，GND Pin6，DO GPIO17 Pin11，AO 悬空。实物线色与建议不同，以针脚位置和板上丝印为准。
单次电平测试已通过：干燥悬空 DO 为 False（0），手捏沾水 DO 为 True（1），干湿翻转正常，电位器阈值合适，无需再调。蜂鸣器、按钮、风扇、超声波、按钮模块均未接。用户已拍两段干湿对比视频，留作后续演示素材。
盆栽已就位，一盆多肉，探针插入盆土。两张对比帧：干态绿灯微弱，浇水后绿灯明显亮起，泥土中触发正常。这两张适合剪进演示视频。用户决定不补整机全貌照，保留排针特写图（黑 GND 白线 3.3V 黄线 DO），后续在图上标注针脚对应关系；能跑通即视为接线正确。盆栽仅用于摆拍，拍完已放回。
素材目录：C:\Users\hyfgg\Desktop\学期大作业\图片视频素材，内含两段对比视频和六张实拍图。干燥状态.mp4 已改名，另一段湿态视频原名待改。

## 硬件与接线

- 树莓派 5 2GB，7 寸 HDMI 屏，AOC KM160 有线键鼠。
- FC-28 土壤湿度模块，LM393，引脚 VCC GND DO AO。没有 ADC 模数转换模块，也没有环境温湿度硬件，这两点已定案。
- 接线 BCM：VCC Pin1 3.3V，GND Pin6，DO GPIO17 Pin11。蜂鸣器 GPIO27 Pin13 低电平触发。按钮 GPIO22 Pin15。
- 两线红黑风扇，板上是 4 针 JST-SH FAN 座，接触不匹配，暂不接。

## 数据源定案

- 夜间断电，无法连续两天真实采集，树莓派端只做通电演示和拍实物照，不跑长期采集。
- 温度和相对湿度取 UCI Appliances Energy Prediction 公开数据集，T1 映射 temperature_c，RH_1 映射 humidity_pct。
- 土壤湿度连续值由脚本生成一条逐步干燥的曲线，对应 soil_moisture_pct。
- 合规边界：报告必须如实写明温度湿度来自 public dataset，土壤湿度为 generated 或 simulated 数据，不能写成树莓派实物采集。作业 note 本身允许 simulate sensor data，但来源标注必须真实。

## 模型定案（2026-12-13）

混合数据已落地。UCI CSV 缓存在 data/raw/energydata_complete.csv，脚本优先读本地。672 行 14 天 30 分钟。
最终建模目标定为 temperature_c。湿度和土壤湿度保留为输入特征。
- Linear Regression Ridge alpha 1.0：MAE 0.967，RMSE 1.426，R2 0.299。
- LSTM 16 单元：MAE 1.022，RMSE 1.273，R2 0.441。
- 诊断记录：湿度目标受训练到测试水平漂移影响 R2 为负，测试窗湿度 std 仅 1.39，朴素末值基线 R2 也为负。温度日周期强，结果可用。
- 报告 4.4 至 4.7 已改为温度预报措辞，指标表与图已刷新，正文无中文。

## 待办顺序

1. 上电读 GPIO17 单次电平，已通过，干 False 湿 True。
2. 盆栽拍照与素材归档，已完成。素材目录 C:\Users\hyfgg\Desktop\学期大作业\图片视频素材，两段对比视频加六张实拍图。用户决定不补整机全貌照，保留排针特写图，后续在图上标注针脚对应关系。
3. GitHub 建远程仓库，push，截图替换 fig_repo_placeholder.png。已完成。
4. 接线图已完成。全英文原理图由 scripts/build_wiring_figure.py 生成，覆盖 fig_wiring_placeholder.png，三线对应 Pin1 3.3V/VCC、Pin6 GND/GND、Pin11 GPIO17/DO，AO 不接。
5. 填封面 Name、Email、GitHub URL、视频 URL、日期。Name=Huang Yufan，NUIST/SETU ID=20119455，Email=202583890010@nuist.edu.cn，GitHub URL=https://github.com/huangyufan-nuist/ProjectSem3_2025，以上已填。Demo Video URL 待 B 站链接回填，日期待补。
6. 录 10 分钟以内演示视频传 Bilibili，链接回填封面。素材与分镜清单见 docs/video_materials.md。待补录屏：Excel 翻页、代码目录与脚本、CSV 前几行、GitHub 滚动、报告封面目录。两段对比视频已改名 干燥状态.mp4 / 湿润状态.mp4。
   ffmpeg 9.1 已由 winget 安装，路径 C:\Users\hyfgg\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin。编排脚本 scripts/build_demo_video.py 生成无配音粗剪 图片视频素材\ProjectSem3_2025_Demo_silent.mp4，1920x1080，30fps，无音轨。scripts/build_still_frames.py 自动渲染四张替代素材图到 docs/figures/stills：Product Backlog、Sprint Backlog、CSV 表头、代码目录树，已接入第 2、4、6 段。标题卡为深蓝黑渐变，右上青色光晕圆环，右下大号章节水印数字，顶部青色小标签加短横条，白色粗体标题加浅灰副标题，底部左右项目名与仓库名。独立英文旁白稿 docs/voiceover_script.md，十段对齐画面。第 8 挑战、第 10 结尾仍是标题卡占位，待报告挑战页和封面目录截图后替换。
   旁白音频已录好，目录 C:\Users\hyfgg\Desktop\学期大作业\音频素材，十段 m4a，文件名与十段标题对应。ffprobe 时长：1 Opening 33.60s，2 Agile 45.63s，3 Hardware 56.64s，4 Data 27.05s，5 Preprocess 34.35s，6 Models 41.37s，7 Evaluation 49.92s，8 Challenges 38.21s，9 Repository 23.27s，10 Closing 20.03s。
   正式成片 图片视频素材\ProjectSem3_2025_Demo_final.mp4（无字幕），脚本 scripts/build_final_video.py，h264 + aac 192k 44.1k 双声道，1920x1080 30fps，总时长 6 分 16 秒。每段画面时长盖住对应音频加 0.6s 尾垫，标题卡固定 3.5s，单标题段承担整段时长，其余静态图平分剩余预算。音量 mean -23.3dB，max -2.7dB，无静音无削波。
   字幕成片 图片视频素材\ProjectSem3_2025_Demo_final_sub.mp4，脚本 scripts/build_subtitles.py。faster-whisper small，CPU int8，ffmpeg 转 16k 单声道 PCM 读 numpy 绕开 PyAV 解码不兼容。识别 56 条 segment，时间戳按段偏移对齐，文本用旁白稿 REWRITE 字典覆盖 ASR 错误。SRT 在 docs/video_build/subtitles.srt（gitignore），烧录为白字黑边底部居中。第 8 挑战、第 10 结尾已用报告截图替换：still_challenges.png 裁自 PDF 4.7 小节，still_report_cover.png 封面，still_report_contents.png 目录，生成脚本 scripts/build_report_shots.py。
   待办：传 B 站后把视频 URL 回填封面并重生成报告；封面日期 "/ /2025" 溢出到第二页形成近空白页，最终核对阶段修；Appendix A 贴 git log --oneline。
   代码审查修复（DeepSeek harness 核对属实）：collect_sensor.py 的 --dry-level 默认由 1 改为 0，注释标明 state 0 dry 1 wet；prepare_dataset.py load_local 把 soil_digital 二值映射为 20/80 的 soil_moisture_pct，button_pressed 丢弃，温湿度仍留 NaN；requirements.txt 加电脑侧与 Pi 侧分区注释，Pi 只装 gpiozero 不装 tensorflow。最终建模仍走 mixed，local 仅保留入口。上一轮 src 与 requirements 改动已提交 bb06261 并 push main。
7. 最后一次提交后执行 git log --oneline，贴进 Appendix A。
8. 重新生成 docx 与 PDF，核对目录、图表、无中文、指标一致，数据源措辞如实。

## 报告待修正（最终核对阶段）

- 3.3 接线表列了 Buzzer GPIO27 Pin13、Button GPIO22 Pin15，实际蜂鸣器和按钮都未接，需删这两行，只保留传感器三线。
- 3.1 概述把 buzzer、button、LED 列为配套器材的措辞需核对，未接的不能写成已连接。
- docs/video_script.md 仍有湿度目标和旧模型措辞，录视频前按 temperature_c 目标与现有指标对齐。
- wiring_guide.png、pin_diagram.png 含中文，仅作中文上手指南用，不进报告；报告图统一用英文图。

## 待向老师确认

- Lab.docx 与 Quiz.docx 是否随报告提交。

## 关键路径

- 仓库根目录 C:\Users\hyfgg\Desktop\学期大作业\ProjectSem3_2025
- 报告 docs\report.pdf 与 report.docx
- 燃尽簿 docs\burndown.xlsx
- 内部说明 docs\guide_zh.md，docs\checklist.md，docs\video_script.md
- 管线命令见 scripts\run_pipeline.ps1
