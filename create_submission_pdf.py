from pathlib import Path
import textwrap

import matplotlib.pyplot as plt
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parent
PDF_PATH = ROOT / "module2_assignments_submission.pdf"

TEST_RESULTS = [
    ("B1 NumPy Drills", "24 tests passed"),
    ("B2 Pandas Wrangling", "13 tests passed"),
    ("B3 Cleaning Challenge", "11 tests passed"),
    ("B4 EDA Report", "9 tests passed"),
    ("B5 Feature Engineering", "24 tests passed"),
    ("Mini-project", "6 tests passed"),
]


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#5C6470"))
    canvas.drawString(18 * mm, 10 * mm, "AI Engineering - Module 2 Assignments")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def make_mini_charts(output_dir: Path) -> list[Path]:
    data = pd.read_parquet(ROOT / "mini_project/output/features.parquet")
    chart_paths = []

    fig, ax = plt.subplots(figsize=(8, 4.5))
    city_tip = data.groupby("city")["tip_rate"].mean().sort_values()
    city_tip.plot.barh(ax=ax, color="#5B8FF9")
    ax.set(title="Average Tip Rate by City", xlabel="Tip rate (%)", ylabel="City")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    path = output_dir / "mini_city_tip.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    chart_paths.append(path)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    segment_tip = data.groupby("segment")["tip_rate"].mean().sort_values()
    segment_tip.plot.bar(ax=ax, color="#E45756")
    ax.set(title="Average Tip Rate by Customer Segment", xlabel="Segment", ylabel="Tip rate (%)")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = output_dir / "mini_segment_tip.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    chart_paths.append(path)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    payment_tip = data.groupby("payment_method")["tip_rate"].mean().sort_values()
    payment_tip.plot.barh(ax=ax, color="#54A24B")
    ax.set(title="Average Tip Rate by Payment Method", xlabel="Tip rate (%)", ylabel="Payment method")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    path = output_dir / "mini_payment_tip.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    chart_paths.append(path)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    hour_tip = data.groupby("ride_hour")["tip_rate"].mean()
    hour_tip.plot(ax=ax, marker="o", markersize=3, color="#F58518")
    ax.set(title="Average Tip Rate by Ride Hour", xlabel="Ride hour", ylabel="Tip rate (%)")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    path = output_dir / "mini_hour_tip.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    chart_paths.append(path)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(data["distance_km"], data["tip_pkr"], s=8, alpha=0.08, color="#7262A9")
    ax.set(title="Tip Amount versus Ride Distance", xlabel="Distance (km)", ylabel="Tip (PKR)")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    path = output_dir / "mini_distance_tip.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    chart_paths.append(path)
    plt.close(fig)

    return chart_paths


