# 学期大作业上手指南

这份指南只给你本人看，不会交上去。提交给老师的报告必须全英文，本指南用中文讲解，专业术语保留英文。当前最终管线跑 mixed 模式。温度湿度来自 UCI 公开数据集，土壤湿度为生成干燥曲线。统计数字和模型指标以 data/processed 目录为准。

## 一、作业到底要交什么

对照 Project Assignment.docx，最终提交物有六类。

1. 一份 PDF 报告，文件名对应 ProjectSemester3 Report，封面严格按模板，含目录，含视频链接。
2. 报告第一部分写 Agile 流程，一个两周 Scrum sprint，用户故事，燃尽表和燃尽图，横坐标或纵坐标清楚区分 ACTUAL 与 ESTIMATED，单位是 Hours。
3. 报告第二部分写树莓派搭建和传感器实现，配实物接线照片和运行截图。
4. 全部源码提交到 GitHub 远程仓库，仓库名 ProjectSem3_2025，附录 A 贴自己的 git 命令历史。
5. 一条 10 分钟以内的演示视频，上传 Bilibili，链接写进报告封面和正文。
6. Excel 敏捷管理簿，包含 Product Backlog，Sprint Backlog，燃尽表和燃尽图。

## 二、三部分分别在做什么

### Part 1 Agile 流程

Agile 是一种迭代开发思路。Scrum 是 Agile 下面最常用的具体框架。这次作业要求只用一个两周 sprint 把项目做完。

Scrum 里有三个角色。Product Owner 决定做什么和优先级。Scrum Master 排除障碍并维护流程。Developers 是写代码和搭硬件的人。一个人做项目时三个角色都由你担任，报告里按职责描述即可。

三个工件分别是 Product Backlog，Sprint Backlog 和 Increment。Product Backlog 是全部需求清单。Sprint Backlog 是本冲刺要做的任务。Increment 是本次冲刺交付的可用成果。

用户故事用固定句式。As a 某角色，I want 做某事，So that 达到某个目的。仓库 docs/burndown.xlsx 里已经写好 12 条用户故事。

燃尽图横轴是工作日，纵轴是剩余小时数。ESTIMATED 是计划剩余工时的下降线，ACTUAL 是每天实际剩余工时的折线。作业要求两条线都清楚画出来。

### Part 2 树莓派与传感器

树莓派是一块单板电脑，带 GPIO 排针，可以接传感器和执行器。你手里是 Raspberry Pi 5，2GB RAM，配套 7 寸 HDMI 显示屏，有线键鼠套装，microSD 卡，读卡器，micro HDMI 线，网线和 USB-C 电源线。

传感器盒里主要器件如下。FC-28 土壤湿度探针，双电极。FC-28 控制板，背面丝印 MH-Sensor-Series。低电平触发有源蜂鸣器。红色按钮模块。红绿两颗 LED，电阻，螺丝包，杜邦线，面包板。

FC-28 有两种输出。DO 是数字输出，湿度低于或高于阈值时输出高电平或低电平，树莓派 GPIO 可以直接读。AO 是模拟输出，输出随湿度连续变化的电压，GPIO 读不了连续电压，需要外接 ADC 模数转换模块，例如 MCP3008。你手里没有 ADC 模块，也没有环境温湿度硬件，这两点已定案。温度湿度连续数据走 UCI 公开数据集，土壤湿度连续值由脚本生成。

接线按 BCM 编号。实际只接传感器。Sensor VCC 接 Pin1 3.3V。Sensor GND 接 Pin6 GND。Sensor DO 接 GPIO17 Pin11。蜂鸣器 GPIO27 Pin13 和按钮 GPIO22 Pin15 只是代码预留引脚，实物没有接线。用 3.3V 供电是为了让输出电平匹配 GPIO 的 3.3V 逻辑电平。

### Part 3 建模与预测

整条数据管线分六步。

