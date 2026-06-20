from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Sequence

try:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
    from pptx.enum.text import PP_ALIGN
    from pptx.util import Inches, Pt
except ImportError as exc:
    raise SystemExit(
        "python-pptx is required. Install it with: pip install python-pptx"
    ) from exc


WHITE = (255, 255, 255)
CARD_FILL = (255, 255, 255)


@dataclass(frozen=True)
class Theme:
    name: str
    background: tuple[int, int, int]
    surface: tuple[int, int, int]
    accent: tuple[int, int, int]
    accent_soft: tuple[int, int, int]
    title: tuple[int, int, int]
    body: tuple[int, int, int]
    muted: tuple[int, int, int]


THEMES = {
    "graphite": Theme(
        name="Graphite",
        background=(245, 243, 239),
        surface=(31, 41, 55),
        accent=(208, 110, 64),
        accent_soft=(240, 208, 187),
        title=(25, 30, 36),
        body=(68, 75, 85),
        muted=(120, 127, 136),
    ),
    "emerald": Theme(
        name="Emerald",
        background=(242, 247, 243),
        surface=(27, 71, 62),
        accent=(225, 130, 52),
        accent_soft=(208, 231, 223),
        title=(24, 45, 40),
        body=(69, 86, 80),
        muted=(112, 130, 123),
    ),
    "sunrise": Theme(
        name="Sunrise",
        background=(251, 248, 241),
        surface=(39, 56, 77),
        accent=(219, 146, 58),
        accent_soft=(245, 221, 182),
        title=(31, 37, 48),
        body=(79, 84, 92),
        muted=(128, 132, 138),
    ),
}


def rgb(color: tuple[int, int, int]) -> RGBColor:
    return RGBColor(*color)


def make_parser() -> argparse.ArgumentParser:
    today = date.today()
    parser = argparse.ArgumentParser(
        description="Create a fresh IMS presentation deck with a distinct design."
    )
    parser.add_argument(
        "--output",
        default=f"IMS_Project_Presentation_{today:%Y%m%d}.pptx",
        help="Output PowerPoint file name.",
    )
    parser.add_argument(
        "--presented-by",
        default="Your Name",
        help="Presenter name shown on the title slide.",
    )
    parser.add_argument(
        "--organization",
        default="Academic Project Demonstration",
        help="Institution, college, or project context line.",
    )
    parser.add_argument(
        "--mentor",
        default="",
        help="Optional guide or mentor name.",
    )
    parser.add_argument(
        "--theme",
        choices=sorted(THEMES),
        default="graphite",
        help="Visual theme for the deck.",
    )
    parser.add_argument(
        "--tag",
        default=f"Deck refresh generated on {today:%d %B %Y}",
        help="Short uniqueness label displayed in the deck footer.",
    )
    return parser


def create_presentation() -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def set_background(slide, color: tuple[int, int, int]) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(color)


def add_shape(
    slide,
    shape_type,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color: tuple[int, int, int],
    line_color: tuple[int, int, int] | None = None,
):
    shape = slide.shapes.add_shape(
        shape_type,
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill_color)
    shape.line.color.rgb = rgb(line_color or fill_color)
    return shape


def add_text(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    font_size: int,
    color: tuple[int, int, int],
    *,
    bold: bool = False,
    align=PP_ALIGN.LEFT,
):
    box = slide.shapes.add_textbox(
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height),
    )
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.font.size = Pt(font_size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = rgb(color)
    paragraph.alignment = align
    return box


def add_bullets(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    items: Sequence[str],
    font_size: int,
    color: tuple[int, int, int],
    *,
    prefix: str = "- ",
):
    box = slide.shapes.add_textbox(
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height),
    )
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True

    for index, item in enumerate(items):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = f"{prefix}{item}" if prefix else item
        paragraph.font.size = Pt(font_size)
        paragraph.font.color.rgb = rgb(color)
        paragraph.space_after = Pt(9)

    return box


def add_header(slide, theme: Theme, title: str, section_label: str, footer: str) -> None:
    add_shape(slide, MSO_AUTO_SHAPE_TYPE.RECTANGLE, 0, 0, 13.333, 0.13, theme.accent)
    add_shape(slide, MSO_AUTO_SHAPE_TYPE.RECTANGLE, 0, 0.13, 13.333, 0.87, theme.surface)
    add_text(slide, 0.65, 0.23, 3.8, 0.2, section_label, 11, theme.accent_soft, bold=True)
    add_text(slide, 0.65, 0.45, 8.6, 0.35, title, 26, WHITE, bold=True)
    add_shape(slide, MSO_AUTO_SHAPE_TYPE.RECTANGLE, 0.6, 7.03, 12.1, 0.03, theme.accent_soft)
    add_text(slide, 0.65, 7.08, 12.0, 0.2, footer, 10, theme.muted)


