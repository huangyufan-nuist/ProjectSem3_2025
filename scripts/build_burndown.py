"""Build the Scrum product backlog, sprint backlog and burndown workbook."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "burndown.xlsx"

HEAD_FILL = PatternFill("solid", fgColor="D9E1F2")
HEAD_FONT = Font(bold=True)

STORIES = [
    ("US-01", "Project planning", "As a project owner, I want clear user stories so that project requirements are captured.", 2, "High", "Done", 3, "Product Owner"),
    ("US-02", "Sprint planning", "As a Scrum Master, I want a one-sprint plan and backlog so that progress can be tracked.", 2, "High", "Done", 2, "Scrum Master"),
    ("US-03", "Version control", "As a developer, I want a Git repository so that code is managed and collaboration is recorded.", 3, "High", "Done", 3, "Developer"),
    ("US-04", "Device setup", "As a developer, I want to set up the Raspberry Pi OS and peripherals so that the device is ready.", 3, "High", "Done", 4, "Developer"),
    ("US-05", "Sensor calibration", "As a developer, I want to connect and calibrate the soil moisture sensor so that readings are valid.", 3, "High", "Done", 4, "Developer"),
    ("US-06", "Data collection", "As a developer, I want two days of readings or a public dataset so that model input is available.", 5, "High", "Done", 5, "Developer"),
    ("US-07", "Data preprocessing", "As a developer, I want denoising and normalization so that data is ready for modeling.", 3, "High", "Done", 3, "Developer"),
    ("US-08", "Data analysis", "As a developer, I want descriptive statistics and plots so that data characteristics are clear.", 2, "Medium", "Done", 3, "Developer"),
    ("US-09", "Regression model", "As a developer, I want a ridge regression forecast so that a baseline 12-hour prediction is available.", 3, "High", "Done", 4, "Developer"),
    ("US-10", "LSTM model", "As a developer, I want a lightweight LSTM forecast so that periodic patterns are captured.", 5, "High", "Done", 5, "Developer"),
    ("US-11", "Model evaluation", "As a developer, I want to compare model performance so that prediction quality can be judged.", 2, "Medium", "Done", 2, "Developer"),
    ("US-12", "Report and demo", "As a project owner, I want the report, burndown chart and demo video so that the project can be submitted.", 5, "High", "Done", 4, "Product Owner"),
]

# Ten working days from Monday 07 Dec to Friday 18 Dec 2026.
DAYS = [
    ("Day 1", "2026-12-07"),
    ("Day 2", "2026-12-08"),
    ("Day 3", "2026-12-09"),
    ("Day 4", "2026-12-10"),
    ("Day 5", "2026-12-11"),
    ("Day 6", "2026-12-14"),
    ("Day 7", "2026-12-15"),
    ("Day 8", "2026-12-16"),
    ("Day 9", "2026-12-17"),
    ("Day 10", "2026-12-18"),
]

# Tasks completed per working day, by US id. Actual hours are retrospective estimates.
DAILY_DONE = {
    "Day 1": ["US-01"],
    "Day 2": ["US-02"],
    "Day 3": ["US-03"],
    "Day 4": ["US-04"],
    "Day 5": ["US-05"],
    "Day 6": ["US-06"],
    "Day 7": ["US-07", "US-08"],
    "Day 8": ["US-09", "US-11"],
    "Day 9": ["US-10"],
    "Day 10": ["US-12"],
}


def style_header(ws, row, ncols):
    for col in range(1, ncols + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(vertical="center", wrap_text=True)


def main() -> None:
    wb = Workbook()

    ws1 = wb.active
    ws1.title = "Product Backlog"
    headers1 = ["ID", "Epic", "User Story", "Story Points", "Priority", "Status", "Estimated Hours", "Responsible Role"]
    ws1.append(headers1)
    style_header(ws1, 1, len(headers1))
    for row in STORIES:
        ws1.append(list(row))
    total_row = len(STORIES) + 2
    ws1.cell(row=total_row, column=6, value="Total").font = HEAD_FONT
    ws1.cell(row=total_row, column=7, value=f"=SUM(G2:G{len(STORIES)+1})").font = HEAD_FONT
    widths1 = [10, 18, 62, 12, 10, 12, 16, 18]
    for i, w in enumerate(widths1, 1):
        ws1.column_dimensions[get_column_letter(i)].width = w

    ws2 = wb.create_sheet("Sprint Backlog")
    ws2.append(["Sprint", "Sprint 1"])
    ws2.append(["Duration", "Ten working days, 07 Dec 2026 to 18 Dec 2026"])
    ws2.append(["Sprint Goal", "Build the sensor data pipeline and deliver temperature trend forecasts with a documented report."])
    ws2.append(["Note", "Actual hours are retrospective estimates recorded after the sprint, not logged in real time."])
    ws2.append([])
    headers2 = ["ID", "Selected User Story", "Tasks", "Estimated Hours", "Actual Hours", "Status"]
    ws2.append(headers2)
    style_header(ws2, 6, len(headers2))
    tasks = [
        ("US-01", "Define user stories", "Write and review acceptance criteria", 3, 3, "Done"),
        ("US-02", "Plan the sprint", "Prepare sprint goal, backlog and burndown baseline", 2, 2, "Done"),
        ("US-03", "Set up version control", "Create repository, initial commit and README", 3, 3, "Done"),
        ("US-04", "Prepare the Pi", "Flash Raspberry Pi OS, connect keyboard, mouse and display", 4, 4, "Done"),
        ("US-05", "Wire the sensor", "Connect and check the FC-28 sensor level", 4, 4, "Done"),
        ("US-06", "Obtain data", "Run collection or prepare public dataset CSV", 5, 5, "Done"),
        ("US-07", "Preprocess data", "Apply median and moving-average filter, min-max scale", 3, 3, "Done"),
        ("US-08", "Analyze data", "Compute statistics and draw time-series plots", 3, 3, "Done"),
        ("US-09", "Train regression", "Build ridge regression and 12-hour forecast", 4, 4, "Done"),
        ("US-10", "Train LSTM", "Build lightweight LSTM and periodic forecast", 5, 5, "Done"),
        ("US-11", "Evaluate models", "Compute MAE, RMSE, R2 and comparison plot", 2, 2, "Done"),
        ("US-12", "Prepare submission", "Write report, record demo video, push final commits", 4, 4, "Done"),
    ]
    actual_by_id = {row[0]: row[4] for row in tasks}
    for row in tasks:
        ws2.append(list(row))
    for i, w in enumerate([10, 22, 48, 16, 14, 12], 1):
        ws2.column_dimensions[get_column_letter(i)].width = w

    ws3 = wb.create_sheet("Burndown")
    ws3.append(["Working Day", "Date", "Estimated Remaining Hours", "Actual Remaining Hours"])
    style_header(ws3, 1, 4)
    total = sum(r[3] for r in tasks)
    estimated_curve, actual_curve = [], []
    completed = 0
    for idx, (day, date) in enumerate(DAYS, start=1):
        estimated = round(total * (1 - (idx - 1) / (len(DAYS) - 1)), 1)
        completed += sum(actual_by_id[uid] for uid in DAILY_DONE[day])
        estimated_curve.append(estimated)
        actual_curve.append(round(total - completed, 1))
        ws3.append([day, date, estimated_curve[-1], actual_curve[-1]])
    for i, w in enumerate([12, 14, 24, 24], 1):
        ws3.column_dimensions[get_column_letter(i)].width = w

    chart = LineChart()
    chart.title = "Sprint Burndown"
    chart.y_axis.title = "Remaining Hours"
    chart.x_axis.title = "Working Day"
    data = Reference(ws3, min_col=3, max_col=4, min_row=1, max_row=11)
    cats = Reference(ws3, min_col=1, min_row=2, max_row=11)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.height = 9
    chart.width = 18
    ws3.add_chart(chart, "F2")

    wb.save(OUT)

    days = [d[0] for d in DAYS]
    estimated = estimated_curve
    actual = actual_curve
    plt.figure(figsize=(9, 5))
    plt.plot(days, estimated, marker="o", label="Estimated")
    plt.plot(days, actual, marker="s", label="Actual")
    plt.xlabel("Working Day")
    plt.ylabel("Remaining Hours")
    plt.title("Sprint Burndown Chart")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(ROOT / "docs" / "figures" / "fig_burndown.png", dpi=150)
    plt.close()

    print(f"Saved {OUT}")


if __name__ == "__main__":
    main()
