from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_LINE_SPACING


OUT = "/Users/shashikant/Desktop/Projects/Portfolio_v2/Pratik_Patil_Portfolio_Documentation.docx"

BLUE = "2E74B5"
DARK_BLUE = "1F4D78"
INK = "0B2545"
MUTED = "5B6573"
LIGHT_BLUE = "E8EEF5"
LIGHT_GRAY = "F2F4F7"
PALE = "F7F9FC"
GREEN = "07875D"
RED = "9B1C1C"
WHITE = "FFFFFF"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_cell_width(cell, width_dxa):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(width_dxa))
    tc_w.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths, indent=120):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent))
    tbl_ind.set(qn("w:type"), "dxa")
    grid = tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            set_cell_width(cell, width)
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_cant_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    cant_split = OxmlElement("w:cantSplit")
    tr_pr.append(cant_split)


def set_paragraph_keep_with_next(p, value=True):
    p_pr = p._p.get_or_add_pPr()
    node = p_pr.find(qn("w:keepNext"))
    if node is None:
        node = OxmlElement("w:keepNext")
        p_pr.append(node)
    node.set(qn("w:val"), "1" if value else "0")


def set_run_font(run, name="Calibri", size=11, color="000000", bold=None, italic=None):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def add_hyperlink(paragraph, text, url, color=BLUE, size=9.5):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    r_style = OxmlElement("w:rStyle")
    r_style.set(qn("w:val"), "Hyperlink")
    r_pr.append(r_style)
    r_fonts = OxmlElement("w:rFonts")
    r_fonts.set(qn("w:ascii"), "Calibri")
    r_fonts.set(qn("w:hAnsi"), "Calibri")
    r_pr.append(r_fonts)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    r_pr.append(sz)
    color_el = OxmlElement("w:color")
    color_el.set(qn("w:val"), color)
    r_pr.append(color_el)
    new_run.append(r_pr)
    text_el = OxmlElement("w:t")
    text_el.text = text
    new_run.append(text_el)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_field(paragraph, field_code):
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = field_code
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr)
    run._r.append(fld_char2)


def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.375 if level == 0 else 0.625)
    p.paragraph_format.first_line_indent = Inches(-0.188)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    r = p.add_run(text)
    set_run_font(r, size=10.5)
    return p


def add_numbered(doc, text):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.left_indent = Inches(0.375)
    p.paragraph_format.first_line_indent = Inches(-0.188)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    r = p.add_run(text)
    set_run_font(r, size=10.5)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 1.0
    return p


def add_body(doc, text, after=6, color="000000", size=10.5, italic=False):
    p = doc.add_paragraph(style="Normal")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.25
    r = p.add_run(text)
    set_run_font(r, size=size, color=color, italic=italic)
    return p


def add_label_value(doc, label, value, after=3):
    p = doc.add_paragraph(style="Normal")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run(label + ": ")
    set_run_font(r1, size=10.5, bold=True, color=INK)
    r2 = p.add_run(value)
    set_run_font(r2, size=10.5)
    return p


def add_link_line(doc, label, url, display=None, after=4):
    p = doc.add_paragraph(style="Normal")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(label + ": ")
    set_run_font(r, size=9.5, bold=True, color=INK)
    add_hyperlink(p, display or url, url, size=9.2)
    return p


def add_section_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, size={1:16,2:13,3:11.5}[level], color=BLUE if level < 3 else DARK_BLUE, bold=True)
    return p


def add_callout(doc, label, text, fill=PALE, color=INK):
    table = doc.add_table(rows=1, cols=1)
    set_table_geometry(table, [9360], indent=120)
    set_cant_split(table.rows[0])
    cell = table.cell(0,0)
    set_cell_shading(cell, fill)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.2
    r = p.add_run(label + "  ")
    set_run_font(r, size=10.5, color=color, bold=True)
    r = p.add_run(text)
    set_run_font(r, size=10.5, color=color)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def add_table(doc, headers, rows, widths, font_size=9.2, header_fill=LIGHT_BLUE):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    set_table_geometry(table, widths, indent=120)
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for i, header in enumerate(headers):
        cell = hdr.cells[i]
        set_cell_shading(cell, header_fill)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(header)
        set_run_font(r, size=font_size, color=INK, bold=True)
    for row_data in rows:
        row = table.add_row()
        set_cant_split(row)
        for i, value in enumerate(row_data):
            cell = row.cells[i]
            set_cell_shading(cell, WHITE)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            if isinstance(value, tuple):
                text, url = value
                add_hyperlink(p, text, url, size=font_size)
            else:
                r = p.add_run(str(value))
                set_run_font(r, size=font_size)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def add_project(doc, title, description, tags, repo, preview):
    add_section_heading(doc, title, 3)
    add_body(doc, description, after=3)
    add_label_value(doc, "Technology tags", ", ".join(tags), after=2)
    add_link_line(doc, "Repository", repo, display="GitHub project", after=2)
    add_link_line(doc, "Preview asset", preview, display=preview.split("/")[2] if "://" in preview else preview, after=6)


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.header_distance = Inches(0.492)
section.footer_distance = Inches(0.492)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
normal.font.size = Pt(10.5)
normal.font.color.rgb = RGBColor.from_string("000000")
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.25