def add_panel(slide, theme: Theme, left: float, top: float, width: float, height: float):
    return add_shape(
        slide,
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
        left,
        top,
        width,
        height,
        CARD_FILL,
        theme.accent_soft,
    )


def add_panel_title(
    slide,
    theme: Theme,
    left: float,
    top: float,
    width: float,
    text: str,
) -> None:
    add_text(slide, left, top, width, 0.3, text, 18, theme.title, bold=True)


def add_card(
    slide,
    theme: Theme,
    left: float,
    top: float,
    width: float,
    height: float,
    title: str,
    lines: Sequence[str],
) -> None:
    add_panel(slide, theme, left, top, width, height)
    add_text(slide, left + 0.2, top + 0.2, width - 0.4, 0.4, title, 17, theme.title, bold=True)
    add_shape(
        slide,
        MSO_AUTO_SHAPE_TYPE.RECTANGLE,
        left + 0.2,
        top + 0.68,
        0.7,
        0.05,
        theme.accent,
    )
    add_bullets(
        slide,
        left + 0.2,
        top + 0.88,
        width - 0.35,
        height - 1.0,
        lines,
        12,
        theme.body,
        prefix="",
    )


def add_title_slide(prs: Presentation, theme: Theme, args: argparse.Namespace) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.surface)

    add_shape(slide, MSO_AUTO_SHAPE_TYPE.RECTANGLE, 0, 0, 0.38, 7.5, theme.accent)
    add_shape(slide, MSO_AUTO_SHAPE_TYPE.RECTANGLE, 0.38, 0, 0.12, 7.5, theme.accent_soft)
    add_shape(slide, MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, 8.7, 0.7, 3.8, 1.4, theme.accent_soft)
    add_text(slide, 0.9, 0.8, 3.4, 0.25, "ACADEMIC PROJECT PRESENTATION", 12, theme.accent_soft, bold=True)
    add_text(slide, 0.9, 1.45, 8.0, 1.4, "Institution Management System", 28, WHITE, bold=True)
    add_text(
        slide,
        0.9,
        2.75,
        7.4,
        0.7,
        "A Python and MySQL based platform for academic operations, records, and reporting.",
        16,
        theme.accent_soft,
    )

    add_panel(slide, theme, 0.9, 4.0, 5.1, 1.5)
    add_text(slide, 1.15, 4.2, 1.7, 0.25, "Presented by", 13, theme.muted, bold=True)
    add_text(slide, 1.15, 4.48, 4.2, 0.35, args.presented_by, 21, theme.title, bold=True)
    add_text(slide, 1.15, 4.95, 4.2, 0.3, args.organization, 13, theme.body)

    add_panel(slide, theme, 6.25, 4.0, 6.05, 1.5)
    add_text(slide, 6.5, 4.2, 2.0, 0.25, "Deck details", 13, theme.muted, bold=True)
    mentor_line = args.mentor if args.mentor else "Mentor not specified"
    add_text(slide, 6.5, 4.48, 5.2, 0.25, f"Guide: {mentor_line}", 14, theme.body)
    add_text(slide, 6.5, 4.8, 5.2, 0.25, args.tag, 14, theme.body)
    add_text(slide, 6.5, 5.12, 5.2, 0.25, f"Theme: {theme.name}", 14, theme.body)

    add_text(slide, 0.9, 6.6, 5.0, 0.25, date.today().strftime("%d %B %Y"), 12, theme.accent_soft)


def add_split_slide(
    prs: Presentation,
    theme: Theme,
    title: str,
    section_label: str,
    footer: str,
    left_title: str,
    left_items: Sequence[str],
    right_title: str,
    right_items: Sequence[str],
) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, title, section_label, footer)

    add_panel(slide, theme, 0.7, 1.45, 5.95, 5.1)
    add_panel(slide, theme, 6.85, 1.45, 5.8, 5.1)

    add_panel_title(slide, theme, 0.95, 1.72, 4.8, left_title)
    add_bullets(slide, 0.95, 2.15, 5.0, 4.0, left_items, 15, theme.body)

    add_panel_title(slide, theme, 7.1, 1.72, 4.8, right_title)
    add_bullets(slide, 7.1, 2.15, 4.9, 4.0, right_items, 15, theme.body)


