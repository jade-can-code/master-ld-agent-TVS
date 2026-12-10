"""Make a blank course blueprint workbook in the house blueprint format.

Tabs: How to use, Outline, M0..Mn (one per module), Non-Module Items,
Course Summary, Media Summary, KEY, Materials for Copyright.

Every planning row has 'Interaction' (which engaging element, its job, and
where it sits: 1-2 light ones per lesson), 'Platform build' (what gets built
where, e.g. which widget) plus 'Your decision' (Approve / Change / Question) and 'Your notes'
for the owner approval gate. Dropdowns read their options from the KEY tab,
so a team can add options there.

Usage:
  python tools/make_blueprint_template.py --modules 8 --platform simvoly \
      --out templates/blueprint-template.xlsx
"""
import argparse
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

HEAD = Font(bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="1F5C4A")
SEC = Font(bold=True, size=13)
TITLE = Font(bold=True, size=16)
NOTE = Font(italic=True, color="555555")
WRAP = Alignment(wrap_text=True, vertical="top")
ROWS = 30          # activity rows per module tab
FIRST = 21         # first activity row on a module tab

ACTIVITY_TYPES = [
    ("Content Delivery", "Video, reading, text, infographics or slides where most of the information is given to the learner."),
    ("Interactivity - Ungraded Practice", "Practice, knowledge checks, self-checks, worksheets and social activities where learners use the content."),
    ("Assessment - Summative (graded)", "Checks that prove the learner reached an outcome. Taking part alone does not make it summative."),
    ("Live Session", "Live call or in-person session."),
]
MERRILL = [
    ("Task/Problem-Centered", "Start from a real task or problem, moving from simple to complex."),
    ("Activation", "Help learners recall what they already know, or give them a structure for the new idea."),
    ("Demonstration", "Show the skill or idea being used on a real example."),
    ("Application", "Learners do the task themselves and get feedback."),
    ("Integration", "Learners take it into their own life: reflect, discuss, share or present."),
    ("N/A", "Not an instructional item (for example admin or navigation)."),
]
BLOOM = [
    ("Remember", "Recall facts or terms. Verbs: list, name, recall. Stepping stone only."),
    ("Understand", "Explain ideas in own words. Verbs: explain, describe, summarise. Stepping stone only."),
    ("Apply", "Use a method in a real situation. Verbs: use, carry out, complete, book."),
    ("Analyse", "Break down and compare. Verbs: compare, sort, find the cause, read results."),
    ("Evaluate", "Judge with a reason. Verbs: choose, decide, check, justify, score."),
    ("Create", "Make something new. Verbs: build, write, design, plan, produce."),
]
MODALITIES = [
    "Text page", "Original Video", "Existing Video", "Audio", "Infographic",
    "Accordion / Tabs", "Slides / Carousel", "Dropdown self-check", "Flip cards",
    "Quiz / knowledge check", "Branching scenario", "Interactive (custom code)",
    "Worksheet / Download", "Case study", "Table", "Discussion", "Live Session",
    "Assignment", "Survey", "Exam", "Open Field",
]
# Platform items are starting points only: confirm them in the first-run checks.
PLATFORM_MODALITIES = {
    "simvoly": ["Simvoly page", "Simvoly Quiz widget", "Simvoly video (hosted)", "Code Pro block"],
    "rise": ["Rise lesson", "Rise interactive block", "Rise knowledge check", "Storyline block in Rise"],
    "storyline": ["Storyline slide", "Storyline layer / state", "Storyline quiz slide", "Storyline scenario"],
    "teachable": ["Teachable lecture", "Teachable quiz"],
    "kajabi": ["Kajabi lesson", "Kajabi assessment"],
}
STATUSES = [
    ("Not started", "Work has not begun."),
    ("Missing content", "Planned but the source material is not provided yet."),
    ("Owner drafting", "With the course owner or subject expert to write."),
    ("Agent drafting", "With the builder agent to write."),
    ("Owner draft review", "Draft ready for the owner to review."),
    ("QA review", "With the independent QA agent."),
    ("Media in production", "Video, audio or graphics being made."),
    ("Approved to build", "Owner marked Approve; ready to build in the platform (hidden)."),
    ("Built (hidden)", "Built in the platform, not visible to learners."),
    ("Final review in platform", "Owner checks the built item."),
    ("Published", "Live for learners after the owner said publish."),
    ("Archived", "Will not be made; kept so the decision is clear."),
]
DECISIONS = ["Approve", "Change", "Question"]

