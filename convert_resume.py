from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Remove default margins
from docx.shared import Inches
section = doc.sections[0]
section.top_margin = Inches(0.75)
section.bottom_margin = Inches(0.75)
section.left_margin = Inches(0.85)
section.right_margin = Inches(0.85)

def add_heading(text, size=14, bold=True, color=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if size >= 14 else WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor(*color)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    return p

def add_section_title(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    # Add border bottom via paragraph borders is complex; skip for simplicity
    return p

def add_job_header(company, period, title, subtitle=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(company)
    run.bold = True
    run.font.size = Pt(10.5)
    run2 = p.add_run(f"  {period}")
    run2.font.size = Pt(10)
    run2.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(2)
    run3 = p2.add_run(title)
    run3.italic = True
    run3.font.size = Pt(10)

def add_bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    run = p.add_run(text)
    run.font.size = Pt(10)

def add_normal(text):
    p = doc.add_paragraph(text)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    for run in p.runs:
        run.font.size = Pt(10)
    return p

# ── Name ──
add_heading("TE SHIN (DAYCE), LU", size=16)
p = doc.add_paragraph("⋄ Telegram  ⋄ X  ⋄ LinkedIn  ⋄ GitHub")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)

# ── Summary ──
add_section_title("SUMMARY")
bullets = [
    "Product Manager with 5+ years of experience delivering AI-enabled features across enterprise and consumer platforms.",
    "Led AI features including computer vision, semantic search, and LLM-based assistants on NAS platforms.",
    "Led product roadmaps, PRDs, and cross-functional execution to drive go-to-market initiatives.",
]
for b in bullets:
    add_bullet(b)

# ── Work Experience ──
add_section_title("WORK EXPERIENCES")

add_job_header("QNAP Systems", "Jul 2023 – Present (2 yrs 8 mos)", "Product Manager, NAS (Network Attached Storage) Solution")
for b in [
    "Led AI-driven features (computer vision, semantic search, AI agents) across web and mobile platforms.",
    "Authored PRDs and aligned AI capabilities with hardware specifications (CPU, memory, edge accelerators) to ensure scalable performance.",
    "Led cross-functional Agile teams to deliver AI solutions, launching an MVP AI assistant.",
    "Supported go-to-market initiatives and product demos, incorporating market feedback into continuous product iteration. (Demo: Link)",
]:
    add_bullet(b)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
run = p.add_run("Product Manager, Network Software Solution")
run.italic = True
run.font.size = Pt(10)

for b in [
    "Led development of 100+ networking software features for Layer 2/3 managed switches across multiple firmware releases.",
    "Authored PRDs defining protocol behavior and configuration workflows (VLAN, ACL, QoS, L3 routing) across CLI and Web UI interfaces.",
    "Collaborated cross-functionally with engineering, QA, and UI/UX teams to deliver networking features across backend systems and management interfaces.",
    "Coordinated with ODM partners as the primary requirement owner to ensure timely software delivery.",
]:
    add_bullet(b)

add_job_header("KGI Bank", "Mar 2022 – May 2023 (1 yr 3 mos)", "Management Associate (Project Manager), Data Analytics — Taipei, Taiwan")
for b in [
    "Conducted post-analysis on campaign and customer data to support continuous performance optimization.",
    "Led SQL-based data analytics to support multiple BUs, identifying bottlenecks and optimizing workflows.",
    "Delivered data-driven recommendations that improved operational efficiency and guided KPI-based decisions.",
    "Collaborated with risk, legal, and product teams to streamline end-to-end service operations.",
    "Translated data insights into actionable strategies, presenting performance reports to senior management.",
]:
    add_bullet(b)

# ── Education ──
add_section_title("EDUCATION")
edu = [
    ("National Cheng Kung University", "2020 – 2022, Taiwan", "Master's Degree, Accounting Information"),
    ("National Taiwan University of Science and Technology", "2016 – 2020, Taiwan", "Bachelor's Degree, Foreign Languages and Literatures"),
    ("Universidad de Málaga", "2019 – 2020, Spain", "Exchange Program, Business Administration"),
]
for school, period, degree in edu:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(0)
    r1 = p.add_run(school)
    r1.bold = True
    r1.font.size = Pt(10.5)
    r2 = p.add_run(f"  {period}")
    r2.font.size = Pt(10)
    r2.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    p2 = doc.add_paragraph(degree)
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(2)
    for run in p2.runs:
        run.font.size = Pt(10)

# ── Skills ──
add_section_title("SKILLS")
skills = [
    ("AI Prototyping & Tools", "Antigravity, Claude Code, Figma Make, Generative AI Applications"),
    ("Product Management", "Agile / Scrum Methodologies, Jira, Confluence, Axure"),
    ("Technical", "SQL, VBA, Git, Networking (CCNA)"),
    ("Languages", "Mandarin (Native), English (Fluent)"),
]
for label, value in skills:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(1)
    r1 = p.add_run(f"{label}: ")
    r1.bold = True
    r1.font.size = Pt(10)
    r2 = p.add_run(value)
    r2.font.size = Pt(10)

output = "/Users/daycelu/Desktop/jira-create-tool/Teshin(Dayce) Lu_AICBD_PM.docx"
doc.save(output)
print(f"Saved: {output}")
