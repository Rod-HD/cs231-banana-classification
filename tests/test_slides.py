"""Kiểm tra bộ slide: python -m tests.test_slides

1. Phần chính đúng N_MAIN_PAGES trang (slide + trang tiêu đề phần); khóa duy nhất; không tiêu đề nào chứa "vì sao".
2. Mỗi phương pháp có slide ý tưởng (hình idea_*.png) và slide "cách nhóm áp dụng"; mỗi mô hình trong 6 mô hình cuối có đúng một slide phân tích lỗi.
3. Mọi khóa slide ghi trong chú thích của src/params.py tồn tại (trang chính hoặc phụ lục).
4. Số trên slide khớp nguồn: mỗi số 4 chữ số thập phân trong chữ hiện trên slide chính có trong các file nguồn của slide (trường src), hoặc là hiệu
   của hai số 4 chữ số in cùng dòng đó; không số nào có đúng 3 chữ số thập phân (chữ trên slide chính và lời nói).
5. Người nói, giây theo phần khớp script.PLAN_SEC; ba phần riêng lệch ≤ 10%, tổng 900-1020 s; số slide riêng đúng N_OWN;
   đổi người nói thì slide trước có câu chuyển (handoff), không đổi thì không có.
6. Chữ nhìn thấy trên slide chính: không đường dẫn code, không trỏ "PL k", không mã thí nghiệm hay tên mô hình trong code, tối đa 3 gạch đầu dòng, trung bình
   không quá 80 chữ một trang. Cả slide chính, phụ lục, lời nói và why: không nội dung đã bỏ, không tên phương pháp ngoài phạm vi đồ án (trừ câu trích
   bài báo ViT + SVM ở chung-refs), không cách viết sai đã biết; các câu phải có vẫn còn. Phụ lục: tiêu đề và bảng không có mã thí nghiệm.
7. Nếu đã có slides/bao-cao-do-an.pdf: N trang chính đánh "k / N", phụ lục "PL k", không số 3 chữ số thập phân ở phần chính.
8. Nếu đã có .tex và .pptx: số hình mỗi trang của pptx bằng số hình của frame tương ứng trong .tex (trang bìa pptx có logo như bản Beamer).
9. Mô hình LeNet của demo là biến thể đã chốt.
10. Nếu đã có slides/bao-cao-do-an-nop.pdf (bản nộp): đúng N_MAIN_PAGES trang, không trang phụ lục, không chỗ trỏ phụ lục (cả trong .tex).
11. refs.py: mọi khóa phụ lục có thật; slide nhắc tài liệu [k] thì có tài liệu đó ở góc.
"""
from __future__ import annotations

import json
import re
from itertools import permutations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODELS = ["trad_color", "trad_edge", "trad_hog", "trad_fusion", "a_lenet", "a_vgg16"]
IDEA_APPLY = {"color": "td-color-apply", "edge": "td-edge-apply", "knn": "td-knn-apply", "segment": "td-segment-apply",
              "hog": "qd-hog-apply", "linear": "qd-linear-apply", "fusion": "qd-fusion-apply",
              "lenet": "k-lenet-apply", "transfer": "k-vgg16-apply"}
