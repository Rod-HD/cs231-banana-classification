"""Dựng file .pptx từ danh sách slide mô tả bằng dict (dùng bởi src.reporting.slides.build).

Mỗi slide: {"title": str, "bullets": [str | (str, cấp)], "image": đường_dẫn, "table": đường_dẫn_md hoặc list hàng,
            "notes": str (ghi chú thuyết trình), "layout": "title" | "content", "section": tên phần (thêm trang tiêu đề phần trước slide),
            "blocks": [(tiêu đề, [ý])] (khối bo góc xếp dọc, "blocks_side": đặt cạnh nhau),
            "flow": [chữ từng hộp] (sơ đồ bước nối bằng mũi tên, đặt đầu trang), "sub": dòng tiêu đề đậm trên các gạch đầu dòng,
            "pl": số phụ lục (đánh "PL k")}.
"""
from __future__ import annotations

import re
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Inches, Pt

AUTHOR = "Nhóm đồ án CS231"
W, H = Inches(13.333), Inches(7.5)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
BLOCK_BG = RGBColor(0xF4, 0xF7, 0xFB)              # nền khối, như uitbg của theme Beamer


def md_rows(path_or_rows, max_rows=None):
    """Trả các hàng của bảng từ file markdown hoặc từ list có sẵn, có thể giới hạn số hàng."""
    if isinstance(path_or_rows, (list, tuple)):
        rows = path_or_rows
    else:
        lines = [l for l in Path(path_or_rows).read_text(encoding="utf-8").splitlines() if l.startswith("|")]
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|\s*:?-{2,}", l)]
    return rows if max_rows is None else rows[:max_rows + 1]


def _text(tf, items, size):
    """Ghi các gạch đầu dòng (có cấp, có chữ đậm) vào khung chữ."""
    tf.clear(); tf.word_wrap = True
    first = True
    for it in items:
        text, level = (it, 0) if isinstance(it, str) else it
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.level = level
        parts = re.split(r"(\*\*[^*]+\*\*)", text)
        for part in parts:
            if not part:
                continue
            r = p.add_run(); r.text = part.strip("*") if part.startswith("**") else part
            r.font.size = Pt(size - 2 * level); r.font.bold = part.startswith("**")
        p.space_after = Pt(6)