def add_module_grid_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Core Functional Modules", "SYSTEM COVERAGE", footer)

    cards = [
        ("Student Records", ["Admission details", "Contact data and batch mapping"]),
        ("Course and Batch", ["Course catalog", "Batch timing and faculty assignment"]),
        ("Faculty and Users", ["Staff profiles", "Login roles and permissions"]),
        ("Attendance", ["Daily marking", "Summaries and date wise reports"]),
        ("Fees", ["Fee setup", "Payments and pending balance tracking"]),
        ("Certificates", ["Issued documents", "Follow-up records and status"]),
    ]

    positions = [
        (0.65, 1.45),
        (4.57, 1.45),
        (8.49, 1.45),
        (0.65, 4.02),
        (4.57, 4.02),
        (8.49, 4.02),
    ]

    for (title, lines), (left, top) in zip(cards, positions):
        add_card(slide, theme, left, top, 3.6, 2.15, title, lines)


def add_workflow_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Operational Workflow", "PROCESS FLOW", footer)

    steps = [
        ("Admission", ["Collect student details", "Choose course"]),
        ("Enrollment", ["Assign batch", "Create fee record"]),
        ("Delivery", ["Faculty handles classes", "Attendance is marked"]),
        ("Tracking", ["Payments updated", "Follow-ups recorded"]),
        ("Reporting", ["Admin reviews reports", "Certificates issued"]),
    ]

    start_left = 0.45
    top = 2.0
    step_width = 2.18
    arrow_width = 0.28

    for index, (title, lines) in enumerate(steps):
        left = start_left + index * (step_width + arrow_width)
        add_card(slide, theme, left, top, step_width, 2.45, title, lines)
        if index < len(steps) - 1:
            add_shape(
                slide,
                MSO_AUTO_SHAPE_TYPE.CHEVRON,
                left + step_width + 0.04,
                2.78,
                0.18,
                0.55,
                theme.accent,
            )

    add_text(
        slide,
        0.8,
        5.35,
        11.8,
        0.6,
        "The workflow keeps operations connected from admission to reporting so data does not have to be re-entered in multiple places.",
        14,
        theme.body,
    )


def add_role_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Role Based Access Control", "USER ACCESS", footer)

    roles = [
        (
            "Admin",
            [
                "Full access to academic and financial modules",
                "Can create users and review reports",
            ],
        ),
        (
            "Faculty",
            [
                "Views assigned batches and student information",
                "Marks attendance and checks class data",
            ],
        ),
        (
            "Receptionist",
            [
                "Supports admissions, follow-ups, and fee collection",
                "Handles student search and registration tasks",
            ],
        ),
    ]

    positions = [0.65, 4.47, 8.29]
    for (title, lines), left in zip(roles, positions):
        add_card(slide, theme, left, 2.0, 3.4, 2.95, title, lines)

    add_text(
        slide,
        0.8,
        5.45,
        11.8,
        0.6,
        "Different menus keep each user focused on the tasks that match their responsibility.",
        14,
        theme.body,
    )


def add_architecture_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Layered System Architecture", "DESIGN VIEW", footer)

    layers = [
        ("Presentation Layer", "CLI menus for admin, faculty, and receptionist users"),
        ("Service Layer", "Validation, workflows, fee handling, and reporting logic"),
        ("Models and Data Access", "Entity definitions, SQL calls, and connection helpers"),
        ("MySQL Database", "Persistent storage across linked operational tables"),
    ]

    top_positions = [1.55, 2.55, 3.55, 4.55]
    widths = [7.1, 6.3, 5.5, 4.7]

    for (title, body), top, width in zip(layers, top_positions, widths):
        left = (13.333 - width) / 2
        add_shape(
            slide,
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            left,
            top,
            width,
            0.72,
            theme.surface,
            theme.surface,
        )
        add_text(slide, left + 0.25, top + 0.1, width - 0.5, 0.23, title, 18, WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, left + 0.25, top + 0.36, width - 0.5, 0.22, body, 11, theme.accent_soft, align=PP_ALIGN.CENTER)
        if top != top_positions[-1]:
            add_shape(
                slide,
                MSO_AUTO_SHAPE_TYPE.CHEVRON,
                6.48,
                top + 0.74,
                0.35,
                0.34,
                theme.accent,
            )

    add_panel(slide, theme, 9.35, 1.65, 3.0, 3.4)
    add_panel_title(slide, theme, 9.6, 1.95, 2.2, "Why it works")
    add_bullets(
        slide,
        9.6,
        2.35,
        2.3,
        2.3,
        [
            "Clean separation of concerns",
            "Reusable service functions",
            "Easier debugging and extension",
            "Consistent database operations",
        ],
        12,
        theme.body,
    )