NUM4 = re.compile(r"(?<![\d.])\d+\.\d{4}(?![\d])")
NUM3 = re.compile(r"(?<![\d.])\d+\.\d{3}(?![\d])")
# phương pháp ngoài phạm vi đồ án
DROPPED_I = re.compile(r"svm|dropout|batchnorm|mobilenet|resnet|fine-?tune", re.I)
DROPPED_OK = {"chung-refs"}                 # chỉ để trích bài báo tham khảo (ViT + SVM)
# cách viết sai đã biết
WRONG = ["test chỉ chấm một lần", "chạy lại các lưới", "Sutskever", "phân kỳ", "mạng nhìn vào", "chữ số thập phân thứ tư", "tô màu nền"]
# nội dung đã bỏ khỏi đồ án, và chữ không được hiện trên slide
REMOVED = re.compile(r"bootstrap|KTC|khoảng tin cậy|Spearman|Telea|inpaint|hoán đổi|[Đđ]iểm bền|chỉ vùng nền", re.I)
INTERNAL = re.compile(r"src/|app/|\.py\b|results/|Code:|PL ?~?\d|\{PL:|ngoài bài giảng|trad_\w+|a_lenet|a_vgg16", re.I)
MAX_BULLETS, MAX_MEAN_WORDS = 3, 80
N_OWN = {"thaiduy": 13, "quocduy": 12, "khoa": 12}
# câu phải có: khóa slide → cụm trong chữ trên slide, lời nói hoặc lý giải
MUST = {"k-lenet-opt": ["chọn theo val không bảo đảm test", "momentum 0.9", "không học được"],
        "k-vgg16-opt": ["coi như ngang", "NaN chỉ ở lô 16", "Giả thuyết"],
        "k-cnn-dev": ["sau khi đã xem kết quả lưới", "lạc quan hơn"],
        "k-test": ["seed cao nhất", "Test không dùng để chọn"],
        "td-color-dev": ["Chênh này chỉ vừa vượt ngưỡng", "trước khi chạy"],
        "td-background": ["Bốn góc", "2.5%"],
        "qd-select-apply": ["không dùng để chọn", "trước khi chạy các lưới bổ sung"],
        "qd-fusion-errors": ["không học ảnh đó", "không coi đây là hoàn hảo"],
        "chung-compare": ["học lại trên train + val", "seed 42"],
        "chung-conclusion": ["cùng một quả", "bốn góc"]}


def lines(x) -> list:
    """Các dòng chữ hiện trên slide (không gồm notes, why, handoff: chỉ in ở trang ghi chú); mỗi hàng bảng là một dòng."""
    out = [x.get("title", ""), x.get("lead", ""), x.get("tex", ""), *x.get("flow", []), x.get("sub", "")] + [b if isinstance(b, str) else b[0] for b in x.get("bullets", [])]
    if isinstance(x.get("table"), list):
        out += [" | ".join(map(str, r)) for r in x["table"]]
    elif x.get("table"):
        out += Path(x["table"]).read_text(encoding="utf-8").splitlines()
    return [str(t) for t in out if t]


def visible(x) -> str:
    """Trả toàn bộ chữ người xem thấy trên một slide."""
    return "\n".join(lines(x))


def n_words(x) -> int:
    """Số chữ nhìn thấy (cụm có chữ hoặc số), bỏ lệnh LaTeX."""
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", visible(x))
    return sum(bool(re.search(r"\w", w)) for w in t.split())


def spoken_all(x) -> str:
    """Lời nói (notes, câu chuyển người) và lý giải (why)."""
    return " ".join([x.get("notes", ""), x.get("handoff", "")] + [f"{q} {a}" for q, a, _ in x.get("why", [])])


def pool(paths) -> set:
    """Mọi giá trị số (dạng 4 chữ số thập phân, bỏ dấu) trong các file nguồn."""
    from src.config import RESULTS_DIR
    out = set()

    def walk(v):
        if isinstance(v, bool):
            return
        if isinstance(v, (int, float)):
            out.add(f"{abs(v):.4f}")
        elif isinstance(v, str):
            out.update(NUM4.findall(v))
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    for p in paths:
        f = RESULTS_DIR / p
        if f.suffix == ".json":
            walk(json.loads(f.read_text(encoding="utf-8")))
        elif f.suffix == ".npy":
            out.update(f"{abs(v):.4f}" for v in np.load(f).ravel())
        else:                                            # markdown, csv: số trong chữ, làm tròn 4 chữ số (số 4 chữ số giữ nguyên)
            out.update(f"{float(v):.4f}" for v in re.findall(r"\d+\.\d+(?:e-?\d+)?", f.read_text(encoding="utf-8")))
    return out