1. Data Collection 采集。每 30 分钟读一次，至少两天不浇水。采集困难时用公开数据集或模拟数据。
2. Preprocessing 预处理。先按时间插值补齐缺失值。再用中值滤波加滑动平均去噪。最后 min-max 归一化到 0 到 1 区间。
3. Analysis 分析。算 mean，standard deviation，min，max，median 等描述统计量，画时序图和散点图。
4. Regression 建模。用线性回归做 12 小时预报。输入最近 24 个采样点，输出未来 24 个采样点。30 分钟一个点，24 个点正好 12 小时。
5. LSTM 建模。单层 16 单元 LSTM 加一个 Dense 输出层，捕捉周期规律。
6. Evaluation 评估。用 MAE，RMSE，R2 三个指标对比两个模型，画预测对比图。

评估指标含义。MAE 是平均绝对误差，越小越好。RMSE 是均方根误差，对大误差惩罚更重，越小越好。R2 是决定系数，越接近 1 越好。

样本构造用滑动窗口。把连续序列切成输入窗口和预测窗口。训练集取前面时间段，测试集取后面时间段，不能随机打乱，否则未来信息会泄露到训练集里。

## 三、仓库里已经准备好的东西

路径根目录是 C:\Users\hyfgg\Desktop\学期大作业\ProjectSem3_2025。

- README.md 项目说明。
- requirements.txt Python 依赖清单。
- data/DATA_SOURCE.md 四种数据源说明。
- data/raw/sensor_data.csv 当前 mixed 数据，672 行，14 天，30 分钟间隔。
- data/processed 目录放清洗后数据，归一化数据，统计结果，指标结果和 scaler 参数。
- src/config.py 所有路径和超参数常量。
- src/prepare_dataset.py 数据入口，支持 mixed，simulated，local，uci 四种来源。
- src/preprocess.py 插值，去噪，归一化。
- src/analyze.py 描述统计和三张图。
- src/dataset.py 滑动窗口构造，时间分割，反归一化。
- src/model_regression.py 线性回归预报。
- src/model_lstm.py 轻量 LSTM 预报。
- src/evaluate.py 指标对比和对比图。
- src/collect_sensor.py 树莓派端采集脚本。
- scripts/build_burndown.py 生成 Excel 燃尽簿和燃尽图。
- scripts/build_report.py 生成英文报告 docx。
- scripts/convert_pdf.ps1 用本机 Word COM 把 docx 转成 PDF 并更新目录。
- docs/burndown.xlsx 敏捷管理簿。
- docs/figures 目录放全部报告配图。
- docs/report.docx 和 docs/report.pdf 报告初稿。

## 四、本机怎么跑通整条管线

先在项目根目录打开 PowerShell。依赖已经在本机 Python 环境装好，不需要重新安装。

逐条执行以下命令。

```
python src/prepare_dataset.py --source mixed
python src/preprocess.py
python src/analyze.py
python src/model_regression.py
python src/model_lstm.py
python src/evaluate.py
```

跑完后查看 data/processed/model_metrics.csv 得到两个模型的 MAE，RMSE，R2。查看 descriptive_stats.csv 得到描述统计量。docs/figures 目录下生成全部配图。

重新生成报告用两条命令。

```
python scripts/build_report.py
powershell -ExecutionPolicy Bypass -File scripts/convert_pdf.ps1
```

当前 mixed 数据结果如下。Persistence 基线 MAE 0.910，RMSE 1.277，R2 0.438。Ridge Regression MAE 0.967，RMSE 1.426，R2 0.299。LSTM MAE 1.022，RMSE 1.273，R2 0.441。温度 mean 19.94，std 1.618，min 16.814，median 19.774，max 23.669。湿度 mean 41.09，std 2.65，min 34.981，median 40.728，max 48.533。土壤湿度 mean 34.616，std 15.741，min 16.597，median 28.856，max 78.405。

## 五、树莓派实操步骤

### 第一步 装系统

1. 把 microSD 卡插入读卡器，在电脑上用 Raspberry Pi Imager 刷 Raspberry Pi OS，建议带桌面的 64 位版本。
2. 首次开机前在 Imager 里预设 WiFi，主机名，用户名密码，开启 SSH。
3. 插卡，接键鼠和显示屏，上电开机。
4. 打开终端执行更新。

```
sudo apt update
sudo apt upgrade -y
```

5. 安装 Python 依赖。

```
sudo apt install -y python3-pip
pip3 install gpiozero
```

树莓派 2GB 不装 tensorflow。建模部分在电脑上跑，树莓派只负责采集 CSV。

### 第二步 接线