for name, size, color, before, after in [
    ("Heading 1", 16, BLUE, 18, 10),
    ("Heading 2", 13, BLUE, 14, 7),
    ("Heading 3", 11.5, DARK_BLUE, 10, 5),
]:
    st = styles[name]
    st.font.name = "Calibri"
    st._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    st._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.space_before = Pt(before)
    st.paragraph_format.space_after = Pt(after)
    st.paragraph_format.keep_with_next = True
    st.paragraph_format.line_spacing = 1.15

for style_name in ["List Bullet", "List Number"]:
    st = styles[style_name]
    st.font.name = "Calibri"
    st._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    st._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    st.font.size = Pt(10.5)
    st.paragraph_format.left_indent = Inches(0.375)
    st.paragraph_format.first_line_indent = Inches(-0.188)
    st.paragraph_format.space_after = Pt(4)
    st.paragraph_format.line_spacing = 1.25

header = section.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.LEFT
header.paragraph_format.space_after = Pt(0)
r = header.add_run("PRATIK PATIL  |  PORTFOLIO DOCUMENTATION")
set_run_font(r, size=8.5, color=MUTED, bold=True)

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
footer.paragraph_format.space_before = Pt(0)
r = footer.add_run("Production review · 29 August 2026 · Page ")
set_run_font(r, size=8.5, color=MUTED)
add_field(footer, "PAGE")

