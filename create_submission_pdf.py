from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parent
PDF_PATH = ROOT / "module2_assignments_submission.pdf"
REPO_URL = "https://github.com/awaisiology/ai_eng_bootcamp_asgmt1"


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#17324D"))
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(15 * mm, A4[1] - 10 * mm, "MUHAMMAD AWAIS")
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(A4[0] - 15 * mm, A4[1] - 10 * mm, REPO_URL)
    canvas.setStrokeColor(colors.HexColor("#D8E1EA"))
    canvas.line(15 * mm, A4[1] - 13 * mm, A4[0] - 15 * mm, A4[1] - 13 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#667085"))
    canvas.drawCentredString(A4[0] / 2, 8 * mm, f"Page {doc.page}")
    canvas.restoreState()


def code_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if len(text) > 60000:
        text = text[:60000] + "\n\n# Remainder omitted"
    return text


def build_pdf():
    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=12 * mm,
        rightMargin=12 * mm,
        topMargin=17 * mm,
        bottomMargin=13 * mm,
        title="AI Engineering - Module 2 Assignment Code",
        author="MUHAMMAD AWAIS",
    )

    styles = getSampleStyleSheet()
    title = ParagraphStyle(
        "Title",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=27,
        textColor=colors.HexColor("#17324D"),
        alignment=TA_CENTER,
    )
    subtitle = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#475569"),
        alignment=TA_CENTER,
    )
    heading = ParagraphStyle(
        "Heading",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=18,
        textColor=colors.HexColor("#17324D"),
        spaceBefore=3 * mm,
        spaceAfter=3 * mm,
    )
    code = ParagraphStyle(
        "Code",
        parent=styles["Code"],
        fontName="Courier",
        fontSize=8.5,
        leading=10.5,
        textColor=colors.HexColor("#18212B"),
        backColor=colors.HexColor("#F5F7FA"),
        borderColor=colors.HexColor("#D8E1EA"),
        borderWidth=0.5,
        borderPadding=5,
        wordWrap="CJK",
        splitLongWords=True,
    )

    story = [
        Spacer(1, 22 * mm),
        Paragraph("AI Engineering - Module 2", title),
        Paragraph("Assignment Code Submission", title),
        Spacer(1, 8 * mm),
        Paragraph("MUHAMMAD AWAIS", subtitle),
        Paragraph(REPO_URL, subtitle),
        Spacer(1, 12 * mm),
    ]

    code_files = [
        ("B1 - NumPy Drills", ROOT / "B1_numpy_drills/numpy_drills.py"),
        ("B2 - Pandas Wrangling", ROOT / "B2_pandas_wrangling/wrangling.py"),
        ("B3 - Cleaning Challenge", ROOT / "B3_cleaning_challenge/clean_survey.py"),
        ("B4 - EDA Answers", ROOT / "B4_eda_report/answers.py"),
        ("B5 - Feature Engineering", ROOT / "B5_feature_engineering/features.py"),
        ("Mini-project - Dummy Data", ROOT / "mini_project/generate_dummy_data.py"),
        ("Mini-project - Extraction", ROOT / "mini_project/src/project/extract.py"),
        ("Mini-project - Validation", ROOT / "mini_project/src/project/validate.py"),
        ("Mini-project - Cleaning", ROOT / "mini_project/src/project/clean.py"),
        ("Mini-project - Feature Engineering", ROOT / "mini_project/src/project/features.py"),
        ("Mini-project - Pipeline", ROOT / "mini_project/run_pipeline.py"),
    ]

    for index, (title_text, path) in enumerate(code_files):
        if index > 0:
            story.append(PageBreak())
        story.append(Paragraph(title_text, heading))
        story.append(Preformatted(code_text(path), code))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(PDF_PATH)


if __name__ == "__main__":
    build_pdf()
