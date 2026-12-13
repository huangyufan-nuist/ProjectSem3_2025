"""Generate the English technical report from the cover template and run outputs."""
import json
import subprocess
from pathlib import Path

import pandas as pd
from PIL import Image
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).resolve().parent.parent
COVER = ROOT.parent / "Tech Report Cover Page.docx"
DOCX_OUT = ROOT / "docs" / "report.docx"
FIG = ROOT / "docs" / "figures"
PROCESSED = ROOT / "data" / "processed"
SRC = ROOT / "src"

PLACEHOLDERS = {
    "Name:": " Huang Yufan",
    "NUIST": " 20119455",
    "SETU ID:": " 20119455",
    "Email:": " 202583890010@nuist.edu.cn",
    "GitHub URL:": " https://github.com/huangyufan-nuist/ProjectSem3_2025",
    "Demo": " https://www.bilibili.com/video/BV1dmCCz3EY9/",
}

COVER_DATE = "18 / 12 / 2026"
COVER_PERIOD = "Project Period: 07 Dec 2026 to 18 Dec 2026"

STATS_LABELS = {
    "temperature_c": "Temperature (C)",
    "humidity_pct": "Humidity (%)",
    "soil_moisture_pct": "Soil Moisture (%)",
}


def remove_stale_images(doc: Document) -> None:
    stale = {rid for rid, rel in doc.part.rels.items() if "image2.png" in rel.target_ref}
    if not stale:
        return
    for para in doc.paragraphs:
        for blip in list(para._p.iter(qn("a:blip"))):
            if blip.get(qn("r:embed")) in stale:
                drawing = blip
                while drawing is not None and drawing.tag != qn("w:drawing"):
                    drawing = drawing.getparent()
                if drawing is not None:
                    run = drawing.getparent()
                    run.getparent().remove(run)


def fill_cover(doc: Document) -> None:
    paras = doc.paragraphs
    contents_idx = next((i for i, p in enumerate(paras)
                         if p.text.strip() == "Contents"), len(paras))
    empty_seen = 0
    for para in list(paras[:contents_idx]):
        if para.text.strip() == "":
            empty_seen += 1
            if empty_seen > 3:
                para._p.getparent().remove(para._p)

    paras = doc.paragraphs
    contents_idx = next((i for i, p in enumerate(paras)
                         if p.text.strip() == "Contents"), len(paras))
    for i, para in enumerate(paras):
        text = para.text.strip()
        if text == "/  /2025":
            for run in list(para.runs):
                run._r.getparent().remove(run._r)
            period_run = para.add_run(COVER_PERIOD)
            period_run.font.name = "Arial"
            period_run.font.size = Pt(13)
            para.add_run().add_break()
            date_run = para.add_run(COVER_DATE)
            date_run.font.name = "Arial"
            date_run.font.size = Pt(13)
        else:
            for key, value in PLACEHOLDERS.items():
                if text.startswith(key):
                    run = para.add_run(value)
                    run.font.name = "Arial"
                    run.font.size = Pt(14)
                    break
        if i < contents_idx:
            para.paragraph_format.space_after = Pt(4)


def add_toc(doc: Document) -> None:
    para = doc.add_paragraph()
    run = para.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-2" \\h \\z \\u'
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t")
    placeholder.text = "Update this table of contents in Word."
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(placeholder)
    run._r.append(fld_end)


def heading(doc: Document, text: str, level: int = 0) -> None:
    para = doc.add_paragraph()
    pPr = para._p.get_or_add_pPr()
    outline = OxmlElement("w:outlineLvl")
    outline.set(qn("w:val"), str(level))
    pPr.append(outline)
    run = para.add_run(text)
    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(14 if level == 0 else 12)
    para.paragraph_format.space_before = Pt(10)
    para.paragraph_format.space_after = Pt(6)


def body(doc: Document, text: str, indent: bool = True) -> None:
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(11)
    if indent:
        para.paragraph_format.first_line_indent = Cm(0.75)
    para.paragraph_format.space_after = Pt(6)


def bullet(doc: Document, text: str) -> None:
    para = doc.add_paragraph()
    para.paragraph_format.left_indent = Cm(0.75)
    run = para.add_run("• " + text)
    run.font.name = "Arial"
    run.font.size = Pt(11)


