"""Dựng slide trình bày và kịch bản thuyết trình từ một danh sách slide duy nhất:

  slides/bao-cao-do-an.tex + .pdf   bản chính: Beamer LaTeX, style UIT (kèm bản -ghi-chu.pdf có lời thuyết trình, lý giải, câu chuyển người sau mỗi slide)
  slides/bao-cao-do-an.pptx         bản PowerPoint cùng nội dung
  slides/bao-cao-do-an-nop.tex + .pdf + .pptx   bản nộp: chỉ các trang chính, không phụ lục, không ghi chú
  docs/kich-ban-thuyet-trinh.md     lời thuyết trình cho từng slide (phần cuối lấy từ docs/kich-ban-phan-co-dinh.md)

    python -m src.reporting.slides.build
Bố cục: trang chính đánh số "k / N", phụ lục "PL k"; 5 phần như slide mẫu của môn học.
Chia phần: Thái Duy (màu, toán tử cạnh, KNN, phân đoạn), Quốc Duy (HOG, Logistic Regression, ghép đặc trưng, đánh giá và chọn mô hình),
Khoa (LeNet, VGG16, huấn luyện CNN); slide chung không tính vào khối lượng của ai, người nói đặt ở từng slide (common.SPEAKER).
Số giây mỗi trang = số tiếng của lời nói ÷ WORDS_PER_SEC (kể cả câu chuyển người), trừ trang demo có thời gian thao tác.
Phần phương pháp: mỗi phương pháp một slide "ý tưởng" (hình results/figures/idea_*.png) và một slide "cách nhóm áp dụng" (cấu hình đọc từ src/params.py).
Phần thực nghiệm: dataset, độ đo, rồi mỗi người: chọn cấu hình trên dev, đánh giá trên test, phân tích lỗi (mỗi mô hình một trang); cuối cùng so sánh, demo, kết luận.
Trên slide chính không có đường dẫn code, mã thí nghiệm, chỗ trỏ phụ lục: những thứ đó nằm ở trường why (trang ghi chú và kịch bản).
Nội dung theo người: common.py (phần chung), thaiduy.py, quocduy.py, khoa.py, mỗi file có backup() là các trang dự phòng đứng đầu phụ lục;
appendix.py (phụ lục tự sinh từ results/); refs.py (tài liệu tham khảo ở góc slide); helpers.py (hằng số, hàm đọc results/).
"""
from __future__ import annotations

import argparse
import re

from . import common, khoa, quocduy, thaiduy
from ...config import ROOT
from ..pptx_builder import build
from .appendix import appendix_slides, detail_slides, error_all_slides, new_exp_slides
from .helpers import COURSE, MEMBERS, TEACHER, TITLE, WORDS_PER_SEC  # noqa: F401  (tests/test_equivalence nhập COURSE, MEMBERS, TEACHER, TITLE từ đây)
from .refs import add_refs
from ..script import n_tieng, spoken, write_script

# thứ tự các khối của phần chính
PARTS = [common.intro, thaiduy.methods, quocduy.methods, khoa.methods, common.differences, common.data_metrics,
         thaiduy.experiments, quocduy.experiments, khoa.experiments, common.closing]
N_MAIN_PAGES = 61          # 56 slide chính + 5 trang tiêu đề phần (tests/test_slides kiểm)


def main_slides():
    """Trả các slide phần chính, đã gán người nói, số giây, cỡ hình lỗi và tài liệu tham khảo."""
    s = [x for part in PARTS for x in part()]
    for x in s:
        x.setdefault("speaker", x["who"])            # slide chung đã đặt speaker (common.SPEAKER)
        x.setdefault("sec", max(3, round(n_tieng(spoken(x)) / WORDS_PER_SEC)))
        m = re.fullmatch(r"errors_(\w+)\.png", getattr(x.get("image"), "name", "") or "")
        if m:                                            # hình lỗi cao khoảng 58 mm trên trang 160 × 90 mm (thống nhất với error_figs)
            x.update(img_h="0.68\\textheight", ratio=min(x.get("ratio", 0.34), 0.32))
    return add_refs(s)


def _subst(v, pl):
    """Thay "{PL:khóa}" bằng "PL k" trong mọi chuỗi (đệ quy qua list, tuple, dict). Khóa không có thì báo lỗi."""
    if isinstance(v, str):
        return re.sub(r"\{PL:([^}]+)\}", lambda m: f"PL {pl[m.group(1)]}", v)
    if isinstance(v, (list, tuple)):
        return type(v)(_subst(x, pl) for x in v)
    if isinstance(v, dict):
        return {k: _subst(x, pl) for k, x in v.items()}
    return v