# Masthead
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(3)
r = p.add_run("PORTFOLIO DOCUMENTATION")
set_run_font(r, size=10, color=BLUE, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(4)
r = p.add_run("Pratik Patil")
set_run_font(r, size=25, color=INK, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(14)
r = p.add_run("Resume inventory, deployed website behavior, and frontend/backend connection assessment")
set_run_font(r, size=13, color=MUTED)

metadata = [
    ("Source", "https://pratikportfolio.vercel.app/"),
    ("Review date", "29 August 2026"),
    ("Scope", "Production page, client-side routes, deployed JavaScript/CSS bundle, and observable interactions"),
    ("Local source", "No application source files were present in the supplied workspace; only excalidraw.log was available"),
]
for label, value in metadata:
    add_label_value(doc, label, value, after=2)

rule = doc.add_paragraph()
rule.paragraph_format.space_before = Pt(8)
rule.paragraph_format.space_after = Pt(12)
ppr = rule._p.get_or_add_pPr()
pbdr = OxmlElement("w:pBdr")
bottom = OxmlElement("w:bottom")
bottom.set(qn("w:val"), "single")
bottom.set(qn("w:sz"), "12")
bottom.set(qn("w:space"), "1")
bottom.set(qn("w:color"), BLUE)
pbdr.append(bottom)
ppr.append(pbdr)

add_callout(doc, "Executive finding", "The portfolio is a Vite-built React single-page application whose resume, experience, education, certification, project, and skills content is embedded in the shipped JavaScript bundle. No first-party backend call was detected in the deployed portfolio runtime. External resources are opened through normal links or a Google Drive iframe. Client-side navigation works, but direct browser loads of the section URLs return Vercel 404 pages, indicating a missing SPA fallback/rewrite at deployment.", fill="EEF7F4", color=INK)

add_section_heading(doc, "1. Verification scope and method", 1)
add_body(doc, "The production site was reviewed through the visible home page, all client-side navigation targets, the Resume and Contact Me dialogs, the Projects/Skills tabs, and the deployed asset references. The JavaScript bundle was also searched for application-specific network patterns and external URLs. Findings below distinguish observed behavior from content that is merely described inside project cards.")
for item in [
    "Observed production URL: https://pratikportfolio.vercel.app/",
    "Observed client routes: /, /experience, /certifications, /education, /skills.",
    "Observed production assets: /assets/index-BV9XqFzD.js, /assets/index-gtg521Oj.css, and /assets/favicon-BXdCkHjO.png.",
    "Observed UI state: Resume modal, Contact Information modal, project/skill tabs, and Show All Skills toggle.",
    "Evidence boundary: no local application source repository was available in the workspace, so implementation details are inferred from the production shell and bundle rather than from original source files.",
]:
    add_bullet(doc, item)

add_section_heading(doc, "2. Website identity and navigation", 1)
add_label_value(doc, "Document title", "Pratik Patil")
add_label_value(doc, "Portfolio owner", "Pratik Patil")
add_label_value(doc, "Availability badge", "Available for work!")
add_label_value(doc, "Primary title", "Aspiring Software Developer")
add_label_value(doc, "Location line", "from Fairfax, VA")
add_label_value(doc, "Hero specialization", "Specialist in Javascript, Java, Python and Innovation.")
add_table(doc, ["Visible label", "Client-side path", "Observed direct-load result"], [
    ("Home", "/", "Renders home page"),
    ("Experience", "/experience", "Renders after in-app click; direct URL load returns Vercel 404"),
    ("Certificates", "/certifications", "Renders after in-app click; direct URL load returns Vercel 404"),
    ("Education", "/education", "Renders after in-app click; direct URL load returns Vercel 404"),
    ("Projects", "/skills", "Renders Projects & Skills page; direct URL load returns Vercel 404"),
], [1600, 1800, 5960], font_size=9.3)
add_body(doc, "The navigation label Projects maps to the /skills route, which contains both Projects and Skills tabs. The client-side router defines the route as skills, not projects.", color=MUTED, size=9.5, italic=True)

add_section_heading(doc, "3. Home page and contact surfaces", 1)
add_section_heading(doc, "3.1 About Me", 2)
add_table(doc, ["Card", "Published copy"], [
    ("Passionate Developer", "Dedicated to creating efficient and innovative solutions through code. Experienced in both frontend and backend development."),
    ("AI Enthusiast", "Fascinated by machine learning and its applications. Currently researching NLP and computer vision solutions."),
    ("Continuous Learner", "Always exploring new technologies and methodologies. Committed to personal and professional growth."),
], [1900, 7460], font_size=9.3)
add_section_heading(doc, "3.2 Call-to-action and social links", 2)
add_table(doc, ["Control/link", "Behavior or destination"], [
    ("Resume", "Opens a modal with a Google Drive iframe and Download link."),
    ("LinkedIn", ("https://www.linkedin.com/in/pshpatil/", "https://www.linkedin.com/in/pshpatil/")),
    ("GitHub", ("https://github.com/github-pratik", "https://github.com/github-pratik")),
    ("Contact Me", "Opens Contact Information modal; no form submission or email send was observed."),
    ("Footer", "© 2026 Designed with and Made with by Pratik Patil."),
], [1900, 7460], font_size=9.1)
add_section_heading(doc, "3.3 Contact Information modal", 2)
add_table(doc, ["Field", "Published value"], [
    ("Email", "pratik.patil@example.com"),
    ("Phone", "+1 (555) 123-4567"),
    ("Location", "Fairfax, VA"),
    ("LinkedIn", ("linkedin.com/in/pshpatil", "https://www.linkedin.com/in/pshpatil/")),
    ("GitHub", ("github.com/github-pratik", "https://github.com/github-pratik")),
], [1900, 7460], font_size=9.1)
add_callout(doc, "Data-quality note", "The email and phone values are published as example-style placeholders. Confirm or replace them before using the portfolio for real recruitment or client contact.", fill="FFF8E6", color="7A5A00")
add_section_heading(doc, "3.4 Resume modal", 2)
add_label_value(doc, "Embedded resource", "Google Drive file ID 1OTGe_nAvhWCpMQYXIhQn-fiXpaJyKobY")
add_link_line(doc, "Resume view/download target", "https://drive.google.com/file/d/1OTGe_nAvhWCpMQYXIhQn-fiXpaJyKobY/view?usp=sharing", display="Google Drive resume link")
add_body(doc, "The iframe was observable in the Resume dialog, but the embedded Google Drive surface displayed “You need permission to access this item” during review. The dialog also exposed a Download link pointing to the same Drive file.", color=MUTED, size=9.5, italic=True)

add_section_heading(doc, "4. Work experience", 1)
experience = [
    ("Persistent Martian Intern", "Persistent Systems", "India", "June 2023 – August 2023", [
        "Collaborated in Agile sprints contributing to database management and application debugging.",
        "Enhanced code efficiency by 30% through optimization and debugging under mentor guidance.",
        "Managed large datasets using MySQL, ensuring data integrity and retrieval performance.",
    ], ["MySQL", "Agile", "Debugging", "SQL"]),
    ("Web Developer Intern", "PHN Technology", "India", "April 2023 – June 2023", [
        "Developed backend systems using Node.js and MongoDB, improving portfolio website management.",
        "Integrated REST APIs, enabling real-time dynamic content updates reducing content update time by 30%.",
        "Implemented client-side enhancements using AJAX and JavaScript.",
    ], ["Node.js", "MongoDB", "JavaScript", "AJAX", "REST API"]),
]
for title, company, location, period, bullets, tech in experience:
    add_section_heading(doc, title, 2)
    add_label_value(doc, "Company", company)
    add_label_value(doc, "Period", period)
    add_label_value(doc, "Location", location)
    add_label_value(doc, "Technologies", ", ".join(tech), after=3)
    for bullet in bullets:
        add_bullet(doc, bullet)

add_section_heading(doc, "Featured projects shown on Experience", 2)
add_project(doc, "Instant Market - GMU Student Marketplace", "A campus-focused e-commerce platform for GMU students to buy and sell essentials like textbooks and electronics. Features include user roles, AI-powered recommendations, receipt generation, and sales analytics dashboard.", ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "LocalStorage", "SessionStorage", "AI Recommendation"], "https://github.com/github-pratik/GMU_Instant_Market", "https://i.imgur.com/JmSbSn4.gif")
add_project(doc, "Pokémon Dashboard - React + PokéAPI", "An interactive React-based dashboard that fetches and displays data from the PokéAPI. Users can search, filter, and view detailed Pokémon info with charts highlighting unique data insights.", ["React", "Data Visualization", "PokéAPI", "Routing"], "https://github.com/github-pratik/CodePath_Dasboard_part-2", "https://i.imgur.com/gZp4at4.gif")

add_section_heading(doc, "5. Certifications", 1)
certs = [
    ("WEB102 | Intermediate Web Development", "CodePath Org", "May 2025", "https://drive.google.com/file/d/1WORm0VHcf9UyQPJZ2KU7dKGYBFTRpz_r/view?usp=sharing"),
    ("AWS Certified Cloud Practitioner", "Amazon Web Services", "Jan 2025", "https://www.credly.com/badges/3d0c6308-34d0-4e65-b84b-5202919ce18e/public_url"),
    ("Introduction to Programming Using Python", "Geeks of Geeks", "Dec 2022", "https://media.geeksforgeeks.org/courses/certificates/2a76bbe03be558d2c05aebb7a1acd9a5.pdf"),
    ("Introduction to Web APIs", "Linkedin Learning", "Mar 2023", "https://www.linkedin.com/learning/certificates/3d00e5c6da9088a300e34d014178513cd802cbd34534aedba13e2ed28416bf42?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_certifications_details%3BAi%2FkvU%2BzTRydsbQD9kNeZQ%3D%3D"),
    ("A Critical Skill for Project Managers", "Linkedin Learning", "Apr 2021", "https://www.linkedin.com/learning/certificates/c5a0a68d18c1e6256c0e3c5f88dc4f71d86883c1076041f99fd08927e9102cb3?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_certifications_details%3BAi%2FkvU%2BzTRydsbQD9kNeZQ%3D%3D"),
    ("AI&ML Virtual Internship", "EduSkills Foundation", "Jul 2023", "https://www.linkedin.com/in/pshpatil/details/certifications/1733365303158/single-media-viewer/?profileId=ACoAACNgqTkBUN3uwR0UdPvVqIGHqF0JJYXuLAA"),
    ("AWS Academy Machine Learning Foundations", "AWS Academy", "Jun 2023", "https://www.credly.com/badges/cc1b9219-3364-484b-8e30-bd056eaeda99/print"),
    ("AWS Academy Cloud Foundations", "AWS Academy", "May 2023", "https://www.credly.com/badges/4c579d89-e5a2-4854-bd47-1ae76a2eed98"),
    ("Cloud Engineering Track and Data Science & Machine Learning", "Google Cloud", "Dec 2021", "https://www.linkedin.com/in/pshpatil/details/certifications/1735622454490/single-media-viewer/?profileId=ACoAACNgqTkBUN3uwR0UdPvVqIGHqF0JJYXuLAA"),
]
cert_rows = []
for title, issuer, date, url in certs:
    cert_rows.append((title, issuer, date, ("Verify certificate", url)))
add_table(doc, ["Credential", "Issuer", "Date", "Verification"], cert_rows, [3500, 1700, 1000, 3160], font_size=8.8)
add_body(doc, "No credential IDs were populated in the deployed data for these cards. Each card uses a “Verify Certificate” external link.", color=MUTED, size=9.5, italic=True)

add_section_heading(doc, "6. Education and additional training", 1)
education = [
    ("Master of Science in Computer Science", "George Mason University", "Fairfax, VA", "Aug 2024 - Dec 2026", "Focusing on Artificial Intelligence, Machine Learning, Secure Software, and Cloud Computing.", ["Machine Learning", "Artificial Intelligence", "Secure Software Design", "Algorithms", "Database Systems"], ["Current GPA: 3.78/4.00"]),
    ("Bachelor of Technology in Computer Engineering", "Pimpri Chinchwad College of Engineering, University of Pune", "Pune, India", "Aug 2020 - May 2024", "Graduated with a strong foundation in computing, systems, and software engineering.", ["Operating Systems", "Cloud Computing", "AI & ML", "Data Structures", "Software Testing", "Algorithms"], ["CGPA: 8.51/10.00", "Published research paper in Springer ICSCS 2023 on image analysis using computer vision"]),
]
for degree, institution, location, period, description, courses, achievements in education:
    add_section_heading(doc, degree, 2)
    add_label_value(doc, "Institution", institution)
    add_label_value(doc, "Period", period)
    add_label_value(doc, "Location", location)
    add_body(doc, description, after=3)
    add_label_value(doc, "Key courses", ", ".join(courses), after=2)
    add_label_value(doc, "Achievements", "; ".join(achievements), after=6)
add_section_heading(doc, "Additional Training", 2)
add_table(doc, ["Training", "Provider", "Date"], [
    ("WEB102 | Intermediate Web Development", "CodePath Org (Online)", "Feb 2025"),
    ("AI&ML Virtual Internship", "EduSkills Foundation", "Jul 2023"),
    ("Cloud Engineering Track and Data Science & Machine Learning", "Google Cloud", "Dec 2021"),
], [5100, 2600, 1660], font_size=9.1)

add_section_heading(doc, "7. Projects & Skills page", 1)
add_body(doc, "The Projects navigation item opens /skills. The page title is Projects & Skills, followed by tabs named Projects and Skills. Projects is selected by default. The Skills tab initially shows 12 items and expands to the complete 37-item list through Show All Skills.")
add_section_heading(doc, "Featured Projects", 2)
projects = [
    ("SmartSplit - AI-Powered Bill Splitting App", "A smart bill-splitting app built for GDG BuildAthon that uses OCR and Firebase to scan receipts, assign items to people, and calculate shared costs with tax and tip. Real-time updates and an intuitive UI make group payments seamless.", ["React", "TypeScript", "TailwindCSS", "Firebase", "OCR", "Lucide React", "Vite"], "https://github.com/github-pratik/smafrt_splitter_GDG", "https://raw.githubusercontent.com/github-pratik/smafrt_splitter_GDG/main/Demo1.gif"),
    ("Smart Clipboard Manager - Chrome Extension", "A privacy-first, manual clipboard manager Chrome extension with a minimal, modern UI and local AI features. Features include smart tagging, categorization, summarization, and semantic search—all running locally for privacy.", ["JavaScript", "Chrome Extension", "AI", "Privacy", "Local Storage", "Manifest V3"], "https://github.com/github-pratik/Smart-Clipboard-Manager", "https://i.imgur.com/JmSn4.gif"),
    ("Edulearn Bolt - AI-Powered Learning Platform", "A community-driven, open-source platform empowering educators and students with accessible learning resources, optional premium content, and AI-powered features. Built for Bolt.new Hackathon 2025.", ["TypeScript", "Supabase", "AI Chat", "Voice AI", "OpenRouter", "RevenueCat"], "https://github.com/github-pratik/Edulearn_Bolt", "https://i.imgur.com/Zp4at4.gif"),
    ("Instant Market - GMU Student Marketplace", "A campus-focused e-commerce platform for GMU students to buy and sell essentials like textbooks and electronics. Features include user roles, AI-powered recommendations, receipt generation, and sales analytics dashboard.", ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "LocalStorage", "SessionStorage", "AI Recommendation"], "https://github.com/github-pratik/GMU_Instant_Market", "https://i.imgur.com/JmSbSn4.gif"),
    ("Real-Time Speech Analytics Dashboard", "An advanced dashboard for real-time speech analysis with sentiment detection, emotion recognition, and speech-to-text capabilities. Provides comprehensive analytics and insights.", ["React", "WebRTC", "Speech Recognition", "Sentiment Analysis", "Real-time Analytics"], "https://github.com/github-pratik/Real-Time-Speech-Analytics-Dashboard", "https://i.imgur.com/YyTqE1.gif"),
    ("Homework Grader - AI-Powered Grading System", "An intelligent homework grading system that uses AI to automatically evaluate student submissions, provide feedback, and generate detailed reports for educators.", ["Python", "AI/ML", "Natural Language Processing", "Education Tech", "Automation"], "https://github.com/github-pratik/HomeworkGrader", "https://imgur.com/A6jvDV.gif"),
    ("UI Coding Assistant - AI-Powered Dev Tool", "A prototype tool for GMU SWE632 that assists UI developers in generating components, analyzing design/code, and checking accessibility. Includes simulated AI suggestions, performance evaluation, and WCAG testing.", ["JavaScript", "HTML5", "CSS3", "jQuery", "Bootstrap 5", "Jest", "Selenium", "Prism.js"], "https://github.com/github-pratik/UICoding_assistant", "https://i.imgur.com/YxyTqE1.gif"),
    ("Java Oracle University DB - GMU GUI", "A comprehensive Java application with Oracle database integration for university management. Features a modern GUI for managing student records, courses, and academic data.", ["Java", "Oracle Database", "Swing GUI", "JDBC", "Database Design"], "https://github.com/github-pratik/Java_Oracle_UniversityDB_GMU_GUI", "https://github.com/github-pratik/Wb_Scraping_and_Classification/assets/90708235/14e0b9fd-9f83-4081-b431-22a6254c66cf"),
    ("Crewmate - Database Management with Supabase", "A modern database management application built with Supabase for efficient data handling, real-time updates, and scalable backend operations.", ["Supabase", "React", "TypeScript", "Database Management", "Real-time"], "https://github.com/github-pratik/Crewmate_DBSupabase", "https://i.imgur.com/JmSSn4.gif"),
    ("Pokémon Dashboard - React + PokéAPI", "An interactive React-based dashboard that fetches and displays data from the PokéAPI. Users can search, filter, and view detailed Pokémon info with charts highlighting unique data insights.", ["React", "PokéAPI", "Data Visualization", "Charts", "Routing"], "https://github.com/github-pratik/CodePath_Dasboard_part-2", "https://i.imgur.com/gZp4at4.gif"),
    ("Trippin' on Cats - Cat Discovery App", "A fun and interactive cat breed explorer that fetches random cats via API. Users can ban unwanted traits, keep a visual history of seen cats, and enjoy a sleek glass-style UI with responsive design.", ["JavaScript", "Async/Await", "API Integration", "CSS Effects", "Responsive Design"], "https://github.com/github-pratik/CodePath-week5-trippin-on-Cats", "https://imgur.com/A6jJvDV.gif"),
    ("Web Scraping and News Classification", "Python-based project that scrapes news articles and classifies them using KNN and SVM models. Includes data preprocessing, cross-validation, and visualization of classification performance.", ["Python", "BeautifulSoup", "Scikit-learn", "KNN", "SVM", "Pandas", "NLTK"], "https://github.com/github-pratik/Web_Scraping_and_Classification", "https://github.com/github-pratik/Web_Scraping_and_Classification/assets/90708235/14e0b9fd-9f83-4081-b431-22a6254c66cf"),
]
for project in projects:
    add_project(doc, *project)