MOD_COLS = [
    ("Unit", 8), ("Subsection / Unit title", 26), ("Short description of content", 42),
    ("Suggested instructional modality", 22),
    ("Interaction (element, job, where)", 34), ("Graded?", 8), ("New media Y/N", 8),
    ("Learner effort (mins)", 9), ("Media duration (mins)", 9), ("Type of activity", 22),
    ("Module outcome", 10), ("Bloom level", 12), ("Merrill's principle", 18), ("Authoring documents", 22),
    ("Additional resources", 22), ("Status", 18), ("Who's responsible", 14), ("Due date", 11),
    ("Platform build (what goes where)", 34), ("Your decision", 12), ("Your notes", 34),
]
COL = {name: i + 2 for i, (name, _) in enumerate(MOD_COLS)}   # column B onward
# Lean view: these columns show by default; the rest are folded (click + above the columns to open).
LEAN = {"Unit", "Subsection / Unit title", "Short description of content", "Interaction (element, job, where)",
        "Bloom level", "Learner effort (mins)", "Your decision", "Your notes"}


def fold_detail(ws):
    """Group and hide each run of non-lean columns so the sheet opens lean."""
    run = []
    for name, _ in MOD_COLS + [("_end", 0)]:
        if name != "_end" and name not in LEAN:
            run.append(COL[name])
            continue
        if run:
            ws.column_dimensions.group(letter(run[0]), letter(run[-1]), hidden=True, outline_level=1)
            run = []
    ws.sheet_properties.outlinePr.summaryRight = False


