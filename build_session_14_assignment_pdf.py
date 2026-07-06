"""Build the Session 14 AIML assignment HTML/PDF with code and outputs."""

from __future__ import annotations

import html
import subprocess
import sys
import textwrap
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HTML_FILE = ROOT / "session_14_aiml_assignment_solutions.html"
PDF_FILE = ROOT / "session_14_aiml_assignment_solutions.pdf"
HTML_DESIGN_PDF_FILE = ROOT / "session_14_aiml_assignment_html_design.pdf"

ASSIGNMENTS = [
    {
        "title": "Q1. Array Properties",
        "file": "q14_01_array_properties.py",
        "input": "",
    },
    {
        "title": "Q2. Statistical Methods - Basic",
        "file": "q14_02_statistical_methods_basic.py",
        "input": "",
    },
    {
        "title": "Q3. Statistical Methods on 2D Array",
        "file": "q14_03_statistical_methods_2d.py",
        "input": "",
    },
    {
        "title": "Q4. Reshape",
        "file": "q14_04_reshape.py",
        "input": "",
    },
    {
        "title": "Q5. NumPy Indexing - 1D and 2D",
        "file": "q14_05_numpy_indexing.py",
        "input": "",
    },
    {
        "title": "Q6. Advanced Indexing",
        "file": "q14_06_advanced_indexing.py",
        "input": "",
    },
    {
        "title": "Q7. Arithmetic Operations",
        "file": "q14_07_arithmetic_operations.py",
        "input": "",
    },
    {
        "title": "Q8. Matrix Multiplication",
        "file": "q14_08_matrix_multiplication.py",
        "input": "",
    },
    {
        "title": "Q9. Combined - Properties + Operations + Indexing",
        "file": "q14_09_combined_operations.py",
        "input": "",
    },
    {
        "title": "Q10. Mini Project - Student Performance Analysis",
        "file": "q14_10_student_performance_analysis.py",
        "input": "",
    },
]

STUDENT_DETAILS = {
    "project": "Assignment 14 NumPy",
    "name": "Vaishnavi Dnyanoba Surnar",
    "github": "https://github.com/vaishnavisurnar/assignment14_numpy",
    "domain": "AI/ML",
    "college": "Zeal College Of Polytechnic Pune",
}


def unlocked_pdf_target(path: Path) -> Path:
    """Return a writable PDF path, adding a suffix when an older PDF is open."""
    if not path.exists():
        return path
    try:
        path.unlink()
        return path
    except PermissionError:
        base = ROOT / "session_14_aiml_assignment_solutions_professional.pdf"

    for index in range(1, 100):
        candidate = base if index == 1 else ROOT / f"session_14_aiml_assignment_solutions_professional_{index}.pdf"
        if not candidate.exists():
            return candidate
        try:
            candidate.unlink()
            return candidate
        except PermissionError:
            continue

    return ROOT / "session_14_aiml_assignment_solutions_professional_latest.pdf"


def run_python(file_name: str, input_text: str) -> str:
    """Run an assignment script and return stdout/stderr."""
    completed = subprocess.run(
        [sys.executable, str(ROOT / file_name)],
        input=input_text,
        text=True,
        capture_output=True,
        cwd=ROOT,
        check=False,
    )
    output = completed.stdout
    if completed.stderr:
        output += "\nSTDERR:\n" + completed.stderr
    return output.strip()