def set_borders(table) -> None:
    tbl = table._tbl
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tbl.tblPr.append(borders)


def add_table(doc: Document, headers: list[str], rows: list[list[str]]) -> None:
    table = doc.add_table(rows=1, cols=len(headers))
    set_borders(table)
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.name = "Arial"
            run.font.size = Pt(10)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            for run in cells[i].paragraphs[0].runs:
                run.font.name = "Arial"
                run.font.size = Pt(10)


def add_figure(doc: Document, filename: str, caption: str) -> None:
    path = FIG / filename
    if not path.exists():
        return
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    para.paragraph_format.space_before = Pt(6)
    para.paragraph_format.space_after = Pt(2)
    para.add_run().add_picture(str(path), width=Cm(14))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    cap.paragraph_format.space_after = Pt(8)
    run = cap.add_run(caption)
    run.font.name = "Arial"
    run.font.size = Pt(10)
    run.italic = True


def add_page_number(doc: Document) -> None:
    for section in doc.sections:
        para = section.footer.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run_begin = para.add_run()
        begin = OxmlElement("w:fldChar")
        begin.set(qn("w:fldCharType"), "begin")
        run_begin._r.append(begin)

        run_instr = para.add_run()
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = "PAGE"
        run_instr._r.append(instr)

        run_sep = para.add_run()
        sep = OxmlElement("w:fldChar")
        sep.set(qn("w:fldCharType"), "separate")
        run_sep._r.append(sep)
        placeholder = OxmlElement("w:t")
        placeholder.text = "1"
        run_sep._r.append(placeholder)

        run_end = para.add_run()
        end = OxmlElement("w:fldChar")
        end.set(qn("w:fldCharType"), "end")
        run_end._r.append(end)

        for run in para.runs:
            run.font.name = "Arial"
            run.font.size = Pt(9)


def add_commit_history(doc: Document) -> None:
    try:
        result = subprocess.run(
            ["git", "log", "--oneline"], cwd=ROOT,
            capture_output=True, text=True, check=True,
        )
        lines = [ln.strip() for ln in result.stdout.splitlines() if ln.strip()]
    except Exception:
        lines = []
    if not lines:
        body(doc, "No commit history is available.", indent=False)
        return
    for line in lines:
        para = doc.add_paragraph()
        run = para.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(9)
        para.paragraph_format.space_after = Pt(2)


def add_code(doc: Document, path: Path) -> None:
    heading(doc, path.name, level=1)
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        run = para.add_run(line if line else " ")
        run.font.name = "Consolas"
        run.font.size = Pt(8)
        para.paragraph_format.space_after = Pt(0)


def flatten_figures() -> None:
    for png in FIG.glob("*.png"):
        image = Image.open(png)
        if image.mode == "RGBA":
            background = Image.new("RGB", image.size, "white")
            background.paste(image, mask=image.split()[3])
            background.save(png)