add_section_heading(doc, "8. Technical skills", 1)
add_table(doc, ["Cluster", "Published skills"], [
    ("Languages", "Python; JavaScript; Java; C++; TypeScript"),
    ("Web and application", "HTML/CSS; React; Next.js; Node.js; Django; GraphQL; REST APIs; AJAX/jQuery; WebGL (basic)"),
    ("Databases and data", "MySQL; PostgreSQL; MongoDB; Redis; Pandas; NumPy; OpenCV; BeautifulSoup"),
    ("Cloud and delivery", "AWS; Google Cloud; Azure; Docker; Kubernetes; Terraform; Jenkins; Git & GitHub"),
    ("AI/ML and visualization", "TensorFlow; PyTorch; Scikit-learn; Keras; PowerBI"),
    ("Methods and design", "Agile/Scrum; Figma"),
], [1900, 7460], font_size=9.1)
add_body(doc, "Published source order: Python, JavaScript, Java, C++, TypeScript, HTML/CSS, React, Next.js, Node.js, Django, GraphQL, MySQL, PostgreSQL, MongoDB, Redis, AWS, Google Cloud, Azure, Docker, Kubernetes, Terraform, Jenkins, Git & GitHub, TensorFlow, PyTorch, Scikit-learn, Keras, Pandas, NumPy, OpenCV, PowerBI, BeautifulSoup, REST APIs, Agile/Scrum, WebGL (basic), AJAX/jQuery, Figma.", color=MUTED, size=9.2, italic=True)

