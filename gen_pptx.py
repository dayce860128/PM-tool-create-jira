#!/usr/bin/env python3
"""Generate QFile Rename Feature Presentation as PPTX"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Colors
BG_DARK = RGBColor(0x0F, 0x0F, 0x23)
PURPLE = RGBColor(0x7C, 0x3A, 0xED)
PURPLE_LIGHT = RGBColor(0xA7, 0x8B, 0xFA)
GREEN = RGBColor(0x34, 0xD3, 0x99)
RED = RGBColor(0xF8, 0x71, 0x71)
YELLOW = RGBColor(0xFB, 0xBF, 0x24)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x99, 0x99, 0xAA)
DARK_GRAY = RGBColor(0x66, 0x66, 0x77)


def set_slide_bg(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_textbox(slide, left, top, width, height, text, font_size=18,
                color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name='Calibri'):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_rounded_rect(slide, left, top, width, height, fill_color, border_color=None):
    from pptx.enum.shapes import MSO_SHAPE
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_multiline_textbox(slide, left, top, width, height, lines, default_size=16, default_color=WHITE):
    """lines: list of (text, font_size, color, bold, alignment)"""
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, line_data in enumerate(lines):
        text = line_data[0]
        size = line_data[1] if len(line_data) > 1 else default_size
        color = line_data[2] if len(line_data) > 2 else default_color
        bold = line_data[3] if len(line_data) > 3 else False
        align = line_data[4] if len(line_data) > 4 else PP_ALIGN.LEFT
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = text
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.font.name = 'Calibri'
        p.alignment = align
        p.space_after = Pt(4)
    return txBox


# ============================================================
# Slide 1: Cover
# ============================================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
set_slide_bg(slide1, BG_DARK)

add_textbox(slide1, 0, 1.5, 13.333, 0.5,
            'FEATURE REQUEST · UX OPTIMIZATION', 13, PURPLE_LIGHT, False, PP_ALIGN.CENTER)

add_textbox(slide1, 1.5, 2.3, 10.333, 1.5,
            'QFile 上傳時重新命名檔案', 48, WHITE, True, PP_ALIGN.CENTER)

add_textbox(slide1, 2.5, 4.0, 8.333, 0.8,
            '功能已存在，但用戶找不到 — 一個 UX 可見性問題的分析與優化提案',
            20, GRAY, False, PP_ALIGN.CENTER)

add_textbox(slide1, 0, 6.5, 13.333, 0.5,
            '2026.03 · QFile Pro · Android / iOS', 13, DARK_GRAY, False, PP_ALIGN.CENTER)

# ============================================================
# Slide 2: Customer Feedback
# ============================================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide2, BG_DARK)

add_textbox(slide2, 0.8, 0.5, 5, 0.4, '📢  客戶反饋', 13, RED, True)
add_textbox(slide2, 0.8, 1.0, 10, 0.8, '用戶認為「功能不存在」', 36, WHITE, True)

# Card 1 - Community
add_rounded_rect(slide2, 0.8, 2.2, 5.7, 2.2, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
add_multiline_textbox(slide2, 1.1, 2.3, 5.2, 2.0, [
    ('QNAP COMMUNITY', 11, PURPLE_LIGHT, True),
    ('', 6),
    ('"QFile Android lacks the option to rename files', 14, GRAY),
    ('before/during upload. Currently, files upload with', 14, GRAY),
    ('original names, requiring post-upload renaming."', 14, GRAY),
    ('', 6),
    ('— megawarp · Feature Request #5339', 11, DARK_GRAY),
])

# Card 2 - Official Response
add_rounded_rect(slide2, 6.8, 2.2, 5.7, 2.2, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
add_multiline_textbox(slide2, 7.1, 2.3, 5.2, 2.0, [
    ('官方追問', 11, PURPLE_LIGHT, True),
    ('', 6),
    ('"Are you primarily looking for single file rename,', 14, GRAY),
    ('or batch renaming (e.g., adding prefixes or', 14, GRAY),
    ('numbering) when uploading multiple files?"', 14, GRAY),
    ('', 6),
    ('— Lucas · QNAP Team', 11, DARK_GRAY),
])

# Card 3 - Internal
add_rounded_rect(slide2, 0.8, 4.7, 5.7, 2.2, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
add_multiline_textbox(slide2, 1.1, 4.8, 5.2, 2.0, [
    ('內部回饋', 11, YELLOW, True),
    ('', 6),
    ('"操作後確認目前的方式是上傳前要', 14, GRAY),
    ('滑到畫面最下方、點擊個別檔案進行改名，', 14, GRAY),
    ('初次操作時的確沒有留意到。"', 14, GRAY),
    ('', 6),
    ('— 內部測試反饋', 11, DARK_GRAY),
])

# Card 4 - Key Insight
add_rounded_rect(slide2, 6.8, 4.7, 5.7, 2.2, RGBColor(0x1A, 0x0A, 0x2E), RGBColor(0x7C, 0x3A, 0xED))
add_multiline_textbox(slide2, 7.1, 4.8, 5.2, 2.0, [
    ('🔑 關鍵洞察', 11, PURPLE_LIGHT, True),
    ('', 6),
    ('功能已經存在，', 16, WHITE, True),
    ('但連內部同事都找不到。', 16, WHITE, True),
    ('', 8),
    ('這不是功能缺失，', 15, PURPLE_LIGHT, True),
    ('是可見性（Discoverability）問題。', 15, PURPLE_LIGHT, True),
])


# ============================================================
# Slide 3: Current UX Problem
# ============================================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide3, BG_DARK)

add_textbox(slide3, 0.8, 0.5, 5, 0.4, '⚠️  現有 UX 問題', 13, YELLOW, True)
add_textbox(slide3, 0.8, 1.0, 10, 0.8, '操作路徑過深，用戶無法自然發現', 36, WHITE, True)

# Flow steps
steps = [
    ('📁', '選擇檔案\n點擊上傳'),
    ('👆', '進入上傳頁面\n看到檔案清單'),
    ('⬇️', '滑到最下方\n才看到檔案列表'),
    ('✏️', '點擊個別檔案\n才能重新命名'),
]

for i, (icon, desc) in enumerate(steps):
    x = 0.8 + i * 3.15
    add_rounded_rect(slide3, x, 2.3, 2.7, 2.0, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
    add_textbox(slide3, x, 2.4, 2.7, 0.5, icon, 28, WHITE, False, PP_ALIGN.CENTER)
    # Step number
    add_textbox(slide3, x, 2.9, 2.7, 0.4, f'Step {i+1}', 12, YELLOW, True, PP_ALIGN.CENTER)
    add_textbox(slide3, x + 0.2, 3.4, 2.3, 0.8, desc, 14, GRAY, False, PP_ALIGN.CENTER)

    if i < 3:
        add_textbox(slide3, x + 2.7, 3.0, 0.45, 0.5, '→', 20, DARK_GRAY, False, PP_ALIGN.CENTER)

# Problem box
add_rounded_rect(slide3, 0.8, 4.8, 11.7, 1.8, RGBColor(0x2A, 0x10, 0x10), RGBColor(0xF8, 0x71, 0x71))
add_multiline_textbox(slide3, 1.2, 4.9, 11.0, 1.6, [
    ('🔴  核心問題：沒有任何視覺提示告訴用戶「可以改名」', 16, RED, True),
    ('', 6),
    ('重新命名入口藏在螢幕下方，沒有 icon 或文字引導。用戶在上傳頁面看到的第一畫面完全沒有', 14, GRAY),
    ('rename 的線索，自然認為功能不存在。連內部同事初次使用也沒發現。', 14, GRAY),
])


# ============================================================
# Slide 4: Proposal
# ============================================================
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide4, BG_DARK)

add_textbox(slide4, 0.8, 0.5, 5, 0.4, '💡  優化提案', 13, GREEN, True)
add_textbox(slide4, 0.8, 1.0, 10, 0.8, '三個層級的解決方案', 36, WHITE, True)

# Option 1 - Recommended
add_rounded_rect(slide4, 0.8, 2.2, 3.7, 4.5, RGBColor(0x0F, 0x1F, 0x18), RGBColor(0x34, 0xD3, 0x99))
add_multiline_textbox(slide4, 1.1, 2.4, 3.2, 4.2, [
    ('✦ 推薦方案', 11, GREEN, True),
    ('', 6),
    ('方案一', 12, DARK_GRAY, True),
    ('增加 Rename 視覺提示', 20, WHITE, True),
    ('', 8),
    ('在檔案名稱旁顯示 ✏️ 編輯 icon，', 14, GRAY),
    ('讓用戶一眼看到可以改名。', 14, GRAY),
    ('不改流程，只提升可見性。', 14, GRAY),
    ('', 12),
    ('⚡ 開發成本：低', 13, GREEN, True),
])

# Option 2
add_rounded_rect(slide4, 4.8, 2.2, 3.7, 4.5, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
add_multiline_textbox(slide4, 5.1, 2.4, 3.2, 4.2, [
    ('', 11),
    ('', 6),
    ('方案二', 12, DARK_GRAY, True),
    ('上傳前彈出命名確認框', 20, WHITE, True),
    ('', 8),
    ('選擇檔案後自動彈出 rename dialog，', 14, GRAY),
    ('讓用戶在上傳前確認或修改檔名。', 14, GRAY),
    ('主動觸發，不需用戶尋找。', 14, GRAY),
    ('', 12),
    ('⏱ 開發成本：中', 13, YELLOW, True),
])

# Option 3
add_rounded_rect(slide4, 8.8, 2.2, 3.7, 4.5, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
add_multiline_textbox(slide4, 9.1, 2.4, 3.2, 4.2, [
    ('', 11),
    ('', 6),
    ('方案三', 12, DARK_GRAY, True),
    ('支援批次命名規則', 20, WHITE, True),
    ('', 8),
    ('多檔上傳時支援規則命名，', 14, GRAY),
    ('例如統一前綴 + 流水號：', 14, GRAY),
    ('旅遊照片_001、002...', 14, GRAY),
    ('', 12),
    ('🔧 開發成本：高', 13, RED, True),
])


# ============================================================
# Slide 5: Summary & Next Steps
# ============================================================
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide5, BG_DARK)

add_textbox(slide5, 0.8, 0.5, 5, 0.4, '📋  總結', 13, PURPLE_LIGHT, True)
add_textbox(slide5, 0, 1.0, 13.333, 1.0,
            '不用開發新功能，優化 UX 即可解決', 36, WHITE, True, PP_ALIGN.CENTER)

# Stats
stats = [
    ('0', '需要新增的\n後端 API'),
    ('1', '需優化的\nUI 頁面'),
    ('✏️', '加一個 icon\n就能解決'),
]

for i, (num, label) in enumerate(stats):
    x = 2.5 + i * 3.0
    add_textbox(slide5, x, 2.5, 2.5, 0.8, num, 48, PURPLE_LIGHT, True, PP_ALIGN.CENTER)
    add_textbox(slide5, x, 3.5, 2.5, 0.6, label, 14, GRAY, False, PP_ALIGN.CENTER)

# Next Steps box
add_rounded_rect(slide5, 2.5, 4.5, 8.333, 2.5, RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x33, 0x33, 0x44))
add_multiline_textbox(slide5, 2.9, 4.7, 7.5, 2.2, [
    ('NEXT STEPS', 13, PURPLE_LIGHT, True),
    ('', 8),
    ('→  方案一（加 icon）優先實作，預估工時 ≤ 1 天', 15, GRAY),
    ('→  回覆 Community 用戶，告知已收到並排入優化', 15, GRAY),
    ('→  後續評估方案二（rename dialog）作為體驗提升', 15, GRAY),
    ('→  同步 iOS / Android 兩端實作', 15, GRAY),
])


# Save
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qfile-rename-presentation.pptx')
prs.save(output_path)
print(f'✅ 簡報已儲存：{output_path}')