def main() -> None:
    flatten_figures()
    doc = Document(COVER)
    remove_stale_images(doc)
    fill_cover(doc)
    add_page_number(doc)

    for para in doc.paragraphs:
        if para.text.strip() == "Contents":
            add_toc(doc)
            break

    stats = pd.read_csv(PROCESSED / "descriptive_stats.csv", index_col=0)
    with open(PROCESSED / "model_metrics.json") as f:
        metrics = json.load(f)

    doc.add_page_break()

    heading(doc, "1 THE AGILE PROCESS")
    body(doc, "This project adopted Scrum, an Agile framework, to develop a temperature trend forecasting system based on a Raspberry Pi and Python. Soil moisture is monitored as an input feature and is not predicted. Scrum provided a single time-boxed sprint, clear roles, backlog artifacts and a burndown chart. The work covered device setup, sensor data preparation, analysis, two prediction models and final documentation.")

    heading(doc, "1.1 Sprint Plan", level=1)
    body(doc, "The project was planned as one sprint of ten working days. The sprint goal was to build the sensor data pipeline and deliver temperature trend forecasts together with a documented report. In this solo project, the Product Owner, Scrum Master and Developer roles were handled by the same student.")

    heading(doc, "1.2 Product Backlog", level=1)
    body(doc, "Requirements were written as user stories in the form As a role, I want a capability, so that a value is achieved. Table 1.1 lists the product backlog with story points and responsible role.")
    backlog_rows = [
        ["US-01", "As a project owner, I want clear user stories so that project requirements are captured.", "2", "Product Owner"],
        ["US-02", "As a Scrum Master, I want a one-sprint plan and backlog so that progress can be tracked.", "2", "Scrum Master"],
        ["US-03", "As a developer, I want a Git repository so that code is managed and collaboration is recorded.", "3", "Developer"],
        ["US-04", "As a developer, I want to set up the Raspberry Pi OS and peripherals so that the device is ready.", "3", "Developer"],
        ["US-05", "As a developer, I want to connect and calibrate the soil moisture sensor so that readings are valid.", "3", "Developer"],
        ["US-06", "As a developer, I want two days of readings or a public dataset so that model input is available.", "5", "Developer"],
        ["US-07", "As a developer, I want denoising and normalization so that data is ready for modeling.", "3", "Developer"],
        ["US-08", "As a developer, I want descriptive statistics and plots so that data characteristics are clear.", "2", "Developer"],
        ["US-09", "As a developer, I want a ridge regression forecast so that a baseline 12-hour prediction is available.", "3", "Developer"],
        ["US-10", "As a developer, I want a lightweight LSTM forecast so that periodic patterns are captured.", "5", "Developer"],
        ["US-11", "As a developer, I want to compare model performance so that prediction quality can be judged.", "2", "Developer"],
        ["US-12", "As a project owner, I want the report, burndown chart and demo video so that the project can be submitted.", "5", "Product Owner"],
    ]
    add_table(doc, ["ID", "User Story", "Story Points", "Role"], backlog_rows)

    heading(doc, "1.3 Sprint Backlog and Burndown", level=1)
    body(doc, "Selected backlog items were broken into actionable tasks with estimated and actual hours. Table 1.2 summarizes the sprint backlog. Figure 1.1 shows the burndown chart with estimated and actual remaining hours across the ten working days.")
    sprint_rows = [
        ["US-01", "Write and review acceptance criteria", "3", "3"],
        ["US-02", "Prepare sprint goal and burndown baseline", "2", "2"],
        ["US-03", "Create repository and README", "3", "3"],
        ["US-04", "Flash OS and connect peripherals", "4", "4"],
        ["US-05", "Wire the FC-28 sensor", "4", "4"],
        ["US-06", "Run collection or prepare public dataset", "5", "5"],
        ["US-07", "Filter noise and apply normalization", "3", "3"],
        ["US-08", "Compute statistics and plots", "3", "3"],
        ["US-09", "Train regression forecast", "4", "4"],
        ["US-10", "Train LSTM forecast", "5", "5"],
        ["US-11", "Evaluate both models", "2", "2"],
        ["US-12", "Write report and record demo video", "4", "4"],
    ]
    add_table(doc, ["ID", "Task", "Estimated Hours", "Actual Hours"], sprint_rows)
    add_figure(doc, "fig_burndown.png", "Figure 1.1 Sprint burndown chart, estimated versus actual remaining hours")

    heading(doc, "1.4 Tools", level=1)
    body(doc, "Excel was used to maintain the product backlog, sprint backlog and burndown table and chart. Git and GitHub were used for source code management and collaboration history.")

    heading(doc, "2 PROJECT INTRODUCTION")
    heading(doc, "2.1 Background and Motivation", level=1)
    body(doc, "Houseplants are a common part of indoor living, and irregular watering is one of the main causes of plant deterioration. Many people cannot monitor soil moisture at fixed intervals, which leads to either over-watering or neglect. Low-cost sensors and embedded boards make it practical to build a small monitoring system that records moisture and humidity trends and supports watering decisions.")
    heading(doc, "2.2 Project Objectives", level=1)
    bullet(doc, "Set up a Raspberry Pi device with keyboard, mouse, display and soil moisture sensor.")
    bullet(doc, "Collect temperature, humidity and soil moisture readings, or use a public dataset when collection is not feasible.")
    bullet(doc, "Apply denoising and normalization before modeling.")
    bullet(doc, "Build a ridge regression baseline and a lightweight LSTM forecast for temperature trends.")
    bullet(doc, "Evaluate both models with error metrics and document the full process in a report.")
    heading(doc, "2.3 Project Management", level=1)
    body(doc, "Figure 2.1 shows the public GitHub repository created for this project. The repository stores the Python pipeline, processed data, documentation and version history.")
    add_figure(doc, "fig_repo_placeholder.png", "Figure 2.1 GitHub repository overview")

    heading(doc, "3 HARDWARE AND CIRCUIT CONNECTION")
    heading(doc, "3.1 Overview of System Hardware", level=1)
    body(doc, "The system uses a Raspberry Pi 5 with 2 GB RAM as the main controller. Peripherals include a 7 inch HDMI display, a wired keyboard and mouse, a microSD card and a power supply. The sensing part is an FC-28 soil moisture probe placed in a potted plant. The kit also contained an active buzzer, a pushbutton, two LEDs, resistors, jumper wires and a breadboard, but only the sensor probe was wired for this demo.")
    add_figure(doc, "fig_board.jpg", "Figure 3.1 Raspberry Pi 5 board with heatsink")
    heading(doc, "3.2 Soil Moisture Sensor Description", level=1)
    body(doc, "The FC-28 probe contains two parallel metal electrodes. Soil water changes the resistance between the electrodes, and the module converts this change into an output level. The module provides an analog output and a digital output. The digital output switches when the onboard potentiometer threshold is crossed. The analog output requires an analog to digital converter, which was not available for this project, so the digital level was used for threshold detection.")
    heading(doc, "3.3 Circuit Connection", level=1)
    body(doc, "Table 3.1 lists the basic wiring between the Raspberry Pi GPIO header and the sensor. The sensor uses the 3.3 V supply so that signal levels match the Pi GPIO.")
    wiring_rows = [
        ["Sensor VCC", "Pin 1, 3.3 V", "Power"],
        ["Sensor GND", "Pin 6, GND", "Ground"],
        ["Sensor DO", "GPIO17, Pin 11", "Digital moisture level"],
    ]
    add_table(doc, ["Component Pin", "Raspberry Pi Pin", "Purpose"], wiring_rows)
    body(doc, "Figure 3.2 shows the wiring between the sensor and the Raspberry Pi GPIO header.")
    add_figure(doc, "fig_wiring_placeholder.png", "Figure 3.2 Sensor to Raspberry Pi wiring diagram")
    add_figure(doc, "fig_wiring_photo.jpg", "Figure 3.3 Board, sensor module and probe connected for the demo")
    add_figure(doc, "fig_terminal_test.jpg", "Figure 3.4 Terminal reading False when dry and True when the probe is moist")
    add_figure(doc, "fig_dry_state.jpg", "Figure 3.5 Probe in the potted plant before watering, dry level")
    add_figure(doc, "fig_wet_state.jpg", "Figure 3.6 Probe after watering, moist level")

    heading(doc, "4 SOFTWARE DEVELOPMENT")
    heading(doc, "4.1 Data Collection", level=1)
    body(doc, "The collection script is configured to read the sensor digital level every 30 minutes and append a timestamped row to a CSV file. The device loses power at night, so a continuous two day field collection was not feasible. The final temperature and relative humidity series were taken from the UCI Appliances Energy Prediction public dataset, mapped from T1 and RH_1. This dataset is published on the UCI Machine Learning Repository by Candanedo, Feldheim and Derom, 2017. It records indoor household conditions and is not a direct plant microclimate measurement. The soil moisture series is a generated gradual drying curve.")
    body(doc, "The forecast target is temperature_c. Humidity showed unstable test-window variance and a weak negative baseline R2 in early checks, so temperature was retained as the prediction target. Humidity and soil moisture remain input features.")
    heading(doc, "4.2 Data Preprocessing", level=1)
    body(doc, "The pipeline fills any missing values by time interpolation. The final mixed series has no missing values. Two denoising methods were applied. A median filter removes isolated spikes, and a moving average smooths the remaining short term fluctuation. Each numeric column was then scaled to the zero to one range with min-max normalization.")
    heading(doc, "4.3 Descriptive Analysis", level=1)
    body(doc, "Table 4.1 summarizes the cleaned series. Figure 4.1 plots raw and denoised humidity together with temperature. Figure 4.2 shows the normalized series, and Figure 4.3 compares temperature and humidity.")
    stats_rows = []
    for idx, row in stats.iterrows():
        stats_rows.append([
            STATS_LABELS.get(idx, idx),
            f"{row['mean']:.2f}", f"{row['std']:.2f}", f"{row['min']:.2f}",
            f"{row['median']:.2f}", f"{row['max']:.2f}", int(row["missing"]),
        ])
    add_table(doc, ["Variable", "Mean", "Std", "Min", "Median", "Max", "Missing"], stats_rows)
    add_figure(doc, "fig_timeseries.png", "Figure 4.1 Temperature and humidity over time")
    add_figure(doc, "fig_normalized.png", "Figure 4.2 Normalized sensor series")
    add_figure(doc, "fig_scatter.png", "Figure 4.3 Temperature versus humidity")

    heading(doc, "4.4 Ridge Regression Model", level=1)
    body(doc, "A ridge regression, which is an L2 regularised linear regression with alpha 1.0, was used as the baseline. The input was a sequence of the last 24 samples, and the output covered the next 24 steps, which equals a 12 hour forecast at a 30 minute sampling interval. The model was trained on the earlier portion of the series and tested on the later portion.")
    add_figure(doc, "fig_regression.png", "Figure 4.4 Ridge regression 12-hour temperature forecast")

    heading(doc, "4.5 LSTM Model", level=1)
    body(doc, "A lightweight LSTM network was used to capture periodic sequence patterns. The network contains one LSTM layer with 16 units and one dense output layer. The same 24 sample input window and 24 step forecast horizon were used. Figure 4.5 shows the training and validation loss, and Figure 4.6 shows the LSTM forecast.")
    add_figure(doc, "fig_lstm_loss.png", "Figure 4.5 LSTM training curve")
    add_figure(doc, "fig_lstm.png", "Figure 4.6 LSTM 12-hour temperature forecast")

    heading(doc, "4.6 Model Evaluation", level=1)
    body(doc, "Models were evaluated with mean absolute error, root mean square error and R2 on the held out test window. A persistence baseline repeats the last observed value for the whole horizon. Table 4.2 lists the metrics, and Figure 4.7 compares the forecasts against the ground truth on the last test window.")
    metric_rows = [
        ["Ridge Regression", f"{metrics['ridge_regression']['MAE']:.3f}", f"{metrics['ridge_regression']['RMSE']:.3f}", f"{metrics['ridge_regression']['R2']:.3f}"],
        ["Persistence", f"{metrics['persistence']['MAE']:.3f}", f"{metrics['persistence']['RMSE']:.3f}", f"{metrics['persistence']['R2']:.3f}"],
        ["LSTM", f"{metrics['lstm']['MAE']:.3f}", f"{metrics['lstm']['RMSE']:.3f}", f"{metrics['lstm']['R2']:.3f}"],
    ]
    add_table(doc, ["Model", "MAE", "RMSE", "R2"], metric_rows)
    add_figure(doc, "fig_model_comparison.png", "Figure 4.7 Model comparison on the last test window")
    body(doc, "The LSTM is close to the persistence baseline on RMSE and R2, and its MAE is higher. The ridge regression is below the persistence baseline on all three metrics. The present data and features do not provide strong evidence that either model has learned the daily periodic cycle. Both models would benefit from a longer and more variable real world dataset.")

    heading(doc, "4.7 Challenges and Potential Improvements", level=1)
    bullet(doc, "The soil sensor was shared with another student, so fixed hardware testing time was limited.")
    bullet(doc, "No analog to digital converter was available, which restricted the sensor to digital threshold output.")
    bullet(doc, "The device loses power at night, so long continuous readings could not be collected on site.")
    bullet(doc, "The current series is short, which limits how well a small LSTM can generalise.")
    bullet(doc, "Future work could collect analog moisture values over several days, add outdoor temperature and humidity features, tune model hyperparameters, and connect an automatic watering actuator.")

    heading(doc, "Appendix A. Commit History")
    body(doc, "The list below reflects the commits present when this report was generated. The final report refresh commit itself cannot appear in this list.", indent=False)
    add_commit_history(doc)

    heading(doc, "Appendix B. Core Pipeline Source Code")
    body(doc, "The files below are the core pipeline source code under src. Build and video assembly scripts are kept under scripts in the repository.", indent=False)
    for code_file in sorted(SRC.glob("*.py")):
        add_code(doc, code_file)

    doc.save(DOCX_OUT)
    print(f"Saved {DOCX_OUT}")


if __name__ == "__main__":
    main()