add_section_heading(doc, "9. Frontend architecture", 1)
add_table(doc, ["Layer", "Observed implementation"], [
    ("Hosting/deployment", "Vercel-hosted static deployment at pratikportfolio.vercel.app."),
    ("HTML shell", "Minimal HTML document with <div id=\"root\"></div>, viewport metadata, favicon, title, one module script, and one stylesheet."),
    ("UI runtime", "React renders the application into #root."),
    ("Routing", "Client-side routes for /, /experience, /certifications, /education, and /skills."),
    ("UI components", "Material UI components and theme styling; Emotion-generated styles are present in the bundle."),
    ("Motion", "Framer Motion-style animation props are used for fade/slide/scale-in cards, staggered sections, hover lifts, and viewport-triggered reveals."),
    ("Styling", "Inter/system font stack, black-to-slate gradients, emerald accents (#10B981/#34D399), dark scrollbar, cards with blur/backdrop treatment, responsive breakpoints, and CSS animations including pulse/float/gradient."),
    ("Content model", "Static arrays embedded in the JavaScript bundle for experience, certifications, education, projects, training, and skills."),
], [1900, 7460], font_size=9.0)

add_section_heading(doc, "10. Frontend-to-backend and external connection assessment", 1)
add_callout(doc, "Architecture conclusion", "No portfolio-owned backend or app-specific API request was detected in the production bundle. The deployed site behaves as a static client-rendered resume/portfolio. References to Firebase, Supabase, OpenRouter, RevenueCat, PokéAPI, WebRTC, and other services occur inside project descriptions and GitHub links; they are not runtime dependencies of this portfolio shell.", fill="EEF7F4", color=INK)
add_table(doc, ["Surface", "Frontend mechanism", "Destination", "Backend status"], [
    ("Resume", "iframe + external anchor", "Google Drive file", "Third-party content service; no first-party API call"),
    ("Contact Me", "React state toggles modal", "Local hard-coded text and external social links", "No form, POST, email API, or backend action observed"),
    ("LinkedIn/GitHub", "External anchors with target=_blank", "LinkedIn and GitHub", "Navigation only"),
    ("Certifications", "Static card data + external Verify Certificate anchors", "Drive, Credly, GeeksforGeeks, LinkedIn", "Navigation only; no verification API observed"),
    ("Projects", "Static card data + external GitHub anchors", "GitHub repositories and preview assets", "Navigation only from portfolio"),
    ("Home/section content", "Embedded JavaScript objects rendered by React", "Deployed bundle", "No CMS/database/API fetch observed"),
], [1600, 2700, 2760, 2300], font_size=8.6)
add_body(doc, "Search evidence from the deployed JS bundle: no application-specific fetch call, Axios request, XMLHttpRequest, /api/ route, GraphQL endpoint, Supabase client, or Firebase client initialization was found. A generic fetch(o.href, i) string from the bundled React/runtime code is not evidence of a portfolio API call.", color=MUTED, size=9.3, italic=True)
add_section_heading(doc, "10.1 Request/response flow as deployed", 2)
add_body(doc, "Browser → Vercel static host → index.html → JavaScript bundle → React renders static content → user clicks external links/iframe targets → third-party service responds. There is no observed Browser → portfolio backend → database/content-service path for the portfolio’s own page content.")
add_section_heading(doc, "10.2 Integrations mentioned by projects, not by the portfolio runtime", 2)
add_table(doc, ["Mentioned technology", "Where it appears", "Interpretation"], [
    ("Firebase", "SmartSplit project description/tags", "Project-level integration; not initialized by the portfolio bundle"),
    ("Supabase", "Edulearn Bolt and Crewmate descriptions/tags", "Project-level database/backend integration; not called by the portfolio"),
    ("OpenRouter / RevenueCat", "Edulearn Bolt tags", "Project-level AI/monetization stack; not called by the portfolio"),
    ("PokéAPI", "Pokémon Dashboard description/tags", "Project-level public API; not called by the portfolio"),
    ("WebRTC / Speech Recognition", "Speech Analytics project tags", "Project-level browser/AI capabilities; not called by the portfolio"),
    ("LocalStorage / SessionStorage", "Instant Market tags", "Project-level browser storage; not evidence of portfolio persistence"),
], [2100, 2900, 4360], font_size=8.9)

