#!/usr/bin/env python3
"""Convert project-status.html content to PPTX."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn, nsmap
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from lxml import etree

JIRA_BASE = 'https://qnap-jira.qnap.com.tw/browse/'

# ── Colors ──────────────────────────────────────────────
C_DARK_NAVY  = RGBColor(0x1e, 0x29, 0x3b)
C_NAVY2      = RGBColor(0x0f, 0x17, 0x2a)
C_WHITE      = RGBColor(0xff, 0xff, 0xff)
C_TEXT_DARK  = RGBColor(0x11, 0x18, 0x27)
C_TEXT_MED   = RGBColor(0x37, 0x41, 0x51)
C_TEXT_LIGHT = RGBColor(0x9c, 0xa3, 0xaf)
C_TEXT_UNIT  = RGBColor(0x6b, 0x72, 0x80)
C_ACCENT     = RGBColor(0x38, 0xbd, 0xf8)  # sky-400

C_RED_BG     = RGBColor(0xfe, 0xf2, 0xf2)
C_RED_TEXT   = RGBColor(0xdc, 0x26, 0x26)
C_BLUE_BG    = RGBColor(0xef, 0xf6, 0xff)
C_BLUE_TEXT  = RGBColor(0x1d, 0x4e, 0xd8)
C_GREEN_BG   = RGBColor(0xf0, 0xfd, 0xf4)
C_GREEN_TEXT = RGBColor(0x15, 0x80, 0x3d)

C_DONE_BG    = RGBColor(0xdc, 0xfc, 0xe7)
C_DONE_TXT   = RGBColor(0x15, 0x80, 0x3d)
C_WIP_BG     = RGBColor(0xfe, 0xf9, 0xc3)
C_WIP_TXT    = RGBColor(0xa1, 0x62, 0x07)
C_PEND_BG    = RGBColor(0xf3, 0xf4, 0xf6)
C_PEND_TXT   = RGBColor(0x9c, 0xa3, 0xaf)

C_T_HW_BG    = RGBColor(0xed, 0xe9, 0xfe); C_T_HW_TXT  = RGBColor(0x6d, 0x28, 0xd9)
C_T_IOS_BG   = RGBColor(0xfe, 0xf3, 0xc7); C_T_IOS_TXT = RGBColor(0x92, 0x40, 0x0e)
C_T_AND_BG   = RGBColor(0xd1, 0xfa, 0xe5); C_T_AND_TXT = RGBColor(0x06, 0x5f, 0x46)
C_T_CMN_BG   = RGBColor(0xcc, 0xfb, 0xf1); C_T_CMN_TXT = RGBColor(0x0f, 0x76, 0x6e)
C_T_APP_BG   = RGBColor(0xe0, 0xe7, 0xff); C_T_APP_TXT = RGBColor(0x37, 0x30, 0xa3)
C_T_WEB_BG   = RGBColor(0xf0, 0xf9, 0xff); C_T_WEB_TXT = RGBColor(0x03, 0x69, 0xa1)

C_NOTE_BG    = RGBColor(0xff, 0xfb, 0xeb)
C_NOTE_TXT   = RGBColor(0x92, 0x40, 0x0e)


# ── XML helpers ─────────────────────────────────────────

def set_cell_bg(cell, color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    # remove existing fill
    for old in tcPr.findall(qn('a:solidFill')):
        tcPr.remove(old)
    sf = etree.SubElement(tcPr, qn('a:solidFill'))
    srgb = etree.SubElement(sf, qn('a:srgbClr'))
    srgb.set('val', '%02X%02X%02X' % (color[0], color[1], color[2]))


def set_cell_border_top(cell, color, width_pt=1.5):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    lnT = etree.SubElement(tcPr, qn('a:lnT'))
    lnT.set('w', str(int(width_pt * 12700)))
    sf = etree.SubElement(lnT, qn('a:solidFill'))
    srgb = etree.SubElement(sf, qn('a:srgbClr'))
    srgb.set('val', '%02X%02X%02X' % (color[0], color[1], color[2]))


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_hyperlink_to_run(run, url, slide):
    """Add a hyperlink to an existing run."""
    rPr = run._r.get_or_add_rPr()
    # add relationship
    part = slide.part
    rId = part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    hlinkClick = etree.SubElement(rPr, qn('a:hlinkClick'))
    hlinkClick.set(qn('r:id'), rId)


def add_text(cell, text, font_size=9, bold=False, color=None, align=PP_ALIGN.LEFT, italic=False):
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color
    return run


def add_para(cell, lines, font_size=8.5, color=None):
    tf = cell.text_frame
    tf.word_wrap = True
    first = True
    for line in lines:
        if first:
            p = tf.paragraphs[0]; first = False
        else:
            p = tf.add_paragraph()
        run = p.add_run()
        run.text = line
        run.font.size = Pt(font_size)
        if color:
            run.font.color.rgb = color


def badge(cell, main_text, badge_text, badge_fg, main_color=None, font_size=8.5):
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = main_text + '  '
    r1.font.size = Pt(font_size)
    if main_color:
        r1.font.color.rgb = main_color
    r2 = p.add_run()
    r2.text = badge_text
    r2.font.size = Pt(7.5)
    r2.font.bold = True
    r2.font.color.rgb = badge_fg


def ticket_cell_content(cell, tickets, slide):
    """tickets: list of (key, fg_color)"""
    tf = cell.text_frame
    tf.word_wrap = False
    first = True
    for key, fg in tickets:
        if first:
            p = tf.paragraphs[0]; first = False
        else:
            p = tf.add_paragraph()
        run = p.add_run()
        run.text = key
        run.font.size = Pt(7.5)
        run.font.bold = True
        run.font.color.rgb = fg
        add_hyperlink_to_run(run, JIRA_BASE + key, slide)


# ── Presentation ────────────────────────────────────────
prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)


# ════════════════════════════════════════════════════════
# SLIDE 1 — Cover
# ════════════════════════════════════════════════════════
cover = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(cover, C_NAVY2)

# accent bar left
bar = cover.shapes.add_shape(
    1,  # MSO_SHAPE_TYPE.RECTANGLE
    Inches(0), Inches(0),
    Inches(0.18), Inches(7.5)
)
bar.fill.solid()
bar.fill.fore_color.rgb = C_ACCENT
bar.line.fill.background()

# top label
lbl = cover.shapes.add_textbox(Inches(0.45), Inches(1.8), Inches(10), Inches(0.35))
p = lbl.text_frame.paragraphs[0]
r = p.add_run()
r.text = 'PM SYNC REPORT  ·  2026.03'
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = C_ACCENT
r.font.letter_spacing = Pt(2)

# main title
title_tb = cover.shapes.add_textbox(Inches(0.45), Inches(2.25), Inches(11), Inches(1.4))
title_tb.text_frame.word_wrap = True
p = title_tb.text_frame.paragraphs[0]
r = p.add_run()
r.text = 'WiFi NAS / JOJO-20 / JOJO-21'
r.font.size = Pt(38)
r.font.bold = True
r.font.color.rgb = C_WHITE

sub_tb = cover.shapes.add_textbox(Inches(0.45), Inches(3.75), Inches(11), Inches(0.5))
p = sub_tb.text_frame.paragraphs[0]
r = p.add_run()
r.text = '專案進度報告'
r.font.size = Pt(22)
r.font.bold = False
r.font.color.rgb = RGBColor(0xb0, 0xc4, 0xde)

# divider line
line = cover.shapes.add_shape(1, Inches(0.45), Inches(4.42), Inches(4.5), Inches(0.04))
line.fill.solid()
line.fill.fore_color.rgb = RGBColor(0x38, 0x4c, 0x6e)
line.line.fill.background()

# meta info
meta_tb = cover.shapes.add_textbox(Inches(0.45), Inches(4.6), Inches(8), Inches(0.6))
tf = meta_tb.text_frame
p = tf.paragraphs[0]

for label, val in [('專案', 'WiFi NAS · JOJO-20 · JOJO-21'),
                   ('參考單', 'HWRJOJO2-2 · HWRJOJO2-54 · CMNWQPKG-14')]:
    r1 = p.add_run(); r1.text = label + '  '
    r1.font.size = Pt(9); r1.font.bold = True; r1.font.color.rgb = C_TEXT_LIGHT
    r2 = p.add_run(); r2.text = val + '    '
    r2.font.size = Pt(9); r2.font.color.rgb = RGBColor(0xb0, 0xc4, 0xde)

# status legend bottom-right
legend_tb = cover.shapes.add_textbox(Inches(9.5), Inches(6.8), Inches(3.6), Inches(0.4))
p = legend_tb.text_frame.paragraphs[0]
p.alignment = PP_ALIGN.RIGHT
for dot, label, color in [
    ('●', ' 停案', C_RED_TEXT),
    ('  ●', ' HW Porting', RGBColor(0x3b, 0x82, 0xf6)),
    ('  ●', ' SW 開發中', C_GREEN_TEXT),
]:
    rd = p.add_run(); rd.text = dot; rd.font.size = Pt(8); rd.font.color.rgb = color
    rl = p.add_run(); rl.text = label + '  '; rl.font.size = Pt(8); rl.font.color.rgb = C_TEXT_LIGHT


# ════════════════════════════════════════════════════════
# SLIDE 2 — Status Table
# ════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])

# Header
tb = slide.shapes.add_textbox(Inches(0.35), Inches(0.18), Inches(10), Inches(0.4))
p = tb.text_frame.paragraphs[0]
r = p.add_run()
r.text = 'WiFi NAS / JOJO-20 / JOJO-21 專案進度報告'
r.font.size = Pt(16); r.font.bold = True; r.font.color.rgb = C_TEXT_DARK

tb2 = slide.shapes.add_textbox(Inches(0.35), Inches(0.62), Inches(10), Inches(0.22))
p2 = tb2.text_frame.paragraphs[0]
r2 = p2.add_run()
r2.text = '參考單：HWRJOJO2-2 · HWRJOJO2-54 · CMNWQPKG-14'
r2.font.size = Pt(8.5); r2.font.color.rgb = C_BLUE_TEXT

tb3 = slide.shapes.add_textbox(Inches(11.5), Inches(0.18), Inches(1.6), Inches(0.3))
p3 = tb3.text_frame.paragraphs[0]; p3.alignment = PP_ALIGN.RIGHT
r3 = p3.add_run()
r3.text = '2026.03 · PM Sync'
r3.font.size = Pt(9); r3.font.color.rgb = C_TEXT_LIGHT

# Table: 12 rows (1 header + 11 data), 6 cols
NROWS, NCOLS = 12, 6
tbl_shape = slide.shapes.add_table(NROWS, NCOLS,
    Inches(0.3), Inches(0.9), Inches(12.73), Inches(6.35))
tbl = tbl_shape.table

for i, w in enumerate([0.75, 0.88, 1.15, 3.3, 3.0, 1.6]):
    tbl.columns[i].width = Inches(w)
for i, h in enumerate([0.3, 0.62, 0.5, 0.38, 0.52, 0.45, 0.45, 0.56, 0.44, 0.44, 0.52, 0.66]):
    tbl.rows[i].height = Inches(h)

# header row
for ci, hdr in enumerate(['專案', '開發單位', '功能項目', '需求項目', 'Status / 說明', 'Jira Ticket']):
    c = tbl.cell(0, ci)
    set_cell_bg(c, C_DARK_NAVY)
    add_text(c, hdr, font_size=8, bold=True, color=C_WHITE)

# ── JOJO-20 ──
tbl.cell(1, 0).merge(tbl.cell(3, 0))
set_cell_bg(tbl.cell(1, 0), C_RED_BG)
add_text(tbl.cell(1, 0), 'JOJO-20\nRK3568', font_size=9, bold=True, color=C_RED_TEXT, align=PP_ALIGN.CENTER)

set_cell_bg(tbl.cell(1, 1), C_WHITE)
add_text(tbl.cell(1, 1), 'Mobile App', font_size=8.5, color=C_TEXT_UNIT)
set_cell_bg(tbl.cell(1, 2), C_WHITE)
add_text(tbl.cell(1, 2), 'QManager\niOS / Android', font_size=8.5, bold=True, color=C_TEXT_DARK)
set_cell_bg(tbl.cell(1, 3), C_WHITE)
add_para(tbl.cell(1, 3), ['・Qmanager Supports JOJO-20: Wi-Fi configuration', '・NAS Initialization 流程'], color=C_TEXT_MED)
set_cell_bg(tbl.cell(1, 4), C_WHITE)
badge(tbl.cell(1, 4), '軟體開發完成', 'DONE', C_DONE_TXT)
set_cell_bg(tbl.cell(1, 5), C_WHITE)
ticket_cell_content(tbl.cell(1, 5), [
    ('IOSQM000-1805', C_T_IOS_TXT), ('IOSQM000-1806', C_T_IOS_TXT),
    ('ANDQM000-2609', C_T_AND_TXT), ('ANDQM000-2610', C_T_AND_TXT),
], slide)

set_cell_bg(tbl.cell(2, 1), C_WHITE)
add_text(tbl.cell(2, 1), 'QTS FW', font_size=8.5, color=C_TEXT_UNIT)
set_cell_bg(tbl.cell(2, 2), C_WHITE)
add_text(tbl.cell(2, 2), 'Web Initialization', font_size=8.5, bold=True, color=C_TEXT_DARK)
set_cell_bg(tbl.cell(2, 3), C_WHITE)
add_text(tbl.cell(2, 3), '進入初始化流程，與 QTS 初始化流程相同，但需加入建立 Pool 的流程', font_size=8.5, color=C_TEXT_MED)
set_cell_bg(tbl.cell(2, 4), C_WHITE)
badge(tbl.cell(2, 4), '軟體開發完成', 'DONE', C_DONE_TXT)
set_cell_bg(tbl.cell(2, 5), C_WHITE)
ticket_cell_content(tbl.cell(2, 5), [('COMQTSWI-169', C_T_WEB_TXT)], slide)

tbl.cell(3, 1).merge(tbl.cell(3, 4))
set_cell_bg(tbl.cell(3, 1), C_NOTE_BG)
add_text(tbl.cell(3, 1), '停案原因：硬體平台 RK3568 決定汰換，軟體功能雖已完成，整案由改用 RK3576 的 JOJO-21 接替。', font_size=8, color=C_NOTE_TXT, align=PP_ALIGN.CENTER)
set_cell_bg(tbl.cell(3, 5), C_NOTE_BG)
ticket_cell_content(tbl.cell(3, 5), [('HWRJOJO2-2', C_T_HW_TXT)], slide)

# ── JOJO-21 ──
tbl.cell(4, 0).merge(tbl.cell(7, 0))
set_cell_bg(tbl.cell(4, 0), C_BLUE_BG)
add_text(tbl.cell(4, 0), 'JOJO-21\nRK3576', font_size=9, bold=True, color=C_BLUE_TEXT, align=PP_ALIGN.CENTER)

tbl.cell(4, 1).merge(tbl.cell(6, 1))
set_cell_bg(tbl.cell(4, 1), C_WHITE)
add_text(tbl.cell(4, 1), 'HW / BSP', font_size=8.5, color=C_TEXT_UNIT)

for ri, feat, req, hw_key in [
    (4, 'QTS / Platform\nPorting', 'QTS & 基礎平台移植至 RK3576', None),
    (5, 'WiFi 6E Porting', 'WiFi 6E driver 移植至 RK3576', None),
    (6, 'WiFi 7 Porting',  'WiFi 7 driver 移植至 RK3576', None),
]:
    set_cell_bg(tbl.cell(ri, 2), C_WHITE)
    add_text(tbl.cell(ri, 2), feat, font_size=8.5, bold=True, color=C_TEXT_DARK)
    set_cell_bg(tbl.cell(ri, 3), C_WHITE)
    add_text(tbl.cell(ri, 3), req, font_size=8.5, color=C_TEXT_MED)
    set_cell_bg(tbl.cell(ri, 4), C_WHITE)
    badge(tbl.cell(ri, 4), 'Porting 進行中', 'WIP', C_WIP_TXT, main_color=C_BLUE_TEXT)
    set_cell_bg(tbl.cell(ri, 5), C_WHITE)

ticket_cell_content(tbl.cell(4, 5), [('HWRJOJO2-55', C_T_HW_TXT), ('HWRJOJO2-56', C_T_HW_TXT)], slide)
ticket_cell_content(tbl.cell(5, 5), [('HWRJOJO2-57', C_T_HW_TXT)], slide)
ticket_cell_content(tbl.cell(6, 5), [('HWRJOJO2-58', C_T_HW_TXT)], slide)

set_cell_bg(tbl.cell(7, 1), C_WHITE)
add_text(tbl.cell(7, 1), 'Mobile App /\nQTS FW', font_size=8.5, color=C_TEXT_UNIT)
set_cell_bg(tbl.cell(7, 2), C_WHITE)
add_text(tbl.cell(7, 2), 'QManager / Web\niOS / Android / Web', font_size=8.5, bold=True, color=C_TEXT_DARK)
set_cell_bg(tbl.cell(7, 3), C_WHITE)
add_text(tbl.cell(7, 3), '需求同 JOJO-20，無需重新規劃', font_size=8.5, color=C_TEXT_MED)
set_cell_bg(tbl.cell(7, 4), C_WHITE)
badge(tbl.cell(7, 4), '待平台 ready 後開立', 'PENDING', C_PEND_TXT)
set_cell_bg(tbl.cell(7, 5), C_WHITE)
add_text(tbl.cell(7, 5), '待平台測試後\n評估修改項目', font_size=8, color=C_TEXT_LIGHT, italic=True)

# ── WiFi NAS ──
tbl.cell(8, 0).merge(tbl.cell(11, 0))
set_cell_bg(tbl.cell(8, 0), C_GREEN_BG)
add_text(tbl.cell(8, 0), 'WiFi NAS\nEW-7611UXB', font_size=9, bold=True, color=C_GREEN_TEXT, align=PP_ALIGN.CENTER)

tbl.cell(8, 1).merge(tbl.cell(10, 1))
set_cell_bg(tbl.cell(8, 1), C_WHITE)
add_text(tbl.cell(8, 1), 'QTS FW /\nDriver', font_size=8.5, color=C_TEXT_UNIT)

C_ORANGE = RGBColor(0xea, 0x58, 0x0c)
for ri, feat, req, key, bdg, bcol in [
    (8,  'Driver Porting\nKernel 5.10', 'Edimax EW-7611UXB driver porting（WiFi 6 + BT）', 'CMNWQPKG-14', 'DONE', C_DONE_TXT),
    (9,  'Driver Porting\nKernel 6',    'Edimax EW-7611UXB driver porting（WiFi 6 + BT）', 'CMNWQPKG-14', 'DONE', C_DONE_TXT),
    (10, '新平台驗證',                   '在 support 的機種上驗證（轉 porting driver）',      'CMNWQPKG-15', 'WIP',  C_WIP_TXT),
]:
    set_cell_bg(tbl.cell(ri, 2), C_WHITE)
    add_text(tbl.cell(ri, 2), feat, font_size=8.5, bold=True, color=C_TEXT_DARK)
    set_cell_bg(tbl.cell(ri, 3), C_WHITE)
    add_text(tbl.cell(ri, 3), req, font_size=8.5, color=C_TEXT_MED)
    set_cell_bg(tbl.cell(ri, 4), C_WHITE)
    mc = C_ORANGE if bdg == 'WIP' else None
    badge(tbl.cell(ri, 4), feat.split('\n')[0] + ' 完成' if bdg == 'DONE' else '驗證進行中', bdg, bcol, main_color=mc)
    set_cell_bg(tbl.cell(ri, 5), C_WHITE)
    ticket_cell_content(tbl.cell(ri, 5), [(key, C_T_CMN_TXT)], slide)

# fix done badge text for rows 8/9
tbl.cell(8, 4).text_frame.paragraphs[0].runs[0].text = 'Kernel 5.10 完成  '
tbl.cell(9, 4).text_frame.paragraphs[0].runs[0].text = 'Kernel 6 完成  '

set_cell_bg(tbl.cell(11, 1), C_WHITE)
add_text(tbl.cell(11, 1), 'Mobile App /\nQTS FW', font_size=8.5, color=C_TEXT_UNIT)
set_cell_bg(tbl.cell(11, 2), C_WHITE)
add_text(tbl.cell(11, 2), 'All-in-One App\niOS / Android / Web', font_size=8.5, bold=True, color=C_TEXT_DARK)
set_cell_bg(tbl.cell(11, 3), C_WHITE)
add_para(tbl.cell(11, 3), ['・WiFi / BT 設定', '・Auto config', '・AI Agent'], color=C_TEXT_MED)
set_cell_bg(tbl.cell(11, 4), C_WHITE)
badge(tbl.cell(11, 4), '需求彙整中', 'WIP', C_WIP_TXT, main_color=C_ORANGE)
set_cell_bg(tbl.cell(11, 5), C_WHITE)
ticket_cell_content(tbl.cell(11, 5), [('AINASMOB-1', C_T_APP_TXT)], slide)

# group borders
for ci in range(NCOLS):
    for ri in [4, 8]:
        set_cell_border_top(tbl.cell(ri, ci), RGBColor(0xd1, 0xd5, 0xdb), 1.5)

# Footer
ft = slide.shapes.add_textbox(Inches(0.35), Inches(7.22), Inches(8), Inches(0.2))
p = ft.text_frame.paragraphs[0]
for dot, lbl, col in [('●', ' 停案', C_RED_TEXT), ('  ●', ' HW Porting 進行中', RGBColor(0x3b, 0x82, 0xf6)), ('  ●', ' SW 開發中', C_GREEN_TEXT)]:
    rd = p.add_run(); rd.text = dot; rd.font.size = Pt(8); rd.font.color.rgb = col
    rl = p.add_run(); rl.text = lbl; rl.font.size = Pt(8); rl.font.color.rgb = C_TEXT_LIGHT

ft2 = slide.shapes.add_textbox(Inches(11.0), Inches(7.22), Inches(2.1), Inches(0.2))
p2 = ft2.text_frame.paragraphs[0]; p2.alignment = PP_ALIGN.RIGHT
r2 = p2.add_run(); r2.text = 'Updated 2026.03 · PM Sync'
r2.font.size = Pt(8); r2.font.color.rgb = C_TEXT_LIGHT

# ── Save ────────────────────────────────────────────────
out = '/Users/daycelu/Desktop/jira-create-tool/project-status.pptx'
prs.save(out)
print(f'Saved: {out}')