def build_html() -> None:
    """Create the printable HTML assignment document."""
    sections: list[str] = []

    for item in ASSIGNMENTS:
        source = (ROOT / item["file"]).read_text(encoding="utf-8").rstrip()
        output = run_python(item["file"], item["input"])

        sections.append(
            f"""
            <article class="question">
              <div class="question-heading">
                <span class="question-mark">#</span>
                <h2>{html.escape(item["title"])}</h2>
              </div>
              <section class="answer-block">
                <h3>Answer Code</h3>
                <pre>{html.escape(source)}</pre>
              </section>
              <section class="output-block">
                <h3>Output</h3>
                <pre>{html.escape(output)}</pre>
              </section>
            </article>
            """
        )

    document = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Assignment 14 NumPy Project File</title>
  <style>
    @page {{
      size: A4;
      margin: 16mm 14mm;
    }}
    * {{
      box-sizing: border-box;
    }}
    body {{
      color: #172033;
      font-family: "Segoe UI", Arial, Helvetica, sans-serif;
      font-size: 14px;
      line-height: 1.5;
      margin: 0;
      background: #f5f7fb;
    }}
    .cover {{
      background: #ffffff;
      border: 1px solid #d8e0eb;
      border-radius: 12px;
      box-shadow: 0 10px 28px rgba(31, 42, 68, 0.10);
      margin: 0 0 18px;
      min-height: 250mm;
      overflow: hidden;
      page-break-after: always;
      position: relative;
    }}
    .cover::before {{
      background: linear-gradient(135deg, #1f3a5f 0%, #24736c 43%, #d99a2b 76%, #b7355c 100%);
      content: "";
      display: block;
      height: 118px;
      width: 100%;
    }}
    .cover-content {{
      padding: 26px 32px 34px;
    }}
    .eyebrow {{
      color: #24736c;
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 1.4px;
      margin: 0 0 10px;
      text-transform: uppercase;
    }}
    .student-card {{
      background: linear-gradient(135deg, #fff7e6 0%, #eef9f7 48%, #f8edf3 100%);
      border: 1px solid #e3d3b5;
      border-radius: 14px;
      box-shadow: 0 10px 24px rgba(31, 42, 68, 0.10);
      margin: 18px 0 22px;
      padding: 20px 22px;
      position: relative;
    }}
    .student-card::before {{
      background: #d99a2b;
      border-radius: 999px;
      content: "";
      height: 62px;
      position: absolute;
      right: 24px;
      top: 18px;
      width: 8px;
    }}
    .student-label {{
      color: #b7355c;
      display: block;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 1.1px;
      text-transform: uppercase;
    }}
    .student-name {{
      color: #16233d;
      display: block;
      font-size: 28px;
      font-weight: 900;
      line-height: 1.12;
      margin-top: 5px;
    }}
    .student-subtitle {{
      color: #40506b;
      display: block;
      font-size: 13px;
      font-weight: 700;
      margin-top: 8px;
    }}
    h1 {{
      color: #16233d;
      font-size: 34px;
      font-weight: 800;
      line-height: 1.12;
      margin: 0 0 18px;
    }}
    h2 {{
      color: #16233d;
      font-size: 20px;
      font-weight: 800;
      line-height: 1.2;
      margin: 0;
    }}
    h3 {{
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 0.5px;
      margin: 0;
      text-transform: uppercase;
    }}
    .details-grid {{
      border: 1px solid #d8e0eb;
      border-radius: 10px;
      margin-top: 24px;
      overflow: hidden;
    }}
    .detail-row {{
      display: grid;
      grid-template-columns: 135px 1fr;
    }}
    .detail-row + .detail-row {{
      border-top: 1px solid #d8e0eb;
    }}
    .detail-label {{
      background: #eef4f7;
      color: #40506b;
      font-size: 13px;
      font-weight: 800;
      padding: 12px 14px;
    }}
    .detail-value {{
      background: #ffffff;
      color: #172033;
      font-size: 14px;
      font-weight: 700;
      padding: 12px 14px;
    }}
    .detail-row:nth-child(1) .detail-label {{
      background: #eaf1ff;
      color: #1f3a5f;
    }}
    .detail-row:nth-child(2) .detail-label {{
      background: #fff3d8;
      color: #8a5d13;
    }}
    .detail-row:nth-child(3) .detail-label {{
      background: #e9f8f5;
      color: #24736c;
    }}
    .detail-row:nth-child(4) .detail-label {{
      background: #f8edf3;
      color: #b7355c;
    }}
    .detail-row:nth-child(5) .detail-label {{
      background: #edf4ff;
      color: #315487;
    }}
    .summary-strip {{
      align-items: center;
      background: #16233d;
      border-radius: 10px;
      color: #ffffff;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 1px;
      margin-top: 28px;
      overflow: hidden;
    }}
    .summary-item {{
      background: rgba(255, 255, 255, 0.08);
      padding: 16px;
    }}
    .summary-label {{
      color: #a8d6d0;
      display: block;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.8px;
      text-transform: uppercase;
    }}
    .summary-value {{
      display: block;
      font-size: 16px;
      font-weight: 800;
      margin-top: 5px;
    }}
    .question {{
      background: #ffffff;
      border: 1px solid #d8e0eb;
      border-radius: 10px;
      box-shadow: 0 8px 22px rgba(31, 42, 68, 0.08);
      margin-bottom: 18px;
      overflow: hidden;
      padding: 18px;
    }}
    .question {{
      break-before: page;
      page-break-before: always;
    }}
    .question-heading {{
      align-items: center;
      border-bottom: 2px solid #e6edf5;
      display: flex;
      gap: 10px;
      margin: 0 0 14px;
      padding-bottom: 12px;
    }}
    .question-mark {{
      align-items: center;
      background: #24736c;
      border-radius: 50%;
      color: #ffffff;
      display: inline-flex;
      flex: 0 0 28px;
      font-size: 17px;
      font-weight: 800;
      height: 28px;
      justify-content: center;
      width: 28px;
    }}
    .answer-block,
    .output-block {{
      border-radius: 8px;
      margin-top: 12px;
      overflow: hidden;
    }}
    .answer-block h3,
    .output-block h3 {{
      color: #ffffff;
      padding: 8px 12px;
    }}
    .answer-block h3 {{
      background: #1f3a5f;
    }}
    .output-block h3 {{
      background: #24736c;
    }}
    a {{
      color: #1f5f9f;
      text-decoration: none;
    }}
    pre {{
      background: #f8fafc;
      border: 1px solid #d8e0eb;
      border-top: 0;
      color: #111827;
      font-family: Consolas, "Courier New", monospace;
      font-size: 10.4px;
      line-height: 1.48;
      margin: 0;
      overflow-wrap: break-word;
      padding: 12px;
      white-space: pre-wrap;
      word-break: break-word;
    }}
    .output-block pre {{
      background: #fbfdfc;
    }}
  </style>
</head>
<body>
  <header class="cover">
    <div class="cover-content">
      <p class="eyebrow">AIML Assignment Submission</p>
      <h1>{html.escape(STUDENT_DETAILS["project"])}</h1>
      <div class="student-card">
        <span class="student-label">Submitted By</span>
        <span class="student-name">{html.escape(STUDENT_DETAILS["name"])}</span>
        <span class="student-subtitle">{html.escape(STUDENT_DETAILS["domain"])} | {html.escape(STUDENT_DETAILS["college"])}</span>
      </div>
      <div class="details-grid">
        <div class="detail-row">
          <div class="detail-label">Project</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["project"])}</div>
        </div>
        <div class="detail-row">
          <div class="detail-label">Name</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["name"])}</div>
        </div>
        <div class="detail-row">
          <div class="detail-label">GitHub Link</div>
          <div class="detail-value"><a href="{html.escape(STUDENT_DETAILS["github"])}">{html.escape(STUDENT_DETAILS["github"])}</a></div>
        </div>
        <div class="detail-row">
          <div class="detail-label">Domain</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["domain"])}</div>
        </div>
        <div class="detail-row">
          <div class="detail-label">College Name</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["college"])}</div>
        </div>
      </div>
      <div class="summary-strip">
        <div class="summary-item">
          <span class="summary-label">Session</span>
          <span class="summary-value">14</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">Topic</span>
          <span class="summary-value">NumPy</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">Questions</span>
          <span class="summary-value">10</span>
        </div>
      </div>
    </div>
  </header>
  {"".join(sections)}