add_section_heading(doc, "11. Deployment and functional findings", 1)
for item in [
    "Client-side navigation: passes when using the visible in-app links; all five routes render as expected inside the SPA.",
    "Direct route loading: fails for /experience, /certifications, /education, and /skills with Vercel 404: NOT_FOUND. This is consistent with missing static-host fallback rewrites for a browser-routed SPA.",
    "Resume access: the modal opens, but the embedded Google Drive document required permission during the review. The external link may be private or account-restricted.",
    "Contact flow: opens a modal only. No form fields, validation, submission, POST request, or email service was observed.",
    "Content freshness: resume, experience, certification, education, project, training, and skills data are compiled into the bundle; changing content requires a rebuild/redeploy unless the original source is changed.",
    "SEO/deep-linking: the HTML shell exposes one title, “Pratik Patil”; route-specific server-rendered metadata was not observed.",
]:
    add_bullet(doc, item)

add_section_heading(doc, "12. Recommended implementation actions", 1)
for item in [
    "Add a Vercel SPA fallback/rewrite so all client routes serve index.html on direct navigation, or switch to a framework/deployment configuration that handles route rewrites automatically.",
    "Make the resume file publicly viewable/downloadable or replace the iframe with a controlled, tested asset path. Confirm access in an unauthenticated browser.",
    "Replace example-style contact values with verified email and phone details, and add a real contact workflow only if needed (for example, a serverless endpoint with spam protection).",
    "If dynamic content is required, define a first-party backend contract explicitly: endpoint, data schema, authentication, CORS policy, error states, loading state, caching, and environment-variable strategy.",
    "Move portfolio content into a typed content model or CMS only when update frequency justifies the added backend complexity; the current static model is simple and performant.",
    "Keep project-level integrations documented separately from portfolio runtime integrations so recruiters and maintainers can distinguish what this site actually calls.",
]:
    add_numbered(doc, item)