def _picture(sl, path, left, top, w_max, h_max):
    """Hình giữ tỉ lệ, vừa khung w_max × h_max, canh giữa theo chiều ngang."""
    im = Image.open(path); ar = im.width / im.height
    w = w_max; h = Emu(int(w / ar))
    if h > h_max:
        h = h_max; w = Emu(int(h * ar))
    sl.shapes.add_picture(str(path), left + (w_max - w) // 2, top, w, h)


def _table(sl, s, left, top, w, h_max):
    """Thêm bảng vào slide, chia bề rộng cột và chọn cỡ chữ theo nội dung."""
    rows = md_rows(s["table"], s.get("max_rows"))
    if s.get("cols"):
        idx = [rows[0].index(c) for c in s["cols"]]; rows = [[r[i] for i in idx] for r in rows]
    nr, nc = len(rows), len(rows[0])
    rh = min(Inches(0.45), Emu(int(h_max / nr)))
    t = sl.shapes.add_table(nr, nc, left, top, w, Emu(rh * nr)).table
    size = [max(8, *(len(row[j]) for row in rows)) for j in range(nc)]            # bề rộng cột theo ô dài nhất
    for j, n in enumerate(size):
        t.columns[j].width = Emu(int(w * n / sum(size)))
    fs = s.get("table_size", 16 if nc <= 5 and nr <= 8 and w > Inches(10) else 14 if nc <= 4 and nr <= 8 else 11 if nc <= 7 else 9)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = v
            c.margin_top = c.margin_bottom = Pt(2)
            for p in c.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(fs); run.font.bold = i == 0 or ("**" in v)
                    run.text = run.text.replace("**", "")


def _links(sl, links):
    """Tài liệu tham khảo ở góc dưới bên phải (trái số trang), bấm được; url None: không có bản trực tuyến."""
    tf = sl.shapes.add_textbox(Inches(0.5), H - Inches(0.6), W - Inches(1.6), Inches(0.5)).text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    for i, (text, url) in enumerate(links):
        p.add_run().text = " • " if i else "Tài liệu: "
        r = p.add_run(); r.text = text
        if url:
            r.hyperlink.address = url
    for r in p.runs:
        r.font.size = Pt(10)


def _blocks(sl, groups, side, left, top, w, h):
    """Khối bo góc như block của bản Beamer: khung nền nhạt chứa các ý, dải tiêu đề màu đậm ở trên."""
    gap, n = Inches(0.3), len(groups)
    bw, bh = ((w - gap * (n - 1)) // n, min(h, Inches(3.6))) if side else (w, min(Inches(2.5), (h - gap * (n - 1)) // n))
    for i, (title, items) in enumerate(groups):
        x, y = (left + i * (bw + gap), top) if side else (left, top + i * (bh + gap))
        for text, fill, height, size, color in ((None, BLOCK_BG, bh, 20, None), (title, ACCENT, Inches(0.55), 20, RGBColor(255, 255, 255))):
            box = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, bw, height)
            box.adjustments[0] = Inches(0.12) / min(bw, height)       # cùng bán kính bo góc cho khung và dải tiêu đề
            box.fill.solid(); box.fill.fore_color.rgb = fill; box.line.color.rgb = ACCENT
            if text:
                _text(box.text_frame, [f"**{text}**"], size)
                box.text_frame.paragraphs[0].runs[0].font.color.rgb = color
        body = sl.shapes.add_textbox(x + Inches(0.15), y + Inches(0.65), bw - Inches(0.3), bh - Inches(0.7))
        _text(body.text_frame, ["• " + t for t in items], 20)


def _flow(sl, boxes, left, top, w):
    """Sơ đồ bước như bản Beamer: các hộp bo góc nối bằng mũi tên. Trả chiều cao đã dùng."""
    gap, h, n = Inches(0.4), Inches(1.0), len(boxes)
    bw = (w - gap * (n - 1)) // n
    for i, b in enumerate(boxes):
        x = left + i * (bw + gap)
        box = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, top, bw, h)
        box.fill.solid(); box.fill.fore_color.rgb = RGBColor(255, 255, 255); box.line.color.rgb = ACCENT
        _text(box.text_frame, b.split("\n"), 14 if n <= 4 else 12)
        for p in box.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER; p.space_after = Pt(0)
            for r in p.runs:
                r.font.color.rgb = RGBColor(0, 0, 0)
        if i:
            arrow = sl.shapes.add_textbox(x - gap, top + Inches(0.25), gap, Inches(0.5))
            _text(arrow.text_frame, ["→"], 18); arrow.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    return h + Inches(0.2)