def add_database_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Database Design Snapshot", "DATA MODEL", footer)

    groups = [
        ("Master Data", ["users", "courses", "faculty", "batches"]),
        ("Student Data", ["students", "followups", "certificates"]),
        ("Tracking Data", ["attendance", "fees", "fee_transactions"]),
        ("Relationships", ["course_id links", "batch assignment", "student references"]),
    ]

    positions = [(0.7, 1.8), (3.85, 1.8), (7.0, 1.8), (10.15, 1.8)]
    for (title, lines), (left, top) in zip(groups, positions):
        add_card(slide, theme, left, top, 2.5, 2.75, title, lines)

    add_panel(slide, theme, 0.95, 5.0, 11.45, 1.05)
    add_text(
        slide,
        1.2,
        5.28,
        10.8,
        0.42,
        "The schema is designed so academic, attendance, and financial records stay connected and easy to query for reports.",
        15,
        theme.body,
        align=PP_ALIGN.CENTER,
    )


def add_quality_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Reliability, Validation, and Reporting", "QUALITY CONTROLS", footer)

    add_panel(slide, theme, 0.7, 1.55, 7.6, 4.8)
    add_panel_title(slide, theme, 0.95, 1.82, 4.5, "Built-in safeguards")
    add_bullets(
        slide,
        0.95,
        2.2,
        6.9,
        3.8,
        [
            "Numeric, email, and required-field checks reduce bad data entry.",
            "Record existence is verified before update and delete actions.",
            "Database connection errors are caught and reported clearly.",
            "Formatted views improve attendance and fee tracking readability.",
            "Service modules keep business rules consistent across menus.",
        ],
        15,
        theme.body,
    )

    metrics = [
        ("10", "Database tables"),
        ("9+", "Service areas"),
        ("3", "Primary user roles"),
        ("1", "Unified system"),
    ]
    metric_tops = [1.75, 2.8, 3.85, 4.9]

    for (value, label), top in zip(metrics, metric_tops):
        add_shape(
            slide,
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            9.1,
            top,
            3.3,
            0.82,
            theme.surface,
            theme.surface,
        )
        add_text(slide, 9.35, top + 0.13, 0.9, 0.25, value, 22, WHITE, bold=True)
        add_text(slide, 10.15, top + 0.18, 1.9, 0.25, label, 13, theme.accent_soft)