add_section_heading(doc, "Appendix A. External URL inventory", 1)
add_body(doc, "The following URLs were present in the deployed bundle or visible DOM and are grouped by purpose. They are included so the document can function as a handoff reference.")
add_section_heading(doc, "A.1 Website and social", 2)
for label, url in [
    ("Portfolio", "https://pratikportfolio.vercel.app/"),
    ("LinkedIn profile", "https://www.linkedin.com/in/pshpatil/"),
    ("GitHub profile", "https://github.com/github-pratik"),
    ("Resume", "https://drive.google.com/file/d/1OTGe_nAvhWCpMQYXIhQn-fiXpaJyKobY/view?usp=sharing"),
    ("CodePath WEB102 certificate", "https://drive.google.com/file/d/1WORm0VHcf9UyQPJZ2KU7dKGYBFTRpz_r/view?usp=sharing"),
]:
    add_link_line(doc, label, url, display=url, after=3)
add_section_heading(doc, "A.2 Project repositories", 2)
for url in [p[3] for p in projects]:
    add_link_line(doc, "GitHub", url, display=url, after=2)
add_section_heading(doc, "A.3 Certificate verification links", 2)
for title, issuer, date, url in certs:
    add_link_line(doc, title, url, display=url, after=2)
add_section_heading(doc, "A.4 Preview/image assets", 2)
preview_urls = []
for p in projects:
    if p[4] not in preview_urls:
        preview_urls.append(p[4])
