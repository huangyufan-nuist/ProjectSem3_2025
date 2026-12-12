# 项目状态快照（内部记录，不提交给老师）

最后更新 2026-12-12。

## 基本信息

- 项目名 Raspberry Pi Plant Moisture Sensor Prediction。
- 学生 黄宇帆，NUIST ID 与 SETU ID 均为 20119455，邮箱待补。
- 远程仓库名 ProjectSem3_2025，本地已在 main 分支初始化并提交三次。

## 已完成

- 通读 Project Assignment、Tech Report Structure、Cover Page、Agile 课件、Lab、Quiz。
- 仓库骨架与全部 Python 管线就绪，模拟数据跑通。
- Excel 燃尽簿含 Product Backlog 12 条用户故事、Sprint Backlog、燃尽表和折线图。
- 英文报告 report.docx 与 report.pdf 初稿生成，30 页，附录 B 收录全部源码。
- 当前模拟数据指标 Linear Regression MAE 0.452，RMSE 0.571，R2 0.995。LSTM MAE 0.656，RMSE 0.803，R2 0.990。换数据源后必须重跑。
- Raspberry Pi OS 64-bit 已写入 microSD，主机名 piplant，用户名 hyfgg，已配 WiFi 与 SSH。

## 当前步骤

树莓派首次开机。插卡，接 HDMI 屏、键鼠、网线，最后上电。传感器、蜂鸣器、按钮、风扇先不接。

## 硬件与接线

- 树莓派 5 2GB，7 寸 HDMI 屏，AOC KM160 有线键鼠。
- FC-28 土壤湿度模块，LM393，引脚 VCC GND DO AO。无 ADC 模块，只用 DO 数字输出。
- 接线 BCM：VCC Pin1 3.3V，GND Pin6，DO GPIO17 Pin11。蜂鸣器 GPIO27 Pin13 低电平触发。按钮 GPIO22 Pin15。
- 两线红黑风扇，板上是 4 针 JST-SH FAN 座，接触不匹配，暂不接，待系统装好后用杜邦线接 5V 与 GND。

## 待办顺序

1. 开机进桌面，确认联网，打开终端。
2. 接线校准 FC-28，跑 collect_sensor.py 采集，或改用 UCI 公开数据集。
3. 确定最终数据源，重跑管线，刷新报告统计与指标。
4. GitHub 建远程仓库，push，截图替换 fig_repo_placeholder.png。
5. 拍接线与盆栽实物照，替换 fig_wiring_placeholder.png。
6. 填封面 Name、Email、GitHub URL、视频 URL、日期。
7. 录 10 分钟以内演示视频传 Bilibili，链接回填封面。
8. 最后一次提交后执行 git log --oneline，贴进 Appendix A。
9. 重新生成 docx 与 PDF，核对目录、图表、无中文、指标一致。

## 待向老师确认

- Lab.docx 与 Quiz.docx 是否随报告提交。
- 共用传感器情况下，公开数据集或模拟数据是否被认可。
- 无 ADC 模块，只用数字阈值输出是否满足要求。

## 关键路径

- 仓库根目录 C:\Users\hyfgg\Desktop\学期大作业\ProjectSem3_2025
- 报告 docs\report.pdf 与 report.docx
- 燃尽簿 docs\burndown.xlsx
- 内部说明 docs\guide_zh.md，docs\checklist.md，docs\video_script.md
- 管线命令见 scripts\run_pipeline.ps1