def code_for(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if len(text) > 26000:
        text = text[:26000] + "\n\n... remainder omitted ..."
    return text


def build_pdf() -> None:
    import importlib.util

    spec = importlib.util.find_spec("reportlab")
    if spec is None:
        raise RuntimeError("reportlab is not installed")

    temp_dir = ROOT / ".pdf_assets"
    temp_dir.mkdir(exist_ok=True)
    charts = make_mini_charts(temp_dir)

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
        title="Module 2 Assignments Submission",
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "SubmissionTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=29,
        textColor=colors.HexColor("#172B4D"),
        alignment=TA_CENTER,
        spaceAfter=12 * mm,
    )
    heading = styles["Heading1"]
    heading.textColor = colors.HexColor("#172B4D")
    body = styles["BodyText"]
    body.fontName = "Helvetica"
    body.fontSize = 9.5
    body.leading = 13
    code_style = ParagraphStyle(
        "Code",
        parent=styles["Code"],
        fontName="Courier",
        fontSize=6.4,
        leading=8,
        textColor=colors.HexColor("#20242A"),
        backColor=colors.HexColor("#F5F7FA"),
        borderPadding=4,
        splitLongWords=True,
    )

    story = [
        Spacer(1, 35 * mm),
        Paragraph("AI Engineering - Module 2", title_style),
        Paragraph("Assignments Submission", title_style),
        Spacer(1, 18 * mm),
        Paragraph("<b>Deliverables:</b> B1-B5 implementations, reports, and mini-project", styles["Heading2"]),
        Spacer(1, 80 * mm),
        Paragraph("Prepared 27 December 2026", styles["Normal"]),
        PageBreak(),
        Paragraph("Contents", heading),
    ]

    contents = [
        "1. Test Summary",
        "2. B1 - NumPy Drills",
        "3. B2 - Pandas Wrangling",
        "4. B3 - Cleaning Challenge",
        "5. B4 - EDA Report",
        "6. B5 - Feature Engineering",
        "7. Mini-project",
    ]
    for item in contents:
        story.append(Paragraph(item, body))

    story += [PageBreak(), Paragraph("1. Test Summary", heading)]
    table_data = [["Assignment", "Result"]] + TEST_RESULTS
    table = Table(table_data, colWidths=[70 * mm, 70 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172B4D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#BCC4CE")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F7FA")]),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(table)

    assignments = [
        (
            "2. B1 - NumPy Drills",
            "Vectorized NumPy operations covering array creation, indexing, broadcasting, distance calculations, clipping, histograms, cosine similarity, softmax, and moving sums.",
            ROOT / "B1_numpy_drills/numpy_drills.py",
        ),
        (
            "3. B2 - Pandas Wrangling",
            "Twelve business analytics functions using delivered-order filters, joins, groupby operations, date calculations, anti-joins, and ranking.",
            ROOT / "B2_pandas_wrangling/wrangling.py",
        ),
        (
            "4. B3 - Cleaning Challenge",
            "Timestamp, email, age, city, spend, satisfaction, recommendation, and duplicate-response cleaning for the survey dataset.",
            ROOT / "B3_cleaning_challenge/clean_survey.py",
        ),
        (
            "5. B4 - EDA Report",
            "Five numerical answers for air-quality analysis plus a notebook containing charts, findings, and limitations.",
            ROOT / "B4_eda_report/answers.py",
        ),
        (
            "6. B5 - Feature Engineering",
            "Leakage removal, engineered house features, target transformation, train/test splitting, and a fitted training-only preprocessor.",
            ROOT / "B5_feature_engineering/features.py",
        ),
    ]

    for heading_text, summary, code_path in assignments:
        story += [PageBreak(), Paragraph(heading_text, heading), Paragraph(summary, body), Spacer(1, 3 * mm)]
        if code_path.exists():
            story.append(Preformatted(code_for(code_path), code_style))

    story += [PageBreak(), Paragraph("7. Mini-project", heading)]
    story.append(Paragraph(
        "Question: Which ride and customer characteristics are associated with larger tips in synthetic Pakistani ride-hailing data?",
        body,
    ))
    story.append(Spacer(1, 3 * mm))
    mini_summary = [
        ["Item", "Value"],
        ["Customers", "3,000 synthetic customers"],
        ["Rides", "15,000 synthetic rides"],
        ["Join key", "customer_id"],
        ["Pipeline outputs", "output/clean.parquet and output/features.parquet"],
        ["Tests", "6 passed"],
    ]
    mini_table = Table(mini_summary, colWidths=[55 * mm, 95 * mm])
    mini_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172B4D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#BCC4CE")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F7FA")]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(mini_table)

    mini_code_files = [
        ROOT / "mini_project/generate_dummy_data.py",
        ROOT / "mini_project/src/project/extract.py",
        ROOT / "mini_project/src/project/validate.py",
        ROOT / "mini_project/src/project/clean.py",
        ROOT / "mini_project/src/project/features.py",
    ]
    for code_path in mini_code_files:
        story += [PageBreak(), Paragraph(code_path.relative_to(ROOT).as_posix(), heading)]
        story.append(Preformatted(code_for(code_path), code_style))

    chart_titles = [
        "Average Tip Rate by City",
        "Average Tip Rate by Customer Segment",
        "Average Tip Rate by Payment Method",
        "Average Tip Rate by Ride Hour",
        "Tip Amount versus Ride Distance",
    ]
    findings = [
        "Peshawar averaged 11.26% tips, 0.24 percentage points above Lahore's 11.02%.",
        "Business customers averaged 15.11% tips, 6.97 points above students at 8.13%.",
        "Card rides averaged 12.77% tips, 3.47 points above cash rides at 9.30%.",
        "Hour 22 had the highest average tip rate at 12.41%, 1.73 points above hour 14.",
        "Distance and tip amount had a 0.72 synthetic correlation; this is not causal evidence.",
    ]
    for chart, title, finding in zip(charts, chart_titles, findings):
        story += [PageBreak(), Paragraph(title, heading), Image(str(chart), width=165 * mm, height=93 * mm),
                  Spacer(1, 4 * mm), Paragraph(f"<b>Finding:</b> {finding}", body)]

    story += [
        PageBreak(),
        Paragraph("Mini-project Limitations", heading),
        Paragraph("1. The data are synthetic and do not represent real ride-hailing behavior.", body),
        Paragraph("2. The generator used simple rules, so observed relationships follow those rules.", body),
        Paragraph("3. Associations do not establish causation and omit real-world factors.", body),
        PageBreak(),
        Paragraph("Submission Checklist", heading),
        Paragraph("PDF document: completed", body),
        Paragraph("B1-B5 implementations: completed", body),
        Paragraph("B2 memo, B3 decisions, B5 feature notes: completed", body),
        Paragraph("Mini-project pipeline, data, tests, and EDA: completed", body),
    ]

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(PDF_PATH)


if __name__ == "__main__":
    build_pdf()