def add_setup_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Setup and Demo Flow", "RUNBOOK", footer)

    steps = [
        "Install Python and required packages.",
        "Create the MySQL database and run CREATION_OF_TABLE.sql.",
        "Update connection settings inside database/db.py.",
        "Run python main.py and create or log in as a user.",
        "Show admin, faculty, and receptionist journeys in the demo.",
    ]

    for index, step in enumerate(steps, start=1):
        top = 1.45 + (index - 1) * 1.02
        add_shape(
            slide,
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            0.95,
            top,
            0.72,
            0.62,
            theme.accent,
            theme.accent,
        )
        add_text(slide, 1.18, top + 0.14, 0.22, 0.2, str(index), 16, WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_panel(slide, theme, 1.9, top, 10.4, 0.62)
        add_text(slide, 2.15, top + 0.14, 9.7, 0.24, step, 14, theme.body)


def add_roadmap_slide(prs: Presentation, theme: Theme, footer: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.background)
    add_header(slide, theme, "Current Value and Future Roadmap", "CLOSING INSIGHT", footer)

    add_panel(slide, theme, 0.7, 1.55, 5.95, 4.9)
    add_panel(slide, theme, 6.85, 1.55, 5.8, 4.9)

    add_panel_title(slide, theme, 0.95, 1.85, 4.6, "What already works well")
    add_bullets(
        slide,
        0.95,
        2.25,
        4.95,
        3.8,
        [
            "Clear separation of models, services, and menus",
            "Role-based access for daily operations",
            "Integrated admission, attendance, and fee workflows",
            "Readable output formatting for reports",
        ],
        15,
        theme.body,
    )

    add_panel_title(slide, theme, 7.1, 1.85, 4.6, "Suggested next version")
    add_bullets(
        slide,
        7.1,
        2.25,
        4.8,
        3.8,
        [
            "Add a GUI or web dashboard",
            "Introduce analytics and visual reports",
            "Strengthen security with hashed passwords",
            "Enable notifications and external API integration",
        ],
        15,
        theme.body,
    )


def add_closing_slide(prs: Presentation, theme: Theme, args: argparse.Namespace) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, theme.surface)

    add_shape(slide, MSO_AUTO_SHAPE_TYPE.RECTANGLE, 0, 0, 13.333, 0.2, theme.accent)
    add_shape(slide, MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, 1.1, 1.4, 11.0, 4.2, theme.surface, theme.accent_soft)
    add_text(slide, 1.5, 2.0, 10.2, 0.5, "Thank You", 30, WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(
        slide,
        1.8,
        2.8,
        9.7,
        0.6,
        "Institution Management System",
        20,
        theme.accent_soft,
        bold=True,
        align=PP_ALIGN.CENTER,
    )
    add_text(
        slide,
        1.8,
        3.45,
        9.7,
        0.6,
        "Prepared by " + args.presented_by,
        16,
        theme.accent_soft,
        align=PP_ALIGN.CENTER,
    )
    add_text(
        slide,
        1.8,
        4.0,
        9.7,
        0.6,
        args.tag,
        14,
        theme.accent_soft,
        align=PP_ALIGN.CENTER,
    )
    add_text(
        slide,
        1.8,
        6.55,
        9.7,
        0.35,
        "Generated from create_presentation.py",
        11,
        theme.accent_soft,
        align=PP_ALIGN.CENTER,
    )


def build_deck(prs: Presentation, args: argparse.Namespace) -> None:
    theme = THEMES[args.theme]
    footer = f"{args.tag} | Theme: {theme.name}"

    prs.core_properties.title = "Institution Management System Presentation"
    prs.core_properties.author = args.presented_by
    prs.core_properties.subject = "IMS project presentation deck"
    prs.core_properties.comments = "Fresh presentation deck generated from the local Python script."

    add_title_slide(prs, theme, args)
    add_split_slide(
        prs,
        theme,
        "Why This Project Matters",
        "PROJECT CONTEXT",
        footer,
        "Operational challenge",
        [
            "Admissions, batches, attendance, and fees are often managed in separate places.",
            "Manual hand-offs slow reporting and increase the chance of data errors.",
            "Institutes need one system to keep academic operations connected.",
        ],
        "Project goals",
        [
            "Centralize student, faculty, course, and batch data.",
            "Support day-to-day operations through role based access.",
            "Improve accuracy with validation, exception handling, and reports.",
        ],
    )
    add_split_slide(
        prs,
        theme,
        "Solution Snapshot",
        "PLATFORM OVERVIEW",
        footer,
        "Technology stack",
        [
            "Python 3 drives the application logic and module structure.",
            "MySQL stores relational data for academic and financial records.",
            "A service layer keeps business rules reusable and organized.",
            "CLI menus make the system simple to demo and navigate.",
        ],
        "Delivered capabilities",
        [
            "CRUD operations across students, courses, batches, and faculty.",
            "Attendance tracking with detailed summaries and date wise views.",
            "Fee management, payment entries, certificates, and follow-ups.",
            "Formatted reports for operational review and presentation.",
        ],
    )
    add_module_grid_slide(prs, theme, footer)
    add_workflow_slide(prs, theme, footer)
    add_role_slide(prs, theme, footer)
    add_architecture_slide(prs, theme, footer)
    add_database_slide(prs, theme, footer)
    add_quality_slide(prs, theme, footer)
    add_setup_slide(prs, theme, footer)
    add_roadmap_slide(prs, theme, footer)
    add_closing_slide(prs, theme, args)


def main() -> None:
    args = make_parser().parse_args()
    output_path = Path(args.output)
    prs = create_presentation()
    build_deck(prs, args)
    prs.save(output_path)
    print(f"Presentation created: {output_path}")


if __name__ == "__main__":
    main()