def unsourced(text_lines, src) -> list:
    """Số 4 chữ số không có trong nguồn và không phải hiệu của hai số có nguồn in cùng dòng."""
    have = pool(src)
    miss = []
    for t in text_lines:
        nums = NUM4.findall(t)
        ok = [n for n in nums if n in have]
        diffs = {f"{abs(float(a) - float(b)):.4f}" for a, b in permutations(ok, 2)}
        miss += [n for n in nums if n not in have and n not in diffs]
    return sorted(set(miss))


def main():
    """Kiểm tra số trang, cấu trúc, số liệu và từ ngữ của bộ slide."""
    from src.reporting.slides.build import N_MAIN_PAGES, all_slides
    from src.reporting.slides.helpers import PRESENTERS
    from src.reporting.script import PLAN_SEC, spoken
    from src.core.experiment import load_all
    main_s, extra = all_slides()
    keys = [x.get("key") for x in main_s]
    by_key = dict(zip(keys, main_s))
    # 1
    n_pages = len(main_s) + sum(bool(x.get("section")) for x in main_s)
    assert n_pages == N_MAIN_PAGES, (n_pages, N_MAIN_PAGES)
    assert len(set(keys)) == len(keys) and None not in keys, "mỗi slide chính cần một khóa riêng"
    assert not [x["title"] for x in main_s if "vì sao" in x["title"].lower()]
    # 2
    img = lambda x: Path(x["image"]).name if x.get("image") else ""
    for m in MODELS:
        hits = [x["key"] for x in main_s if img(x) == f"errors_{m}.png"]
        assert len(hits) == 1 and "phân tích lỗi" in by_key[hits[0]]["title"], (m, hits)
    assert len([x for x in main_s if img(x).startswith("errors_")]) == len(MODELS)
    for idea, apply in IDEA_APPLY.items():
        want = "lenet5_d2l.png" if idea == "lenet" else f"idea_{idea}.png"      # LeNet: hình kiến trúc gốc từ Dive into Deep Learning (CC BY-SA 4.0)
        assert [x for x in main_s if img(x) == want and "ý tưởng" in x["title"]], idea
        assert "cách nhóm áp dụng" in by_key[apply]["title"], apply
    # 3
    src = (ROOT / "src" / "params.py").read_text(encoding="utf-8")
    pkeys = {k for c in re.findall(r"#[^\n]*", src) for k in re.findall(r"\b(?:chung-[a-z0-9]+(?:-[a-z0-9]+)*|(?:qd|td|k)-[a-z0-9]+(?:-[a-z0-9]+)+)\b", c)}
    known = set(keys) | {x.get("key") for x in extra}
    assert pkeys and not pkeys - known, f"khóa slide trong params không có trong slide: {sorted(pkeys - known)}"
    # 4
    n_num = 0
    for x in main_s:
        txt = visible(x)
        assert not NUM3.findall(txt), (x["key"], NUM3.findall(txt))
        assert not NUM3.findall(spoken(x)), (x["key"], "lời nói", NUM3.findall(spoken(x)))
        nums = NUM4.findall(txt)
        if nums:
            assert x.get("src"), f"{x['key']}: có số 4 chữ số thập phân nhưng không khai báo nguồn (src)"
            miss = unsourced(lines(x), x["src"])
            assert not miss, f"{x['key']}: số không có trong nguồn {x['src']}: {miss}"
            n_num += len(nums)
    # 5
    sec, cnt = {}, {}
    for x in main_s:
        assert x["speaker"] in PRESENTERS, x["key"]
        assert x["who"] == "chung" or x["speaker"] == x["who"], x["key"]
        sec[x["who"]] = sec.get(x["who"], 0) + x["sec"]
        cnt[x["who"]] = cnt.get(x["who"], 0) + 1
    assert sec == PLAN_SEC, sec
    own = [sec[k] for k in PRESENTERS]
    dev = (max(own) - min(own)) / (sum(own) / len(own))
    assert dev <= 0.10, ("ba phần riêng lệch quá 10%", sec)
    assert 900 <= sum(sec.values()) <= 1020, sum(sec.values())
    assert {k: cnt[k] for k in PRESENTERS} == N_OWN, cnt
    for a, b in zip(main_s, main_s[1:]):
        assert bool(a.get("handoff")) == (a["speaker"] != b["speaker"]), f"{a['key']} → {b['key']}: handoff phải có đúng khi đổi người nói"
    assert not main_s[-1].get("handoff")
    # 6
    slug = re.compile(r"(?<![\w-])(?:" + "|".join(sorted((re.escape(c) for c in load_all() if "_" in c or c == "select"), key=len, reverse=True)) + r")(?![\w-])")
    words = []
    for x in main_s:
        t = visible(x)
        bad = INTERNAL.findall(t) + slug.findall(t)
        assert not bad, (x["key"], "chữ nội bộ trên slide", bad)
        assert x["key"] in ("chung-cover", "chung-toc", "chung-refs") or len(x.get("bullets", [])) <= MAX_BULLETS, (x["key"], "quá nhiều gạch đầu dòng")
        words.append(n_words(x))
    mean_words = sum(words) / n_pages
    assert mean_words <= MAX_MEAN_WORDS, mean_words
    for x in extra:
        bad = slug.findall(visible(x)) + re.findall(r"trad_\w+|\ba_(?:lenet|vgg16)\w*", visible(x))
        assert not bad, (x["title"], "mã thí nghiệm trên slide phụ lục", bad)
    for x in main_s + extra:
        t = visible(x) + "\n" + spoken_all(x)
        assert not REMOVED.findall(t), (x.get("key", x["title"]), "nội dung đã bỏ", REMOVED.findall(t))
        bad = [] if x.get("key") in DROPPED_OK else DROPPED_I.findall(t)
        assert not bad, (x.get("key", x["title"]), "tên phương pháp ngoài phạm vi đồ án", bad)
    for x in main_s:
        t = visible(x) + "\n" + spoken_all(x)
        bad = [w for w in WRONG if w in t]
        assert not bad, (x["key"], "cách viết sai", bad)
    for k, need in MUST.items():
        t = visible(by_key[k]) + "\n" + spoken_all(by_key[k])
        miss = [w for w in need if w not in t]
        assert not miss, (k, "thiếu câu chữ bắt buộc", miss)
    # 11
    from src.reporting.slides.refs import APPENDIX
    codes = {str(x.get("key", "")).split("-")[0] for x in extra}
    assert not set(APPENDIX) - codes, ("refs.py trỏ slide không có", set(APPENDIX) - codes)
    n_ref = 0
    for x in main_s + extra:                             # tài liệu [k] nhắc trong chữ thì phải có ở góc slide
        labels = " ".join(t for t, _ in x.get("links", []))
        miss = set() if x.get("key") == "chung-refs" else {k for k in re.findall(r"\[\d+\]", visible(x)) if k not in labels}
        assert not miss, (x.get("key", x["title"]), "tài liệu nhắc trong slide nhưng thiếu ở góc", miss)
        n_ref += bool(labels)
    # 7
    pdf = ROOT / "slides" / "bao-cao-do-an.pdf"
    msg = "chưa có PDF"
    if pdf.exists():
        import pymupdf
        d = pymupdf.open(pdf)
        foot = [d[i].get_text().strip().splitlines()[-1] for i in range(len(d))]
        assert foot[N_MAIN_PAGES - 1] == f"{N_MAIN_PAGES} / {N_MAIN_PAGES}", foot[N_MAIN_PAGES - 1]
        assert all(f == f"PL {k}" for k, f in enumerate(foot[N_MAIN_PAGES:], 1)), foot[N_MAIN_PAGES:N_MAIN_PAGES + 3]
        assert len(d) - N_MAIN_PAGES == len(extra), (len(d), N_MAIN_PAGES, len(extra))
        bad = [(i + 1, n) for i in range(N_MAIN_PAGES) for n in NUM3.findall(d[i].get_text())]
        assert not bad, bad
        msg = f"PDF {len(d)} trang ({N_MAIN_PAGES} chính + {len(d) - N_MAIN_PAGES} phụ lục)"
    # 8
    pp, tex = ROOT / "slides" / "bao-cao-do-an.pptx", ROOT / "slides" / "bao-cao-do-an.tex"
    if pp.exists() and tex.exists():
        from pptx import Presentation
        pics = [sum(sh.shape_type == 13 for sh in s.shapes) for s in Presentation(pp).slides]
        frames = re.findall(r"\\begin\{frame\}(.*?)\\end\{frame\}", tex.read_text(encoding="utf-8"), re.S)
        tex_n = [f.count(r"\includegraphics") for f in frames]
        want_pp, want_tex = [], [0, 0]                   # hai frame đầu của .tex: mẫu trang tiêu đề phần (\AtBeginSection), trang bìa (logo do theme vẽ)
        for x in main_s + extra:
            if x.get("section") and not x.get("toc"):
                want_pp.append(0)                        # trang tiêu đề phần
            want_pp.append(1 if x.get("image") or x.get("layout") == "title" else 0)
            if x.get("layout") != "title":
                want_tex.append(1 if x.get("image") else 0)
        assert tex_n == want_tex, [i for i, (a, b) in enumerate(zip(tex_n, want_tex)) if a != b][:5]
        bad = [k + 1 for k, (a, b) in enumerate(zip(pics, want_pp)) if a != b]
        assert len(pics) == len(want_pp) and not bad, ("pptx thiếu hoặc thừa hình ở trang", bad)
        msg += f"; pptx {len(pics)} trang, {sum(pics)} hình khớp .tex"
    # 9
    demo = {e["key"]: e for e in json.loads((ROOT / "models" / "models.json").read_text(encoding="utf-8"))}
    run = json.loads((ROOT / "results" / "final" / "a_lenet" / "metrics.json").read_text(encoding="utf-8"))["run"]
    assert demo["a_lenet"]["run"] == run, f"LeNet của demo ({demo['a_lenet']['run']}) khác biến thể chốt ({run}): chạy export_demo"
    # 10
    nop = ROOT / "slides" / "bao-cao-do-an-nop.pdf"
    if nop.exists():
        import pymupdf
        d = pymupdf.open(nop)
        txt = [d[i].get_text() for i in range(len(d))]
        assert len(d) == N_MAIN_PAGES and txt[-1].strip().splitlines()[-1] == f"{N_MAIN_PAGES} / {N_MAIN_PAGES}", (len(d), N_MAIN_PAGES)
        pl = re.compile(r"\bPL[ ~]?\d|\{PL:|phụ lục", re.I)
        bad = [i + 1 for i, t in enumerate(txt) if pl.search(t)]
        assert not bad, ("bản nộp còn chỗ trỏ phụ lục ở trang", bad)
        assert not pl.search((ROOT / "slides" / "bao-cao-do-an-nop.tex").read_text(encoding="utf-8")), "bao-cao-do-an-nop.tex còn chỗ trỏ phụ lục"
        msg += f"; bản nộp {len(d)} trang, không phụ lục"
    print(f"ok ({n_pages} trang chính, {len(extra)} slide phụ lục; slide riêng {cnt}; giây {sec}, tổng {sum(sec.values())} s, lệch {100 * dev:.1f}%; "
          f"{n_num} số 4 chữ số thập phân khớp nguồn; {len(pkeys)} khóa params; {mean_words:.1f} chữ mỗi trang (nhiều nhất {max(words)}); {n_ref} slide có tài liệu ở góc; {msg})")


if __name__ == "__main__":
    main()