def build(slides: list[dict], out: Path, title: str, logo: Path | None = None):
    """Dựng file .pptx từ danh sách slide."""
    prs = Presentation(); prs.slide_width, prs.slide_height = W, H
    blank = prs.slide_layouts[6]
    pages = []                                           # trang tiêu đề phần như \AtBeginSection của bản Beamer, để số trang khớp PDF
    for s in slides:
        if s.get("section") and not s.get("toc"):
            pages.append({"layout": "title", "title": s["section"]})
        pages.append(s)
    for k, s in enumerate(pages, 1):
        sl = prs.slides.add_slide(blank)
        if s.get("layout") == "title":
            tb = sl.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11.7), Inches(1.6))
            _text(tb.text_frame, [s["title"]], 40); tb.text_frame.paragraphs[0].runs[0].font.bold = True
            tb.text_frame.paragraphs[0].runs[0].font.color.rgb = ACCENT
            if s.get("bullets"):
                sb = sl.shapes.add_textbox(Inches(0.8), Inches(4.0), Inches(11.7), Inches(2.8)); _text(sb.text_frame, s["bullets"], 22)
            if logo and k == 1:                          # trang bìa có logo trường như bản Beamer
                _picture(sl, logo, Inches(0.8), Inches(0.4), Inches(4.5), Inches(1.6))
        else:
            bar = sl.shapes.add_shape(1, 0, 0, W, Inches(0.12)); bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
            tb = sl.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12.3), Inches(0.9))
            _text(tb.text_frame, [s["title"]], 28)
            for r in tb.text_frame.paragraphs[0].runs:
                r.font.bold = True; r.font.color.rgb = ACCENT
            top = Inches(1.2); left = Inches(0.5); avail_w = Inches(12.3); avail_h = H - top - Inches(0.5)
            if s.get("links"):
                _links(sl, s["links"]); avail_h -= Inches(0.15)
            if s.get("blocks"):
                _blocks(sl, s["blocks"], s.get("blocks_side"), left, top, avail_w, avail_h)
            if s.get("flow"):
                fh = _flow(sl, s["flow"], left, top, avail_w); top += fh; avail_h -= fh
            if s.get("sub"):
                sb = sl.shapes.add_textbox(left, top, avail_w, Inches(0.45)); _text(sb.text_frame, [f"**{s['sub']}**"], 18)
                top += Inches(0.5); avail_h -= Inches(0.5)
            has_side = s.get("bullets") and (s.get("image") or s.get("table"))
            if has_side and s.get("stack"):              # như bản Beamer: bảng, hình ở trên hết bề ngang, chữ ở dưới
                th = Emu(sum(Inches(0.1) + Inches(0.32) * -(-len(b if isinstance(b, str) else b[0]) // 115) for b in s["bullets"]))
                bb = sl.shapes.add_textbox(left, top + avail_h - th - Inches(0.1), avail_w, th); _text(bb.text_frame, s["bullets"], s.get("size", 18))
                avail_h -= th + Inches(0.2); has_side = False
            elif s.get("bullets"):
                bw = Inches(4.6) if has_side else avail_w
                bb = sl.shapes.add_textbox(left, top, bw, avail_h); _text(bb.text_frame, s["bullets"], s.get("size", 18 if has_side else 20))
                if has_side:
                    left = left + bw + Inches(0.2); avail_w = avail_w - bw - Inches(0.2)
            gap = Inches(0.2)
            if s.get("image") and s.get("table"):       # cả bảng lẫn hình: chồng dọc (stack, hoặc khi chữ đã chiếm cột trái), không thì bảng trái, hình phải
                if s.get("stack") or has_side:
                    th = Emu(int(avail_h * 0.45))
                    _table(sl, s, left, top, avail_w, th); _picture(sl, s["image"], left, top + th + gap, avail_w, avail_h - th - gap)
                else:
                    tw = Emu(int(avail_w * s.get("ratio", 0.42)))
                    _table(sl, s, left, top, tw, avail_h); _picture(sl, s["image"], left + tw + gap, top, avail_w - tw - gap, avail_h)
            elif s.get("image"):
                _picture(sl, s["image"], left, top, avail_w, avail_h)
            elif s.get("table"):
                _table(sl, s, left, top, avail_w, avail_h)
        num = sl.shapes.add_textbox(W - Inches(1.0), H - Inches(0.45), Inches(0.8), Inches(0.35))
        _text(num.text_frame, [f"PL {s['pl']}" if s.get("pl") else str(k)], 11)
        if s.get("notes"):
            sl.notes_slide.notes_text_frame.text = s["notes"]
    cp = prs.core_properties
    cp.author = AUTHOR; cp.last_modified_by = AUTHOR; cp.title = title; cp.comments = ""
    prs.save(out)
