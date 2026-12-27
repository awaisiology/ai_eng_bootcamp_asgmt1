from pathlib import Path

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
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parent
PDF_PATH = ROOT / "module2_assignments_submission.pdf"
NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#4F82C5")
PALE = colors.HexColor("#F3F6F9")
TEXT = colors.HexColor("#263442")
GREEN = colors.HexColor("#4C956C")


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#DDE5EC"))
    canvas.line(15 * mm, 14 * mm, A4[0] - 15 * mm, 14 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#6B7785"))
    canvas.drawString(15 * mm, 9 * mm, "AI Engineering | Module 2 Assignments")
    canvas.drawRightString(A4[0] - 15 * mm, 9 * mm, str(doc.page))
    canvas.restoreState()


def mini_charts(output_dir: Path) -> list[Path]:
    data = pd.read_parquet(ROOT / "mini_project/output/features.parquet")
    charts = []

    specifications = [
        ("city", "tip_rate", "Tip Rate by City", "City", "Tip rate (%)", "#4F82C5", "h"),
        ("segment", "tip_rate", "Tip Rate by Customer Segment", "Segment", "Tip rate (%)", "#D66A4B", "v"),
        ("payment_method", "tip_rate", "Tip Rate by Payment Method", "Payment method", "Tip rate (%)", "#4C956C", "h"),
    ]
    for index, (group, value, title, xlabel, ylabel, color, orientation) in enumerate(specifications):
        grouped = data.groupby(group)[value].mean().sort_values()
        fig, ax = plt.subplots(figsize=(8.2, 4.8))
        grouped.plot.barh(ax=ax, color=color) if orientation == "h" else grouped.plot.bar(ax=ax, color=color)
        ax.set_title(title, fontsize=16, fontweight="bold", pad=12)
        ax.set_xlabel(ylabel if orientation == "h" else xlabel)
        ax.set_ylabel(xlabel if orientation == "h" else ylabel)
        ax.grid(axis="x" if orientation == "h" else "y", alpha=0.22)
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        path = output_dir / f"mini_chart_{index + 1}.png"
        fig.savefig(path, dpi=170, bbox_inches="tight")
        plt.close(fig)
        charts.append(path)

    hour = data.groupby("ride_hour")["tip_rate"].mean()
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.plot(hour.index, hour.values, marker="o", linewidth=2.2, color="#F0A24A")
    ax.set_title("Tip Rate by Ride Hour", fontsize=16, fontweight="bold", pad=12)
    ax.set_xlabel("Ride hour")
    ax.set_ylabel("Tip rate (%)")
    ax.grid(alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    path = output_dir / "mini_chart_4.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    charts.append(path)

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.scatter(data["distance_km"], data["tip_pkr"], s=10, alpha=0.06, color="#7262A9")
    ax.set_title("Tip Amount vs Ride Distance", fontsize=16, fontweight="bold", pad=12)
    ax.set_xlabel("Distance (km)")
    ax.set_ylabel("Tip (PKR)")
    ax.grid(alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    path = output_dir / "mini_chart_5.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    charts.append(path)
    return charts


def b4_charts(output_dir: Path) -> list[Path]:
    air = pd.read_csv(ROOT / "B4_eda_report/data/air_quality.csv", parse_dates=["date"])
    charts = []

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    averages = air[air["date"].dt.year.eq(2025)].groupby("city")["pm25"].mean().sort_values()
    averages.plot.barh(ax=ax, color="#4F82C5")
    ax.set_title("Average PM2.5 by City in 2025", fontsize=16, fontweight="bold", pad=12)
    ax.set_xlabel("PM2.5 (µg/m³)")
    ax.set_ylabel("City")
    ax.grid(axis="x", alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    path = output_dir / "b4_chart_1.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    charts.append(path)

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    monthly = air.groupby(air["date"].dt.month)["pm25"].mean()
    ax.plot(monthly.index, monthly.values, marker="o", linewidth=2.2, color="#D66A4B")
    ax.set_title("PM2.5 by Calendar Month", fontsize=16, fontweight="bold", pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("PM2.5 (µg/m³)")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    ax.grid(alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    path = output_dir / "b4_chart_2.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    charts.append(path)

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    readings = air.dropna(subset=["pm25"])
    days = readings.assign(high=readings["pm25"].gt(100)).groupby("city")["high"].mean().mul(100).sort_values()
    days.plot.barh(ax=ax, color="#D66A4B")
    ax.set_title("Share of Days Above 100 µg/m³", fontsize=16, fontweight="bold", pad=12)
    ax.set_xlabel("Share of available days (%)")
    ax.set_ylabel("City")
    ax.grid(axis="x", alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    path = output_dir / "b4_chart_3.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    charts.append(path)

    return charts


def build_pdf():
    assets = ROOT / ".pdf_assets"
    assets.mkdir(exist_ok=True)
    mini = mini_charts(assets)
    b4 = b4_charts(assets)

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=17 * mm,
        title="AI Engineering - Module 2 Assignment Submission",
        author="Muhammad Awais",
    )
    styles = getSampleStyleSheet()
    title = ParagraphStyle("title", parent=styles["Title"], fontName="Helvetica-Bold",
                           fontSize=27, leading=32, textColor=NAVY, alignment=TA_CENTER)
    subtitle = ParagraphStyle("subtitle", parent=styles["Normal"], fontName="Helvetica",
                              fontSize=12, leading=17, textColor=colors.HexColor("#64748B"),
                              alignment=TA_CENTER)
    h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                        fontSize=20, leading=24, textColor=NAVY, spaceAfter=7 * mm)
    h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                        fontSize=12, leading=16, textColor=NAVY, spaceBefore=3 * mm)
    body = ParagraphStyle("body", parent=styles["BodyText"], fontName="Helvetica",
                          fontSize=9.5, leading=14, textColor=TEXT)
    finding = ParagraphStyle("finding", parent=styles["BodyText"], fontName="Helvetica-Bold",
                             fontSize=10, leading=15, textColor=NAVY,
                             backColor=PALE, borderPadding=7)
    small = ParagraphStyle("small", parent=styles["BodyText"], fontName="Helvetica",
                           fontSize=8.5, leading=12, textColor=TEXT)

    story = [
        Spacer(1, 42 * mm),
        Paragraph("AI Engineering", title),
        Paragraph("Module 2 Assignment Submission", title),
        Spacer(1, 10 * mm),
        Paragraph("NumPy • Pandas • Data Cleaning • EDA • Feature Engineering", subtitle),
        Spacer(1, 55 * mm),
        Paragraph("Muhammad Awais", subtitle),
        Paragraph("27 December 2026", subtitle),
        PageBreak(),
        Paragraph("Submission at a Glance", h1),
    ]

    results = [
        ["Assignment", "Status"],
        ["B1 NumPy Drills", "24 tests passed"],
        ["B2 Pandas Wrangling", "13 tests passed"],
        ["B3 Cleaning Challenge", "11 tests passed"],
        ["B4 EDA Report", "9 tests passed"],
        ["B5 Feature Engineering", "24 tests passed"],
        ["Mini-project", "Pipeline verified • 6 tests passed"],
    ]
    table = Table(results, colWidths=[72 * mm, 83 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("LEADING", (0, 0), (-1, -1), 12),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCD7E1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story += [table, Spacer(1, 8 * mm),
              Paragraph("<b>Repository:</b> github.com/awaisiology/ai_eng_bootcamp_asgmt1", body)]

    assignment_sections = [
        ("B1 — NumPy Drills",
         "Implemented vectorized array operations for even numbers, reversal, checkerboards, negatives, row maxima, percentages, distances, outlier clipping, histograms, cosine similarity, softmax, and moving sums.",
         "Key implementation",
         "Uses NumPy indexing and broadcasting only; no Python loops or comprehensions.",
         "All 24 tests pass."),
        ("B2 — Pandas Wrangling",
         "Answered 12 Bazaar Online business questions covering payment shares, order values, customer segments, returns, cities, dates, sales uplift, discounts, unsold products, growth, and customer rankings.",
         "Key implementation",
         "Uses delivered-order filtering, joins, groupby calculations, date periods, pct_change, sorting, and ranking.",
         "All 13 tests pass."),
        ("B3 — Cleaning Challenge",
         "Cleaned timestamps, emails, ages, cities, spending, satisfaction, recommendations, exact duplicates, and repeat respondents.",
         "Key implementation",
         "Combines format-aware parsing, alias mapping, range guards, and latest-timestamp deduplication.",
         "All 11 tests pass."),
        ("B5 — Feature Engineering",
         "Removed the leak and ID, created five house features, logged the target, split 80/20, and fitted a training-only numeric/categorical preprocessor.",
         "Key implementation",
         "Median and most-frequent imputation, standard scaling, and one-hot encoding with unknown-category safety.",
         "All 24 tests pass."),
    ]
    for title_text, summary, label, implementation, status in assignment_sections:
        story += [PageBreak(), Paragraph(title_text, h1), Paragraph(summary, body),
                  Spacer(1, 5 * mm), Paragraph(label, h2),
                  Paragraph(implementation, body), Spacer(1, 5 * mm),
                  Paragraph(status, finding)]

    story += [PageBreak(), Paragraph("B4 — EDA Report", h1),
              Paragraph("The report answers five air-quality questions using 2024–2025 daily readings from Lahore, Karachi, Islamabad, and Peshawar.", body),
              Spacer(1, 5 * mm)]
    for chart, caption in zip(
        b4,
        [
            "Finding: Lahore had the highest 2025 average PM2.5 at 124.5 µg/m³.",
            "Finding: December had the highest average PM2.5 at 134.3 µg/m³.",
            "Finding: Lahore exceeded 100 µg/m³ on 64.6% of available days.",
        ],
    ):
        story += [Image(str(chart), width=165 * mm, height=96 * mm),
                  Spacer(1, 3 * mm), Paragraph(caption, finding), PageBreak()]

    story.append(Paragraph("B4 — Correlation and Year-over-Year Change", h1))
    story.append(Paragraph("Additional findings", h2))
    story.append(Paragraph("• Lahore’s temperature-PM2.5 correlation was -0.75.", body))
    story.append(Paragraph("• Lahore’s November average PM2.5 decreased 3.2% from 2024 to 2025.", body))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("Limitations", h2))
    story.append(Paragraph("The source data are synthetic, readings contain missing sensor values, and correlations do not establish causation.", body))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("All 9 B4 tests pass.", finding))

    story += [PageBreak(), Paragraph("Mini-project — Synthetic Ride-Tip Analysis", h1),
              Paragraph("A complete pipeline joins 3,000 synthetic customers to 15,000 ride records, validates and cleans the data, engineers features, and writes two Parquet outputs.", body)]
    story += [Spacer(1, 5 * mm),
              Table([
                  ["Data", "3,000 customers × 15,000 rides"],
                  ["Join", "customer_id"],
                  ["Pipeline", "extract → validate → clean → features → save"],
                  ["Validation", "6 pytest tests passed"],
              ], colWidths=[40 * mm, 115 * mm],
              style=TableStyle([
                  ("BACKGROUND", (0, 0), (0, -1), PALE),
                  ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCD7E1")),
                  ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                  ("FONTSIZE", (0, 0), (-1, -1), 9),
                  ("TOPPADDING", (0, 0), (-1, -1), 7),
                  ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
              ]))]

    mini_titles = [
        "Average Tip Rate by City",
        "Average Tip Rate by Customer Segment",
        "Average Tip Rate by Payment Method",
        "Average Tip Rate by Ride Hour",
        "Tip Amount versus Ride Distance",
    ]
    mini_findings = [
        "Peshawar averaged 11.26% tips, 0.24 points above Lahore.",
        "Business customers averaged 15.11% tips, 6.97 points above students.",
        "Card rides averaged 12.77% tips, 3.47 points above cash rides.",
        "Hour 22 had the highest average at 12.41%, versus 10.68% at hour 14.",
        "Distance and tip amount had a 0.72 synthetic correlation; this is not causal.",
    ]
    for chart, title_text, finding_text in zip(mini, mini_titles, mini_findings):
        story += [PageBreak(), Paragraph(title_text, h1),
                  Image(str(chart), width=165 * mm, height=96 * mm),
                  Spacer(1, 3 * mm), Paragraph(finding_text, finding)]

    story += [PageBreak(), Paragraph("Mini-project Limitations", h1),
              Paragraph("• The data are synthetic and do not represent real ride-hailing behavior.", body),
              Paragraph("• The generator uses simplified rules, so relationships follow those rules.", body),
              Paragraph("• Associations do not establish causation.", body),
              Spacer(1, 8 * mm), Paragraph("Final Deliverables", h1),
              Paragraph("✓ Completed PDF submission", body),
              Paragraph("✓ B1–B5 source code and tests", body),
              Paragraph("✓ B2 memo, B3 decisions, and B5 feature notes", body),
              Paragraph("✓ Mini-project data, pipeline, tests, and notebook", body),
              Spacer(1, 8 * mm),
              Paragraph("Full source code is available in the GitHub repository.", finding)]

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(PDF_PATH)


if __name__ == "__main__":
    build_pdf()
