# 用户行动清单

> 本清单事项已全部完成，保留作过程记录。最终信息以报告封面和 `docs/STATUS.md` 为准。

下面每一条都需要你本人完成。我已经把代码，Excel 燃尽簿，报告初稿和管线全部搭好。你按顺序做完即可。带星号的项目不完成会直接影响提交。

## 第零组 硬件与账号准备

0. 准备一盆普通植物，带泥土的盆栽即可，多肉或绿植都行。探针要插进泥土里测土壤湿度。报告实物截图和演示视频里最好出现这盆植物。一时没有真植物，可以先用一杯潮湿泥土过渡，但不建议长期这样交作业。
1. 准备好 GitHub 账号，后面要建远程仓库 ProjectSem3_2025 并推送代码。
2. 准备好 B 站账号，演示视频最后上传到 Bilibili。
3. 准备好学校或常用邮箱，报告封面 Email 一栏要填。
4. 准备手机或电脑摄像头，后面拍接线实物照和演示视频。

## 第一组 确认个人信息

1. 准备好以下信息，填进报告封面。
   - Name，建议填拼音 Huang Yufan。
   - NUIST ID，学号 20119455。
   - SETU ID，20119455。
   - Email，学校或常用邮箱。
   - GitHub URL，建仓后回填。
   - Demo Video URL，视频上传 B 站后回填。
   - 日期，按提交当天填。
2. 报告封面在 docs/report.docx 第一页。字段目前是占位文字，也可以直接改 build_report.py 的 PLACEHOLDERS 字典后重新生成。

## 第二组 建立 GitHub 仓库

3. 本地仓库已经初始化完成，main 分支已有一次初始提交。你只需要在 GitHub 新建远程仓库。登录 GitHub，新建远程仓库，仓库名必须是 ProjectSem3_2025。选空仓库，不要勾选自动生成 README，不要选 license。
4. 在项目根目录打开 PowerShell，执行以下命令把本地仓库关联到远程并推送。

```
cd C:\Users\hyfgg\Desktop\学期大作业\ProjectSem3_2025
git remote add origin https://github.com/你的账号/ProjectSem3_2025.git
git push -u origin main
```

5. 第一次 push 会弹出 GitHub 登录授权。按提示完成认证。
6. 打开远程仓库页面，复制浏览器地址栏完整 URL，填进报告封面 GitHub URL 一栏。

## 第二组半 上电单次测试

7. 接线已复核无误。上电后打开终端，单次采一次数。

```
cd ~/ProjectSem3_2025
python src/collect_sensor.py --once
```

读数随探针干湿变化则接线正常。把探针捏干或沾水，对照蓝色电位器调到合适阈值。树莓派只做这次通电演示，不跑长期两天采集。

## 第三组 替换报告占位图

7. 仓库页面截图。包含目录结构和文件列表，保存为 docs/figures/fig_repo_placeholder.png，直接覆盖现有占位图。
8. 树莓派接线实物照片。探针插入盆栽，面包板线序清楚，光线充足，保存为 docs/figures/fig_wiring_placeholder.png，覆盖占位图。
9. 如果后面改了代码或图表，重新跑管线和报告生成命令，保证附录 B 源码和仓库里的代码一致。

## 第四组 数据源定案并重跑结果

10. 数据源已定。夜间断电无法长期采集，不跑树莓派两天采集。温度和相对湿度取 UCI 公开数据集，土壤湿度连续值由脚本生成干燥曲线。
11. 准备混合数据，执行。

```
python src/prepare_dataset.py --source mixed
```

12. 重跑完整管线。

```
python src/preprocess.py
python src/analyze.py
python src/model_regression.py
python src/model_lstm.py
python src/evaluate.py
```

13. 打开 data/processed/model_metrics.csv 和 descriptive_stats.csv，核对数字。报告表格会自动读取这些结果。
14. 检查报告 4.1 节措辞，温度湿度写明来自 public dataset，土壤湿度写明 generated 或 simulated。不能写成树莓派实物采集。

## 第五组 记录提交历史

16. 所有修改完成并最后一次 push 之后，在本地执行。

```
git log --oneline
```

17. 把输出整段复制，填进报告 Appendix A 的占位段落。每条提交对应一次代码或文档变更。

## 第六组 录制并上传演示视频

18. 按 docs/video_script.md 的分镜脚本准备录屏和实物拍摄，总长不超过 10 分钟。
19. 导出 MP4，上传 Bilibili，设置老师可访问。
20. 复制视频完整 URL，填进报告封面 Demo Video URL 一栏。

## 第七组 生成最终 PDF 并核对

21. 回到项目根目录，重新生成报告和 PDF。

```
python scripts/build_report.py
powershell -ExecutionPolicy Bypass -File scripts/convert_pdf.ps1
```

22. 打开 docs/report.pdf 逐项核对。
    - 封面六个字段和日期都已填写。
    - 目录页码正常，点击能跳转。
    - 正文和图表里没有中文。
    - 七张数据图和两张占位图都能看见，没有重叠或裁切。
    - 表 4.1 统计量和表 4.2 指标与 processed 目录一致。
    - Appendix A 有提交历史，Appendix B 源码完整。
    - GitHub URL 和视频 URL 可点击。
23. 如果改了 docx 手动内容，必须再跑一次转换脚本，目录和链接才会更新进 PDF。

## 待你确认的问题

24. Lab.docx 和 Quiz.docx 是否需要随报告一起提交，材料里没有写明，见到老师或助教时确认。