def submit_slides():
    """Bản nộp: chỉ các trang chính, không ghi chú (notes, why, handoff)."""
    out = []
    for x in main_slides():
        x = {k: v for k, v in x.items() if k not in ("notes", "why", "handoff")}
        assert "{PL:" not in repr(x), (x["key"], "slide chính không được trỏ phụ lục")
        out.append(x)
    return out


def all_slides():
    """Trả hai danh sách: slide chính và slide phụ lục (đã đánh số PL)."""
    main = main_slides()
    extra = (thaiduy.backup() + quocduy.backup() + khoa.backup() + common.backup()      # trang dự phòng viết tay, rồi phụ lục tự sinh từ results/
             + appendix_slides() + error_all_slides() + detail_slides() + new_exp_slides())
    extra[0]["appendix"] = True
    for k, x in enumerate(extra, 1):
        x["title"] = "Phụ lục. " + x["title"]
        x["pl"] = k
    add_refs(extra)
    pl = {x["key"]: x["pl"] for x in extra if x.get("key")}
    for x in main:                                       # khóa slide phụ lục trong why → "{PL:khóa}" để _subst đổi thành "PL k"
        x["why"] = [(q, a, f"{{PL:{r}}}" if r else None) for q, a, r in x.get("why", [])]
    return [_subst(x, pl) for x in main], [_subst(x, pl) for x in extra]


def main():
    """Dựng bộ slide pptx, Beamer, bản nộp và kịch bản thuyết trình."""
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    from ..beamer_builder import build_tex, compile_pdf
    main_s, extra = all_slides()
    sl = main_s + extra
    out = ROOT / "slides" / "bao-cao-do-an.pptx"; out.parent.mkdir(exist_ok=True)
    # Bản pptx: dòng dẫn thành gạch đầu dòng đầu tiên
    pp = [{**x, "bullets": [x["lead"]] + list(x.get("bullets") or [])} if x.get("lead") else x for x in sl]
    build(pp, out, f"{TITLE}: đồ án {COURSE.split(':')[0]}", logo=ROOT / "slides" / "figures" / "uit-logo.png")
    print("đã ghi", out.relative_to(ROOT))
    tex = ROOT / "slides" / "bao-cao-do-an.tex"
    author = r" \\ ".join(f"{n} \\quad {m}" for n, m in MEMBERS)
    build_tex(sl, tex, title=TITLE, subtitle=f"Đồ án môn {COURSE}", author_tex=author, institute=f"Giảng viên hướng dẫn: {TEACHER}", date="")
    print("đã ghi", tex.relative_to(ROOT))
    for f in compile_pdf(tex):
        print("đã ghi", f.relative_to(ROOT))
    nop = submit_slides()                                # bản nộp: chỉ trang chính, không phụ lục
    out_nop, tex_nop = ROOT / "slides" / "bao-cao-do-an-nop.pptx", ROOT / "slides" / "bao-cao-do-an-nop.tex"
    build([{**x, "bullets": [x["lead"]] + list(x.get("bullets") or [])} if x.get("lead") else x for x in nop], out_nop,
          f"{TITLE}: đồ án {COURSE.split(':')[0]}", logo=ROOT / "slides" / "figures" / "uit-logo.png")
    build_tex(nop, tex_nop, title=TITLE, subtitle=f"Đồ án môn {COURSE}", author_tex=author, institute=f"Giảng viên hướng dẫn: {TEACHER}", date="")
    for f in compile_pdf(tex_nop):
        if f.stem.endswith("-ghi-chu"):                 # shortcut: compile_pdf luôn dựng cả bản ghi chú; bản nộp không cần nên xóa
            f.unlink()
        else:
            print("đã ghi", f.relative_to(ROOT))
    print("đã ghi", out_nop.relative_to(ROOT), "và", tex_nop.relative_to(ROOT))
    script = ROOT / "docs" / "kich-ban-thuyet-trinh.md"
    write_script(main_s, script, extra)
    total = sum(x["sec"] for x in main_s)
    n_sec = sum(bool(x.get("section")) for x in main_s)
    print(f"đã ghi {script.relative_to(ROOT)}: {len(main_s) + n_sec} trang chính (gồm {n_sec} trang tiêu đề phần), {len(extra)} slide phụ lục, khoảng {total / 60:.1f} phút")
    kind = lambda x: "phương pháp" if x["key"].endswith(("-idea", "-apply")) else "lỗi" if "phân tích lỗi" in x["title"] else "thực nghiệm khác"
    print("Slide riêng theo người: phương pháp / thực nghiệm khác / test và lỗi, giây")
    for who in ("thaiduy", "quocduy", "khoa"):
        mine = [x for x in main_s if x["who"] == who]
        print(f"  {who}: " + " / ".join(str(sum(kind(x) == k for x in mine)) for k in ("phương pháp", "thực nghiệm khác", "lỗi"))
              + f" = {len(mine)} slide, {sum(x['sec'] for x in mine)} s")


if __name__ == "__main__":
    main()
