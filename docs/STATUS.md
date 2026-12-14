# 项目状态快照（内部记录，不提交给老师）

最后更新 2026-12-14。

## 基本信息

- 项目名 Raspberry Pi Plant Moisture Sensor Prediction。
- 学生 黄宇帆（Huang Yufan），NUIST ID 202583890010，SETU ID 20119455，学校邮箱 202583890010@nuist.edu.cn，封面 Email 填这个。
- GitHub 账号 huangyufan-nuist（绑学校账号，弃用旧号 huang-723）。远程仓库 https://github.com/huangyufan-nuist/ProjectSem3_2025 ，Public，已推送 main，提交历史见报告 Appendix A。全部提交作者与提交者已统一为 Huang Yufan / 202583890010@nuist.edu.cn。本机 git 走系统代理 127.0.0.1:7892（仓库级 http.proxy/https.proxy），旧 huang-723 凭据已从凭据管理器清除，gh CLI 未安装。仓库主页截图在 docs/figures/fig_repo.png。
- B 站演示视频 https://www.bilibili.com/video/BV1dmCCz3EY9/ ，已上线，链接回填报告封面 Demo Video URL。
- 封面 Project Period: 07 Dec 2026 to 18 Dec 2026，封面日期 18 / 12 / 2026。燃尽簿排十个工作日 07 至 18 Dec，周末不排期。

## 已完成

- 通读 Project Assignment、Tech Report Structure、Cover Page、Agile 课件、Lab、Quiz。
- 仓库骨架与全部 Python 管线就绪，最终跑 mixed 数据。
- Excel 燃尽簿含 Product Backlog 12 条用户故事、Sprint Backlog、燃尽表和折线图。
- 英文报告 report.docx 与 report.pdf 生成，附录 B 收录全部源码，Appendix A 自动读取 git log --oneline。
- 最终指标 Persistence MAE 0.910，RMSE 1.277，R2 0.438。Ridge MAE 0.967，RMSE 1.426，R2 0.299。LSTM MAE 1.022，RMSE 1.273，R2 0.441。
- Raspberry Pi OS 64-bit 已写入 microSD，主机名 piplant，用户名 hyfgg，已配 WiFi 与 SSH。

## 当前步骤

系统已进桌面并联网，键鼠可用，gpiozero 已确认可用。FC-28 三根线已接好，用户复核线序无误。VCC Pin1 3.3V，GND Pin6，DO GPIO17 Pin11，AO 悬空。实物线色与建议不同，以针脚位置和板上丝印为准。
单次电平测试已通过：干燥悬空 DO 为 False（0），手捏沾水 DO 为 True（1），干湿翻转正常，电位器阈值合适，无需再调。蜂鸣器、按钮、风扇、超声波、按钮模块均未接。用户已拍两段干湿对比视频，留作后续演示素材。
盆栽已就位，一盆多肉，探针插入盆土。两张对比帧：干态绿灯微弱，浇水后绿灯明显亮起，泥土中触发正常。这两张适合剪进演示视频。用户决定不补整机全貌照，保留排针特写图（黑 GND 白线 3.3V 黄线 DO），后续在图上标注针脚对应关系；能跑通即视为接线正确。盆栽仅用于摆拍，拍完已放回。
素材目录：C:\Users\hyfgg\Desktop\学期大作业\图片视频素材，内含两段对比视频 干燥状态.mp4 / 湿润状态.mp4 和六张实拍图。

## 硬件与接线

- 树莓派 5 2GB，7 寸 HDMI 屏，AOC KM160 有线键鼠。
- FC-28 土壤湿度模块，LM393，引脚 VCC GND DO AO。没有 ADC 模数转换模块，也没有环境温湿度硬件，这两点已定案。
- 接线 BCM：实物只接 VCC Pin1 3.3V，GND Pin6，DO GPIO17 Pin11。蜂鸣器 GPIO27 Pin13、按钮 GPIO22 Pin15 只是代码预留引脚，实物未接。
- 两线红黑风扇，板上是 4 针 JST-SH FAN 座，接触不匹配，暂不接。

## 数据源定案

- 夜间断电，无法连续两天真实采集，树莓派端只做通电演示和拍实物照，不跑长期采集。
- 温度和相对湿度取 UCI Appliances Energy Prediction 公开数据集，T1 映射 temperature_c，RH_1 映射 humidity_pct。
- 土壤湿度连续值由脚本生成一条逐步干燥的曲线，对应 soil_moisture_pct。
- 合规边界：报告必须如实写明温度湿度来自 public dataset，土壤湿度为 generated 或 simulated 数据，不能写成树莓派实物采集。作业 note 本身允许 simulate sensor data，但来源标注必须真实。

## 模型定案（2026-12-13）

混合数据已落地。UCI CSV 缓存在 data/raw/energydata_complete.csv，脚本优先读本地。672 行 14 天 30 分钟。
最终建模目标定为 temperature_c。湿度和土壤湿度保留为输入特征。
- Ridge Regression（L2，alpha 1.0）：MAE 0.967，RMSE 1.426，R2 0.299。
- LSTM 16 单元：MAE 1.022，RMSE 1.273，R2 0.441。
- 诊断记录：湿度目标受训练到测试水平漂移影响 R2 为负，测试窗湿度 std 仅 1.39，朴素末值基线 R2 也为负。温度日周期强，结果可用。
- 报告 4.4 至 4.7 已改为温度预报措辞，指标表与图已刷新，正文无中文。

## 最终状态（2026-12-13）