</body>
</html>
"""
    HTML_FILE.write_text(document, encoding="utf-8")


def find_chrome() -> Path | None:
    """Return a local Chromium-based browser path when available."""
    candidates = [
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def build_pdf() -> None:
    """Print the HTML file to PDF using headless Chrome or Edge."""
    browser = find_chrome()
    pdf_target = HTML_DESIGN_PDF_FILE
    if browser is None:
        build_simple_pdf(pdf_target)
        print("Created session_14_aiml_assignment_solutions.html")
        print(f"Created {pdf_target.name} using the fallback PDF writer.")
        return

    profile_dir = ROOT / ".edge-html-pdf-profile"
    profile_dir.mkdir(exist_ok=True)
    pdf_target = unlocked_pdf_target(pdf_target)

    command = [
        str(browser),
        "--headless",
        "--disable-gpu",
        "--disable-background-networking",
        "--disable-extensions",
        "--no-first-run",
        "--no-default-browser-check",
        "--no-pdf-header-footer",
        f"--user-data-dir={profile_dir}",
        f"--print-to-pdf={pdf_target}",
        HTML_FILE.as_uri(),
    ]
    completed = subprocess.run(command, cwd=ROOT, check=False)
    if completed.returncode != 0 or not pdf_target.exists():
        fallback_target = ROOT / "session_14_aiml_assignment_fallback_design.pdf"
        build_simple_pdf(fallback_target)
        print("Browser HTML-to-PDF export failed, so the fallback PDF writer was used.")
    print("Created session_14_aiml_assignment_solutions.html")
    print(f"Created {pdf_target.name}")


def escape_pdf_text(text: str) -> str:
    """Escape a string for use in a PDF text literal."""
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def wrap_for_pdf(text: str, width: int) -> list[str]:
    """Wrap long lines while preserving blank lines and code indentation."""
    wrapped: list[str] = []
    for raw_line in text.splitlines() or [""]:
        if raw_line == "":
            wrapped.append("")
            continue
        line = raw_line.expandtabs(4)
        chunks = textwrap.wrap(
            line,
            width=width,
            replace_whitespace=False,
            drop_whitespace=False,
            break_long_words=True,
            break_on_hyphens=False,
        )
        wrapped.extend(chunks or [""])
    return wrapped


class SimplePdf:
    """Small PDF writer for styled assignment documents."""

    def __init__(self) -> None:
        self.pages: list[list[str]] = []
        self.current: list[str] = []
        self.y = 780.0
        self.add_page()

    def add_page(self) -> None:
        if self.current:
            self.pages.append(self.current)
        self.current = []
        self.y = 780.0
        self.fill_rect(0, 0, 595, 842, (0.965, 0.975, 0.990))

    def fill_rect(self, x: float, y: float, width: float, height: float, color: tuple[float, float, float]) -> None:
        r, g, b = color
        self.current.append(f"{r:.3f} {g:.3f} {b:.3f} rg {x:.2f} {y:.2f} {width:.2f} {height:.2f} re f")

    def stroke_rect(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        color: tuple[float, float, float],
        line_width: float = 1,
    ) -> None:
        r, g, b = color
        self.current.append(
            f"{r:.3f} {g:.3f} {b:.3f} RG {line_width:.2f} w {x:.2f} {y:.2f} {width:.2f} {height:.2f} re S"
        )

    def text(
        self,
        value: str,
        *,
        x: int = 45,
        size: float = 10,
        font: str = "F2",
        color: tuple[float, float, float] = (0.090, 0.125, 0.200),
    ) -> None:
        if self.y < 45:
            self.add_page()
        escaped = escape_pdf_text(value)
        r, g, b = color
        self.current.append(f"BT {r:.3f} {g:.3f} {b:.3f} rg /{font} {size} Tf {x} {self.y:.2f} Td ({escaped}) Tj ET")
        self.y -= size + 4

    def blank(self, amount: float = 10) -> None:
        self.y -= amount
        if self.y < 45:
            self.add_page()

    def finish(self, path: Path) -> None:
        if self.current:
            self.pages.append(self.current)

        objects: list[bytes] = []

        def add_object(data: str | bytes) -> int:
            if isinstance(data, str):
                data = data.encode("latin-1")
            objects.append(data)
            return len(objects)

        catalog_id = add_object("<< /Type /Catalog /Pages 2 0 R >>")
        _ = catalog_id
        pages_id = add_object("")
        font_helvetica_id = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
        font_courier_id = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>")

        page_ids: list[int] = []
        for page in self.pages:
            stream = "\n".join(page).encode("latin-1", errors="replace")
            content_id = add_object(
                b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream"
            )
            page_id = add_object(
                f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 595 842] "
                f"/Resources << /Font << /F1 {font_helvetica_id} 0 R /F2 {font_courier_id} 0 R >> >> "
                f"/Contents {content_id} 0 R >>"
            )
            page_ids.append(page_id)

        kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
        objects[pages_id - 1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("latin-1")

        pdf = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for index, obj in enumerate(objects, start=1):
            offsets.append(len(pdf))
            pdf.extend(f"{index} 0 obj\n".encode("ascii"))
            pdf.extend(obj)
            pdf.extend(b"\nendobj\n")

        xref_offset = len(pdf)
        pdf.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
        pdf.extend(b"0000000000 65535 f \n")
        for offset in offsets[1:]:
            pdf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
        pdf.extend(
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_offset}\n%%EOF\n".encode("ascii")
        )
        path.write_bytes(pdf)


def build_simple_pdf(path: Path = PDF_FILE) -> None:
    """Create a styled A4 PDF when browser printing is unavailable."""
    pdf = SimplePdf()
    navy = (0.095, 0.138, 0.240)
    teal = (0.140, 0.450, 0.420)
    gold = (0.850, 0.600, 0.170)
    rose = (0.715, 0.210, 0.360)
    border = (0.845, 0.880, 0.922)
    white = (1.000, 1.000, 1.000)
    code_bg = (0.972, 0.980, 0.992)

    pdf.fill_rect(42, 56, 511, 720, white)
    pdf.stroke_rect(42, 56, 511, 720, border)
    pdf.fill_rect(42, 684, 170, 92, navy)
    pdf.fill_rect(212, 684, 160, 92, teal)
    pdf.fill_rect(372, 684, 105, 92, gold)
    pdf.fill_rect(477, 684, 76, 92, rose)
    pdf.fill_rect(42, 676, 511, 8, gold)
    pdf.fill_rect(462, 676, 91, 8, rose)

    pdf.y = 632
    pdf.text("AIML ASSIGNMENT SUBMISSION", x=72, size=10, font="F1", color=teal)
    pdf.y = 590
    pdf.text(STUDENT_DETAILS["project"], x=72, size=30, font="F1", color=navy)

    pdf.fill_rect(72, 493, 450, 84, (1.000, 0.972, 0.900))
    pdf.fill_rect(72, 493, 150, 84, (0.925, 0.970, 0.955))
    pdf.fill_rect(510, 508, 8, 54, gold)
    pdf.stroke_rect(72, 493, 450, 84, (0.890, 0.790, 0.610), 0.9)
    pdf.y = 550
    pdf.text("SUBMITTED BY", x=94, size=9, font="F1", color=rose)
    pdf.y = 524
    pdf.text(STUDENT_DETAILS["name"], x=94, size=21, font="F1", color=navy)
    pdf.y = 505
    pdf.text(
        f"{STUDENT_DETAILS['domain']} | {STUDENT_DETAILS['college']}",
        x=94,
        size=9,
        font="F1",
        color=(0.250, 0.315, 0.420),
    )

    detail_rows = [
        ("Project", STUDENT_DETAILS["project"]),
        ("GitHub Link", STUDENT_DETAILS["github"]),
        ("Domain", STUDENT_DETAILS["domain"]),
        ("College Name", STUDENT_DETAILS["college"]),
    ]
    table_x = 72
    table_y = 390
    row_h = 34
    label_colors = [
        (0.918, 0.945, 1.000),
        (0.914, 0.972, 0.960),
        (0.972, 0.929, 0.952),
        (0.930, 0.955, 0.965),
    ]
    label_text_colors = [navy, teal, rose, (0.195, 0.330, 0.530)]
    for index, (label, value) in enumerate(detail_rows):
        y = table_y - (index * row_h)
        pdf.fill_rect(table_x, y, 132, row_h, label_colors[index])
        pdf.fill_rect(table_x + 132, y, 318, row_h, white)
        pdf.stroke_rect(table_x, y, 450, row_h, border, 0.8)
        pdf.current.append(
            f"0.845 0.880 0.922 RG 0.80 w "
            f"{table_x + 132:.2f} {y:.2f} m {table_x + 132:.2f} {y + row_h:.2f} l S"
        )
        pdf.y = y + 12
        pdf.text(label, x=table_x + 12, size=10, font="F1", color=label_text_colors[index])
        pdf.y = y + 12
        value_color = (0.030, 0.300, 0.760) if label == "GitHub Link" else navy
        pdf.text(value, x=table_x + 146, size=10, font="F1", color=value_color)

    pdf.fill_rect(72, 155, 450, 70, navy)
    summary = [("SESSION", "14"), ("TOPIC", "NumPy"), ("QUESTIONS", "10")]
    for index, (label, value) in enumerate(summary):
        x = 72 + index * 150
        if index:
            pdf.fill_rect(x, 155, 1, 70, (0.210, 0.275, 0.395))
        pdf.y = 196
        pdf.text(label, x=x + 18, size=8, font="F1", color=(0.660, 0.840, 0.815))
        pdf.y = 176
        pdf.text(value, x=x + 18, size=16, font="F1", color=white)

    for item in ASSIGNMENTS:
        pdf.add_page()
        source = (ROOT / item["file"]).read_text(encoding="utf-8").rstrip()
        output = run_python(item["file"], item["input"])

        pdf.fill_rect(34, 782, 527, 28, navy)
        pdf.fill_rect(34, 778, 527, 4, gold)
        pdf.y = 791
        pdf.text(item["title"], x=48, size=13, font="F1", color=white)
        pdf.y = 750

        pdf.fill_rect(42, pdf.y - 8, 511, 24, navy)
        pdf.text("ANSWER CODE", x=54, size=9, font="F1", color=white)
        pdf.blank(3)
        pdf.fill_rect(42, 62, 511, pdf.y - 54, code_bg)
        pdf.stroke_rect(42, 62, 511, pdf.y - 54, border, 0.8)
        for line in wrap_for_pdf(source, 92):
            pdf.text(line, x=54, size=8.2, font="F2", color=(0.070, 0.090, 0.125))

        pdf.blank(10)
        if pdf.y < 110:
            pdf.add_page()
        pdf.fill_rect(42, pdf.y - 8, 511, 24, teal)
        pdf.text("OUTPUT", x=54, size=9, font="F1", color=white)
        pdf.blank(3)
        for line in wrap_for_pdf(output, 92):
            pdf.text(line, x=54, size=8.2, font="F2", color=(0.070, 0.090, 0.125))

    pdf.finish(path)


def main() -> None:
    build_html()
    build_pdf()


if __name__ == "__main__":
    main()