for url in preview_urls:
    add_link_line(doc, "Preview", url, display=url, after=2)
add_section_heading(doc, "A.5 Certification-card image assets", 2)
cert_image_urls = [
    "https://5340557.fs1.hubspotusercontent-na1.net/hub/5340557/hubfs/custom-video-thumbnails/120232%20-%20What%20is%20CodePath%20Sizzle%20Reel%20(Miami-Focused)%20-%20V8_V1%20(1)-thumb-1.jpeg?length=1920",
    "https://images.credly.com/size/680x680/images/00634f82-b07f-4bbd-a6bb-53de397fc3a6/image.png",
    "https://media.geeksforgeeks.org/wp-content/uploads/20240304152903/python-tutorial-2.webp",
    "https://miro.medium.com/v2/resize:fit:1200/1*tmD_elC_QhRU0Cag2cKoKA.jpeg",
    "https://connect.eduskillsfoundation.org/connect_2023/assets/frontend/img/new-logo2.png",
    "https://images.credly.com/size/680x680/images/254b883a-44a3-4cec-b6f2-946a80522b39/image.png",
    "https://images.credly.com/size/680x680/images/73e4a58b-a8ef-41a3-a7db-9183dd269882/image.png",
    "https://assets.techrepublic.com/uploads/2024/10/tr_20241028-google-cloud-platform-the-smart-persons-guide.jpg",
]
for url in cert_image_urls:
    add_link_line(doc, "Certificate image", url, display=url, after=2)

add_section_heading(doc, "Appendix B. Source and limitations", 1)
add_body(doc, "Primary source: the production portfolio at https://pratikportfolio.vercel.app/. This report records the observable state on 29 August 2026. External links, embedded documents, and certificate pages may change independently. The local workspace did not contain the portfolio’s application source, package manifest, Vercel configuration, environment variables, serverless functions, or backend repository, so no claims are made about unpublished code or private services beyond what could be inferred from the deployed assets.")
add_body(doc, "Prepared as a technical handoff document covering the published resume information and the deployed frontend’s observable connection behavior.", color=MUTED, size=9.5, italic=True)

doc.save(OUT)
print(OUT)