- 上电单次电平测试通过，干 False 湿 True。素材归档完成，两段对比视频加六张实拍图。
- 远程仓库已建并推送 main，仓库主页截图 fig_repo.png。
- 全英文接线图 build_wiring_figure.py 生成，三线 Pin1 3.3V/VCC、Pin6 GND/GND、Pin11 GPIO17/DO，AO 不接。
- 封面字段已填：Name Huang Yufan，NUIST ID 202583890010，SETU ID 20119455，Email 202583890010@nuist.edu.cn，GitHub URL，Demo Video URL，Project Period 07 Dec 2026 to 18 Dec 2026，日期 18 / 12 / 2026。
- 演示视频已传 B 站，成片 图片视频素材\ProjectSem3_2025_Demo_final_sub.mp4，6 分 16 秒，1920x1080，h264 + aac，英文旁白配英文字幕。无字幕版 ProjectSem3_2025_Demo_final.mp4。
- 视频编排 scripts/build_final_video.py，字幕 scripts/build_subtitles.py（faster-whisper small，CPU int8，SRT 在 docs/video_build，gitignore），报告截图 scripts/build_report_shots.py，静态表图 scripts/build_still_frames.py。
- Appendix A 由 build_report.py 自动读取 git log --oneline 写入。
- 代码审查修复：collect_sensor.py --dry-level 默认 0（state 0 dry 1 wet）；prepare_dataset.py load_local 把 soil_digital 映射 20/80，button_pressed 丢弃；依赖拆 requirements.txt 电脑侧与 requirements-pi.txt 树莓派侧，Pi 侧只装 gpiozero。最终建模走 mixed，local 仅保留入口。
- 中文内部图 desk_labeled.jpg、pin_diagram.png、wiring_guide.png、pinout_marked.jpg 不进报告，已移出 git 跟踪并加入 .gitignore。

## 仍待确认

- 封面标题沿用模板原文 Humidity Trend Modeling and Prediction，正文预测目标为 temperature_c，提交前可再与老师题目核对。

## 已完成的课堂练习

- Lab.docx 与 Quiz.docx 已确认随报告一起交，填入姓名学号并按课件补了英文参考答案，存 docs/ 目录，生成脚本 scripts/build_assignments.py。

## 关键路径

- 仓库根目录 C:\Users\hyfgg\Desktop\学期大作业\ProjectSem3_2025
- 报告 docs\report.pdf 与 report.docx
- 燃尽簿 docs\burndown.xlsx
- 内部说明 docs\guide_zh.md，docs\checklist.md，docs\video_script.md
- 管线命令见 scripts\run_pipeline.ps1

## 二轮核查修订（2026-12-13）

- 燃尽簿改为十个工作日 07 至 18 Dec，剔除周末；Actual hours 标注为复盘估算值，Actual Remaining 由任务复盘工时累计推导，与图同源；Story 与任务估算合计对齐为 42；Estimated 理想线 Day10 归 0。
- evaluate.py 新增 persistence 朴素基线，模型输出键 ridge_regression / persistence / lstm。复算：persistence MAE 0.910 RMSE 1.277 R2 0.438，ridge 0.967 1.426 0.299，lstm 1.022 1.273 0.441。报告结论收紧为 LSTM 仅在 RMSE/R2 微弱接近基线，Ridge 低于基线，现有数据不足以证明学到日周期。
- 报告补五张实物照片（板照、接线全景、终端干湿电平、干态盆栽、湿态浇水），编号 Figure 3.1 至 3.6。
- 模型正名 Ridge Regression（L2，alpha 1.0）；预测目标统一为 temperature_c，湿度与土壤湿度仅作输入特征；用户故事补全 As a / I want / so that 句式。
- 依赖拆 requirements.txt 电脑侧与 requirements-pi.txt 树莓派侧；电脑侧不按系统排除 Linux，Pi 侧只装 gpiozero；补 pymupdf、faster-whisper、Pillow、python-docx。
- PDF 页码只由 scripts/add_pdf_page_numbers.py 用 PyMuPDF 静态绘制，Word 页脚域已移除，封面不编号；convert_pdf.ps1 更新目录域后回写 docx。
- 保留不改：演示视频不重录不改字幕；封面标题沿用模板原题；仓库名保留 ProjectSem3_2025；土壤湿度连续值为脚本生成曲线，温湿度取自 UCI 公开数据集，报告已如实标注。

## 三轮核查修订（2026-12-13）

- 页码去重：移除转换脚本与报告生成器里的 Word PAGE 域，避免与 PyMuPDF 静态页码重叠；封面无编号，2 至 39 页各一个。
- 表 1.2 表头加 Actual Hours (retrospective estimate)，1.3 补 finalization 复核估算说明；actual 工时在 US-03/08 减 1、US-04/09 加 1，合计仍 42。
- UCI 题录分开引用：数据集 Candanedo 2017 DOI 10.24432/C5VC8G，论文 Candanedo/Feldheim/Deramaix 2017 Energy and Buildings 140；作者 Deramaix 拼写已修正。
- Quiz 2 按 Sommerville 五原则重映射：A People not process，B Incremental delivery，C Maintain simplicity，D Embrace change。
- 1.1 措辞补回 two-week sprint，十个工作日 07 至 18 Dec。

## 四轮核查修订（2026-12-14）

- 报告最终 39 页，封面无页码，第 2 至 39 页各一个静态页码，目录页码与实际章节页逐条一致，正文 0 汉字。
- Figure 2.1 重抓当前远程页并裁剪主面板，去掉顶部导航条与右侧贡献者栏，旧账号与 Contributors 计数不再可见。
- Lab 四个练习与 Quiz 1 至 4 及 User Stories 逐题核验通过，双 ID 为 NUIST 202583890010 / SETU 20119455。
- 当前 main 共 29 条提交，本地与 origin/main 一致，四份归集副本 SHA256 与 docs 源一致。