def letter(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def header(ws, row, names, start=2):
    for i, n in enumerate(names):
        c = ws.cell(row, start + i, n)
        c.font, c.fill, c.alignment = HEAD, HFILL, WRAP


def dv_list(ws, rng, formula):
    dv = DataValidation(type="list", formula1=formula, allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(rng)


def build(modules, platform, out):
    wb = Workbook()

    # ---------- KEY (built first so ranges are known) ----------
    key = wb.active
    key.title = "KEY"
    key["B2"] = "DROPDOWN OPTIONS (add options here; dropdowns read these lists)"
    key["B2"].font = TITLE
    r = 4
    ranges = {}

    def block(title, items, note):
        nonlocal r
        key.cell(r, 2, title).font = SEC
        key.cell(r + 1, 2, note).font = NOTE
        header(key, r + 2, ["Option", "", "What it means"])
        start = r + 3
        for i, it in enumerate(items):
            name, desc = it if isinstance(it, tuple) else (it, "")
            key.cell(start + i, 2, name)
            key.cell(start + i, 4, desc).alignment = WRAP
        end = start + len(items) - 1 + 5          # 5 spare rows for new options
        r = end + 2
        return f"KEY!$B${start}:$B${end}"

    ranges["type"] = block("Type of activity", ACTIVITY_TYPES,
                           "Used to see how learning time splits between content, practice, assessment and live.")
    ranges["bloom"] = block("Bloom's Taxonomy (revised): depth of each outcome", BLOOM,
                            "Every outcome and lesson gets one Bloom level, starting with a measurable verb. The checkpoint must test that level.")
    ranges["merrill"] = block("Merrill's First Principles of Instruction", MERRILL,
                              "M. David Merrill's First Principles. Tag each item with the main principle it serves.")
    mods = MODALITIES + PLATFORM_MODALITIES.get(platform, [])
    ranges["modality"] = block("Suggested instructional modality", mods,
                               "Tells the builder which tool or format to use. Platform items are confirmed in first-run checks.")
    ranges["status"] = block("Production status", STATUSES, "Where each item is in the build pipeline.")
    ranges["decision"] = block("Your decision", DECISIONS, "The owner approval gate. Only 'Approve' rows get built.")
    key.column_dimensions["B"].width = 34
    key.column_dimensions["D"].width = 90

    # ---------- How to use ----------
    how = wb.create_sheet("How to use", 0)
    lines = [
        ("Course blueprint", TITLE),
        ("The blueprint maps the whole course before anything is built. It is the single place to plan, track and approve.", None),
        ("", None),
        ("How it works", SEC),
        ("1. Outline: course details, key behaviours, course outcomes (CO), assessment plan and the module list.", None),
        ("2. One tab per module (M0, M1, ...): summary, module outcomes, then one row per page or activity.", None),
        ("3. Each row says what the learner does, the format (modality), minutes, activity type, outcome, Merrill principle, status, and 'Platform build': exactly what gets built where (for example which widget).", None),
        ("4. Approval: the owner picks Approve, Change or Question in 'Your decision'. Only Approve rows get built, as hidden or draft items.", None),
        ("5. Build in small pieces: one module (or part) at a time. Review, fix, then the owner says 'publish'.", None),
        ("6. Course Summary and Media Summary add up minutes, formats and media status across modules automatically.", None),
        ("7. KEY holds the dropdown options. Add new options there.", None),
        ("8. Lean view: module tabs open with 8 columns (unit, title, what the learner does, interaction, Bloom level, minutes, your decision, your notes). Detail columns are folded: click the + above the columns to open them.", None),
        ("", None),
        ("Good practice", SEC),
        ("One practical outcome per lesson. Small pages. Mix content with practice. Keep media short. Every item links to a module outcome.", None),
        ("Frameworks: Bloom's Taxonomy sets the depth of every outcome and lesson (one level, one measurable verb; the checkpoint tests that level). Merrill's First Principles sets how each lesson teaches: problem, activate, demonstrate, apply, integrate.", None),
        ("Interaction: 1-2 light interactions per lesson (accordion, tabs, flip cards, hotspot image, drag-and-drop sort, scenario, quiz, progress/badges), each with a job tied to the lesson outcome. At most one new type per lesson. Phone-friendly, with a plain-text fallback.", None),
    ]
    for i, (t, f) in enumerate(lines, start=2):
        c = how.cell(i, 2, t)
        c.alignment = WRAP
        if f:
            c.font = f
    how.column_dimensions["B"].width = 120

    # ---------- Outline ----------
    o = wb.create_sheet("Outline", 1)
    o["B2"] = "Blueprint"
    o["B2"].font = TITLE
    o["B3"] = "Where the course is outlined and key course information is kept. The central point for managing the build."
    o["B3"].font = NOTE
    row = 5
    o.cell(row, 2, "Course information").font = SEC
    for f in ["Course name", "Course code", "Lead instructor(s)", "Instructor(s)", "Learner hours",
              "Learning designer", "Target platform", "Planned launch date", "Course description"]:
        row += 1
        o.cell(row, 2, f).font = Font(bold=True)
    row += 2
    o.cell(row, 2, "Key behaviours of graduates").font = SEC
    o.cell(row + 1, 2, "What graduates should do differently in real life. Course outcomes must serve these.").font = NOTE
    row += 1
    for i in range(1, 6):
        o.cell(row + i, 2, f"KB{i}").font = Font(bold=True)
    row += 7
    o.cell(row, 2, "Course outcomes").font = SEC
    o.cell(row + 1, 2, "Broad statements of what learners can do after the course. Good outcomes: name the main themes, connect to real-life goals or jobs, and are reached across more than one module.").font = NOTE
    row += 1
    o.cell(row, 4, "Bloom level").font = Font(bold=True)
    for i in range(1, 6):
        o.cell(row + i, 2, f"CO{i}").font = Font(bold=True)
    dv_list(o, f"D{row + 1}:D{row + 5}", ranges["bloom"])
    row += 7
    o.cell(row, 2, "Assessment plan").font = SEC
    o.cell(row + 1, 2, "Major assessments: projects, presentations, real-world tasks, quizzes, reflections, discussions.").font = NOTE
    o.cell(row + 3, 2, "Grading / completion scheme").font = Font(bold=True)
    o.cell(row + 4, 2, "Example: Final project 30%, assignments 20%, case studies 25%, quizzes 15%, discussion 10%. Or: complete all checkpoints plus final project.").font = NOTE
    row += 7
    o.cell(row, 2, "Course outline").font = SEC
    row += 1
    header(o, row, ["Module", "Topic", "Ideas: content, projects, assessments, activities", "Your decision", "Your notes"])
    for m in range(0, modules + 1):
        o.cell(row + 1 + m, 2, f"M{m}")
        o.cell(row + 1 + m, 3, f"='M{m}'!C2")
    dv_list(o, f"E{row + 1}:E{row + 1 + modules}", ranges["decision"])
    for col, w in zip("BCDEF", [16, 34, 60, 12, 34]):
        o.column_dimensions[col].width = w
    for rr in o.iter_rows(min_row=3):
        for c in rr:
            c.alignment = WRAP

    # ---------- Module tabs ----------
    last = FIRST + ROWS - 1
    for m in range(0, modules + 1):
        ws = wb.create_sheet(f"M{m}")
        ws["B2"] = f"M{m}"
        ws["B2"].font = TITLE
        ws["C2"] = "Course overview" if m == 0 else "Module title"
        ws["C2"].font = TITLE
        ws["B3"] = "Plan the sequence of pages and activities learners go through in this module."
        ws["B3"].font = NOTE
        ws["B5"] = "Module summary"
        ws["B5"].font = SEC
        ws["B6"] = "Written to the learner ('you'). First draft of the module introduction page."
        ws["B6"].font = NOTE
        ws["B9"] = "Module outcomes"
        ws["B9"].font = SEC
        ws["B10"] = "Specific skills learners can show after this module. Tag each with its course outcome (CO)."
        ws["B10"].font = NOTE
        for i in range(1, 5):
            ws.cell(10 + i, 2, f"MO{i}").font = Font(bold=True)
            ws.cell(10 + i, 4, "Aligned to CO:")
        ws["B18"] = "Module activities and content"
        ws["B18"].font = SEC
        header(ws, 19, [n for n, _ in MOD_COLS])
        for i, (_, w) in enumerate(MOD_COLS):
            ws.column_dimensions[letter(2 + i)].width = w
        ws.cell(20, 2, "Subsection 1").font = Font(bold=True)
        for k in range(ROWS):
            ws.cell(FIRST + k, COL["Status"], "Not started")
            for name in MOD_COLS:
                ws.cell(FIRST + k, COL[name[0]]).alignment = WRAP
        L = lambda name: letter(COL[name])
        dv_list(ws, f"{L('Suggested instructional modality')}{FIRST}:{L('Suggested instructional modality')}{last}", ranges["modality"])
        dv_list(ws, f"{L('Graded?')}{FIRST}:{L('New media Y/N')}{last}", '"y,n"')
        dv_list(ws, f"{L('Type of activity')}{FIRST}:{L('Type of activity')}{last}", ranges["type"])
        dv_list(ws, f"{L('Merrill' + chr(39) + 's principle')}{FIRST}:{L('Merrill' + chr(39) + 's principle')}{last}", ranges["merrill"])
        dv_list(ws, f"{L('Status')}{FIRST}:{L('Status')}{last}", ranges["status"])
        dv_list(ws, f"{L('Bloom level')}{FIRST}:{L('Bloom level')}{last}", ranges["bloom"])
        ws.cell(10, 5, "Bloom level").font = Font(bold=True)
        dv_list(ws, "E11:E14", ranges["bloom"])
        dv_list(ws, f"{L('Your decision')}{FIRST}:{L('Your decision')}{last}", ranges["decision"])
        t = last + 1
        ws.cell(t, 3, "Total learner effort (mins)").font = Font(bold=True)
        e, md = L("Learner effort (mins)"), L("Media duration (mins)")
        ws.cell(t, COL["Learner effort (mins)"], f"=SUM({e}{FIRST}:{e}{last})").font = Font(bold=True)
        ws.cell(t, COL["Media duration (mins)"], f"=SUM({md}{FIRST}:{md}{last})").font = Font(bold=True)
        ws.freeze_panes = "D20"
        fold_detail(ws)

    # ---------- Non-Module Items ----------
    nm = wb.create_sheet("Non-Module Items")
    nm["B2"] = "Non-module items"
    nm["B2"].font = TITLE
    nm["B3"] = "Course items outside the modules: home page, syllabus, glossary, help, certificates, community spaces."
    nm["B3"].font = NOTE
    cols = ["#", "Page title", "Topic", "Modality", "Learner effort (mins)", "Media duration (mins)",
            "Description", "Module outcome", "Authoring documents", "Status", "Platform build (what goes where)",
            "Due date", "Your decision", "Your notes"]
    header(nm, 5, cols)
    for k in range(12):
        nm.cell(6 + k, 2, f"X.{k + 1}")
        nm.cell(6 + k, 11, "Not started")
    dv_list(nm, "E6:E17", ranges["modality"])
    dv_list(nm, "K6:K17", ranges["status"])
    dv_list(nm, "N6:N17", ranges["decision"])
    nm.cell(18, 3, "Total learner effort (mins)").font = Font(bold=True)
    nm.cell(18, 6, "=SUM(F6:F17)")
    for i, w in enumerate([7, 26, 18, 20, 9, 9, 40, 10, 20, 18, 34, 11, 12, 34]):
        nm.column_dimensions[letter(2 + i)].width = w

    # ---------- Course Summary ----------
    cs = wb.create_sheet("Course Summary")
    cs["B2"] = "Course summary (adds up automatically from the module tabs)"
    cs["B2"].font = TITLE
    header(cs, 4, ["Module", "Title", "Items", "Learner effort (mins)", "Media (mins)", "New media items", "Approved rows"])
    E, MD, U = letter(COL["Learner effort (mins)"]), letter(COL["Media duration (mins)"]), letter(COL["Unit"])
    NMC, DEC, ST = letter(COL["New media Y/N"]), letter(COL["Your decision"]), letter(COL["Status"])
    MODC, TYP, MER = letter(COL["Suggested instructional modality"]), letter(COL["Type of activity"]), letter(COL["Merrill's principle"])
    rng = lambda m, c: f"'M{m}'!${c}${FIRST}:${c}${last}"
    for m in range(0, modules + 1):
        rr = 5 + m
        cs.cell(rr, 2, f"M{m}")
        cs.cell(rr, 3, f"='M{m}'!C2")
        cs.cell(rr, 4, f"=COUNTA({rng(m, 'C')})")
        cs.cell(rr, 5, f"=SUM({rng(m, E)})")
        cs.cell(rr, 6, f"=SUM({rng(m, MD)})")
        cs.cell(rr, 7, f'=COUNTIF({rng(m, NMC)},"y")')
        cs.cell(rr, 8, f'=COUNTIF({rng(m, DEC)},"Approve")')
    tot = 5 + modules + 1
    cs.cell(tot, 2, "Total").font = Font(bold=True)
    cs.cell(tot, 3, "Non-module items: see that tab")
    for c in range(4, 9):
        cl = letter(c)
        cs.cell(tot, c, f"=SUM({cl}5:{cl}{tot - 1})").font = Font(bold=True)
    cs.cell(tot + 1, 2, "Learner hours")
    cs.cell(tot + 1, 5, f"=ROUND((E{tot}+'Non-Module Items'!F18)/60,1)")

    def split(title, items, colletter, start_row):
        cs.cell(start_row, 2, title).font = SEC
        header(cs, start_row + 1, ["Option", "Learner effort (mins)", "Share"])
        names = [i[0] if isinstance(i, tuple) else i for i in items]
        first = start_row + 2
        for j, n in enumerate(names):
            rr = first + j
            cs.cell(rr, 2, n)
            cs.cell(rr, 3, "=" + "+".join(f"SUMIF({rng(m, colletter)},B{rr},{rng(m, E)})" for m in range(modules + 1)))
            cs.cell(rr, 4, f"=IFERROR(C{rr}/$E${tot},0)").number_format = "0%"
        return first + len(names) + 1

    nxt = split("Time by type of activity", ACTIVITY_TYPES, TYP, tot + 3)
    nxt = split("Time by Bloom level", BLOOM, letter(COL["Bloom level"]), nxt + 1)
    nxt = split("Time by Merrill principle", MERRILL, MER, nxt + 1)
    split("Time by modality", mods, MODC, nxt + 1)
    for col, w in zip("BCDEFGH", [30, 30, 10, 14, 12, 12, 12]):
        cs.column_dimensions[col].width = w

    # ---------- Media Summary ----------
    ms = wb.create_sheet("Media Summary")
    ms["B2"] = "Media summary: new media items by status (adds up automatically)"
    ms["B2"].font = TITLE
    status_names = [s for s, _ in STATUSES]
    header(ms, 4, ["Status"] + [f"M{m}" for m in range(modules + 1)] + ["Total"])
    for j, s in enumerate(status_names):
        rr = 5 + j
        ms.cell(rr, 2, s)
        for m in range(modules + 1):
            ms.cell(rr, 3 + m, f'=COUNTIFS({rng(m, NMC)},"y",{rng(m, ST)},$B{rr})')
        ms.cell(rr, 4 + modules, f"=SUM({letter(3)}{rr}:{letter(3 + modules)}{rr})")
    rr = 6 + len(status_names)
    ms.cell(rr, 2, "Original video minutes").font = Font(bold=True)
    for m in range(modules + 1):
        ms.cell(rr, 3 + m, f'=SUMIF({rng(m, MODC)},"Original Video",{rng(m, MD)})')
    ms.column_dimensions["B"].width = 28

    # ---------- Materials for Copyright ----------
    mc = wb.create_sheet("Materials for Copyright")
    mc["B2"] = "Third-party materials (check rights before use)"
    mc["B2"].font = TITLE
    header(mc, 4, ["#", "Title", "Citation, link or product number", "Licence / permission", "Notes"])
    for k in range(20):
        mc.cell(5 + k, 2, k + 1)
    mc.cell(27, 2, "Special materials (paid tools, stock, music)").font = SEC
    header(mc, 28, ["#", "Title", "Vendor and contact", "Date of use", "Cost"])
    for k in range(6):
        mc.cell(29 + k, 2, k + 1)
    for col, w in zip("BCDEF", [6, 34, 40, 24, 30]):
        mc.column_dimensions[col].width = w

    # tab order: How to use, Outline, M0..Mn, then the rest, KEY last but one
    order = ["How to use", "Outline"] + [f"M{m}" for m in range(modules + 1)] + \
            ["Non-Module Items", "Course Summary", "Media Summary", "KEY", "Materials for Copyright"]
    wb._sheets = [wb[n] for n in order]
    wb.active = 1
    wb.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--modules", type=int, default=8, help="number of modules after M0")
    ap.add_argument("--platform", default="", help="simvoly | rise | storyline | teachable | kajabi | other")
    ap.add_argument("--out", default="templates/blueprint-template.xlsx")
    a = ap.parse_args()
    print(build(a.modules, a.platform.lower(), a.out))