断电状态下按前面的 BCM 编号接线。探针插进盆栽泥土，深度约一半，不要插到盆底。接好检查一遍线序再上电。

### 第三步 校准数字阈值

上电后先不跑仓库脚本，直接用单行命令读 GPIO17 电平。打开终端执行。

```
python3 -c "from gpiozero import Button; s=Button(17, pull_up=False); print(s.is_pressed)"
```

输出 True 记为 1，输出 False 记为 0。FC-28 板上有蓝色电位器，转动时板上 LED 会亮灭。先让探针悬空或处于干燥状态，记录一次读数。再用手指捏住两根金属电极或蘸一点水，再跑一次命令，记录另一读数。两次读数不一样就说明阈值正常。两次一样就用小螺丝刀慢慢转蓝色电位器，每转一点跑一次命令，直到干湿读数翻转。

### 第四步 跑采集脚本

单次读一次测试电平。

```
python3 collect_sensor.py --once
```

持续采集，每 30 分钟一次。

```
python3 collect_sensor.py --interval-min 30
```

脚本把结果追加写入 data/raw/pi_collected.csv。保持设备通电至少两天，期间不要浇水。树莓派断电后脚本停止，重新上电需要再启动一次。

### 第五步 把采集 CSV 带回电脑

用 U 盘或 scp 把 pi_collected.csv 拷到电脑仓库的 data/raw 目录，然后用 local 数据源跑管线。

```
python src/prepare_dataset.py --source local --file data/raw/pi_collected.csv
```

注意本地采集 CSV 需要包含 timestamp，temperature_c，humidity_pct，soil_moisture_pct 这几列。如果只有 DO 数字电平，温湿度列留空，管线会插值处理，但模型可用信息会变少。

## 六、数据源定案

夜间会断电，没法连续两天不浇水跑真实采集。最终采用混合模式。

温度和相对湿度取 UCI Appliances Energy Prediction 公开数据集，T1 映射 temperature_c，RH_1 映射 humidity_pct。土壤湿度连续值由脚本生成一条逐步干燥曲线，写入 soil_moisture_pct。树莓派端只做通电演示和拍实物照，不跑长期采集。

```
python src/prepare_dataset.py --source mixed
```

合规边界要记牢。报告里温度湿度写明来自 public dataset，土壤湿度写明 generated 或 simulated。不能写成树莓派实物采集。作业 note 本身允许 simulate sensor data，但来源标注必须真实。老师如果要原始 CSV 或现场演示，标注和实物对不上会更麻烦。

UCI 压缩包本机下载较慢，超时可以手动下载解压后改本地路径。

## 七、共享传感器的处理方式

传感器你和另一位同学共用，线下见不到面。采集脚本按你独立采集设计。树莓派只保留通电瞬间的电平演示记录。和对方共享时，只共享 CSV 文件和管线结果，不替对方编造采集记录。

## 八、课堂练习提交

Lab.docx 和 Quiz.docx 已确认随报告一起交。两份文档填入姓名学号，并按 Agile 课件补了英文参考答案，文件在 docs/Lab.docx 和 docs/Quiz.docx，由 scripts/build_assignments.py 从顶层课程模板生成。答案提交前再自行核对一遍。

## 九、常见疑问

问 报告里能不能出现中文。答 不能。正文，表格，图内文字，代码注释里的说明文字都要用英文。这份指南除外。

问 燃尽图必须两个版本吗。答 作业要求单一两周 sprint，只做一条 Sprint Backlog 和一张燃尽图。结构模板里的 Sprint 2 仅供参考，可以不沿用。

问 R2 很高是不是代表模型很好。答 当前温湿度来自公开数据集，土壤湿度是生成曲线，序列偏短且规律较强，指标好看不代表真实场景同样表现。报告措辞保持谨慎，接入更长的真实数据后指标可能下降，这是正常现象。

问 模型过拟合怎么判断。答 训练损失持续下降而验证损失回升就是过拟合。当前 LSTM 30 epochs，数据量有限时可以减少层数和单元数，或加入 dropout。这些改进写进报告的 Challenges and improvements 部分。

问 目录页码不对怎么办。答 convert_pdf.ps1 已经调用 Word 更新目录域。如果手动改了 docx，重新跑一次转换脚本即可。
