"""Kịch bản thuyết trình docs/kich-ban-thuyet-trinh.md, sinh từ cùng danh sách slide với bộ slide
(gọi bởi src.reporting.slides.build; kiểm bằng python -m tests.test_script).

Mỗi trang chính (đúng thứ tự PDF): người nói, số giây, lời nói = trường notes (+ câu chuyển người), "Nếu thầy hỏi" = trường why.
Phần cố định docs/kich-ban-phan-co-dinh.md (demo, cắt giờ, hỏi đáp theo người, điểm cần nhớ) được chép vào cuối, sau khi thay:
  {{v:<file trong results/>#khóa#khóa}}   giá trị trong JSON (số thực in 4 chữ số); thêm "|.1f" để đổi định dạng, "|%.2f" để nhân 100,
                                          "|num" để ghi như lr (1e-3). File .md: "#Cột=giá trị#...#Cột": ô ở cột cuối của hàng đầu tiên có các Cột bắt đầu bằng giá trị.
  {{p:<TÊN trong src/params.py>#khóa}}     giá trị tham số, cùng cách định dạng
  {{code:<file>#<đoạn code>}}             `file:dòng` (`đoạn code`): dòng đầu tiên chứa đoạn code, tìm lúc dựng nên không lệch khi code đổi
  {{trang:<khóa slide>}}, {{PL:<khóa>}}   số trang chính, số trang phụ lục
  {{BANG_THANG_GIA_TRI}}                  bảng sinh ở file này (SCALE_CODE)
"""
from __future__ import annotations

import re

from .. import params as P
from ..config import ROOT
from .slides.helpers import PRESENTERS, WORDS_PER_SEC, dicts, f4, j, num

TOL = 1.15               # lời nói một trang không quá số giây × WORDS_PER_SEC × TOL tiếng
# tổng giây theo phần (khóa who), mỗi trang = số tiếng ÷ WORDS_PER_SEC (build.main_slides); ba phần riêng lệch nhau ≤ 10%
# ((max - min) / trung bình), tổng phần chính 900-1020 s (15-17 phút). Phần chung không tính vào khối lượng của ai.
# Sửa lời nói thì dựng lại rồi cập nhật bảng này theo bảng đầu kịch bản (tests/test_slides, tests/test_script kiểm).
PLAN_SEC = {"chung": 329, "quocduy": 220, "thaiduy": 231, "khoa": 240}
ORDER = ["chung", "thaiduy", "quocduy", "khoa"]

# Thang giá trị đầu vào (params.INPUT_SCALE) → dòng code thật làm việc đó: [(file, đoạn code)]
SCALE_CODE = {
    "Ảnh đọc vào, mọi mô hình": [("src/core/data.py", "cv2.COLOR_BGR2RGB"), ("src/core/data.py", "interpolation=cv2.INTER_AREA")],
    "Histogram RGB/HSV/H-S": [("src/features/color.py", "[0, 180, 0, 256, 0, 256]"), ("src/features/color.py", "h / max(h.sum(), 1e-9)"),
                              ("src/models/traditional.py", "[StandardScaler()]")],
    "Moment màu": [("src/features/color.py", "1 / 179.0, 1 / 255.0, 1 / 255.0")],
    "Màu chủ đạo": [("src/features/color.py", "astype(np.float32) / 255.0")],
    "Vector cạnh": [("src/features/edge.py", "g = gray.astype(np.float32)")],
    "HOG": [("src/features/hog.py", "v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)")],
    "a_lenet": [("src/models/cnn/models.py", "layers.Rescaling(1 / 255.0")],
    "a_vgg16": [("src/models/cnn/models.py", "layers.Normalization(mean=IMAGENET_MEAN_RGB"), ("src/params.py", "IMAGENET_MEAN_RGB")],
}


def n_tieng(text: str) -> int:
    """Số tiếng khi đọc (ước lượng): mỗi cụm chữ một tiếng, mỗi chữ số một tiếng ("0.9913" = 5); bỏ chỉ dẫn thao tác trong [ ]."""
    text = re.sub(r"\[[^\]]*\]", " ", text)
    return sum(max(1, len(re.findall(r"[^\W\d_]+", t)) + len(re.findall(r"\d", t))) for t in text.split() if re.search(r"\w", t))


def spoken(x) -> str:
    """Toàn bộ lời nói của một trang (để kiểm giới hạn): lời nói + câu chuyển người."""
    return " ".join(t for t in (x.get("notes", ""), x.get("handoff", "")) if t)


def limit(x) -> int:
    """Số tiếng tối đa được nói trên một trang, tính theo số giây của trang."""
    return int(x.get("sec", 0) * WORDS_PER_SEC * TOL)


def pages_of(main) -> list:
    """Số trang PDF của từng slide chính: mỗi phần có thêm một trang tiêu đề phần đứng trước slide đầu của phần."""
    out, k = [], 0
    for x in main:
        k += 2 if x.get("section") else 1
        out.append(k)
    return out


def code_ref(path: str, needle: str) -> str:
    """`file:dòng` (`đoạn code`) của dòng đầu tiên định nghĩa (tên ở đầu dòng) hoặc chứa đoạn code."""
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    pat = re.compile(rf"\s*(?:def |class )?{re.escape(needle)}\b") if needle.isidentifier() else None
    hit = next((i for i, s in enumerate(lines, 1) if pat and pat.match(s)), None) or next((i for i, s in enumerate(lines, 1) if needle in s), None)
    if hit is None:
        raise ValueError(f"không thấy {needle!r} trong {path}")
    return f"`{path}:{hit}` (`{needle}`)"


def value(spec: str, src: str = "v") -> str:
    """Giá trị cho {{v:...}} (results/) hoặc {{p:...}} (src/params.py)."""
    m = re.fullmatch(r"(.*?)(?:\|(%?\.\d+f|num))?", spec)
    path, *keys = m.group(1).split("#")
    if src == "p":
        v = getattr(P, path)
        for k in keys:
            v = v[int(k)] if isinstance(v, (list, tuple)) else v[k]
    elif path.endswith(".md"):                          # hàng thỏa mọi điều kiện "Cột=giá trị": bằng đúng, không có thì hàng đầu tiên bắt đầu bằng
        conds = [k.split("=", 1) for k in keys[:-1]]
        rows = [d for d in dicts(path) if all(d[c].startswith(w) for c, w in conds)]
        v = next((d for d in rows if all(d[c] == w for c, w in conds)), rows[0])[keys[-1]]   # khớp đúng trước, rồi mới tới tiền tố (a_lenet không lấy nhầm hàng a_lenet_frac25)
    else:
        v = j(path)
        for k in keys:
            v = v[int(k)] if isinstance(v, list) else v[k]
    f = m.group(2)
    if f == "num":
        return num(float(v))
    if f:
        return format(100 * float(v), f[1:]) if f.startswith("%") else format(float(v), f)
    return f4(v) if isinstance(v, float) else str(v)


def fill(text: str, pages: dict, pl: dict) -> str:
    """Thay các chỗ {{...}} trong văn bản bằng giá trị, vị trí trong code, số trang và số trang phụ lục."""
    text = re.sub(r"\{\{([vp]):(.+?)\}\}", lambda m: value(m.group(2), m.group(1)), text)
    text = re.sub(r"\{\{code:([^#}]+)#(.+?)\}\}", lambda m: code_ref(m.group(1), m.group(2)), text)
    text = re.sub(r"\{\{trang:([^}]+)\}\}", lambda m: str(pages[m.group(1)]), text)
    return re.sub(r"\{\{PL:([^}]+)\}\}", lambda m: f"PL {pl[m.group(1)]}", text)


def scale_table() -> list:
    """Lập bảng markdown về thang giá trị đầu vào của từng thành phần và nơi trong code."""
    L = ["| Thành phần | Thang giá trị | Nơi trong code |", "|---|---|---|"]
    for k, (desc, _) in P.INPUT_SCALE.items():
        L.append(f"| {k} | {desc} | " + "; ".join(code_ref(f, n) for f, n in SCALE_CODE[k]) + " |")
    return L


def write_script(main, out, extra=()):
    """Ghi kịch bản; main: slide chính (đã thay {PL:...}), extra: slide phụ lục (để thay {{PL:...}} trong phần cố định)."""
    pages = pages_of(main)
    pl = {x["key"]: x["pl"] for x in extra if x.get("key")}
    part = lambda x: "chung" if x["who"] == "chung" else x["speaker"]
    sec = {k: sum(x["sec"] for x in main if part(x) == k) for k in ORDER}
    own = [sec[k] for k in ORDER[1:]]
    dev = (max(own) - min(own)) / (sum(own) / len(own))
    rows = []                                            # (trang, slide hoặc None cho trang tiêu đề phần, slide kế tiếp)
    for p, x in zip(pages, main):
        if x.get("section"):
            rows.append((p - 1, None, x))
        rows.append((p, x, x))
    L = ["# Kịch bản thuyết trình đồ án CS231.R12: Nhận diện giống chuối từ ảnh", "",
         "File này do `python -m src.reporting.slides.build` sinh ra, cùng danh sách slide với `slides/bao-cao-do-an.pdf` (không sửa tay). "
         "Lời nói ở trường `notes`, lý giải ở `why`, câu chuyển người ở `handoff` trong `src/reporting/slides/`; demo, cắt giờ, hỏi đáp ở "
         "`docs/kich-ban-phan-co-dinh.md`. Mọi số trong lời nói đọc từ `results/` và `src/params.py` lúc dựng.", "",
         f"Phần chính có {pages[-1]} trang, tổng {sum(sec.values())} giây (khoảng {sum(sec.values()) / 60:.1f} phút). "
         f"Lời nói mỗi trang khoảng {WORDS_PER_SEC} tiếng mỗi giây, không quá số giây × {WORDS_PER_SEC} × {TOL} tiếng. "
         "Lời nói đi theo thứ tự trên slide; chữ trong ngoặc vuông [ ] là chỉ dẫn (chỉ vào đâu, bấm gì), không đọc. "
         "Trên các trang \"cách nhóm áp dụng\", chữ in đậm là chỗ nhóm làm khác bài giảng: khi nói tới thì chỉ vào chỗ in đậm; slide không ghi chữ \"khác bài giảng\".", "",
         "## 1. Phân công và thời lượng", "", "| Phần | Người nói | Trang | Số trang | Giây | Phút |", "|---|---|---|---|---|---|"]
    for k in ORDER:
        ps = [p for p, x in zip(pages, main) if part(x) == k]
        who = ", ".join(dict.fromkeys(PRESENTERS[x["speaker"]] for x in main if part(x) == k))   # phần chung: người nói theo từng slide
        L.append(f"| {'Phần chung' if k == 'chung' else 'Phần riêng'} | {who} | {', '.join(map(str, ps))} | {len(ps)} | {sec[k]} | {sec[k] / 60:.1f} |")
    tieng = [sum(n_tieng(spoken(x)) for x in main if part(x) == k) for k in ORDER[1:]]
    dev_t = (max(tieng) - min(tieng)) / (sum(tieng) / len(tieng))
    L += ["", f"Lệch giữa ba phần riêng: {100 * dev:.1f}% theo giây, {100 * dev_t:.1f}% theo số tiếng ({', '.join(map(str, tieng))} tiếng; giới hạn 10%)."
          + ("" if max(dev, dev_t) <= 0.10 else " CẢNH BÁO: trên 10%."),
          f"Tổng thời gian mỗi người nói: " + "; ".join(f"{PRESENTERS[k]} {sum(x['sec'] for x in main if x['speaker'] == k)} s" for k in PRESENTERS) + ".",
          "", "## Mục lục theo người (mỗi người đọc riêng phần của mình)", ""]
    for k in PRESENTERS:
        mine = [p for p, x, nx in rows if nx["speaker"] == k]
        L.append(f"- **{PRESENTERS[k]}:** " + ", ".join(f"[{p}](#trang-{p})" for p in mine))
    L += ["", "## 2. Lời thuyết trình theo từng trang", ""]
    over = []
    for p, x, nx in rows:
        L.append(f'<a id="trang-{p}"></a>')
        if x is None:
            L += [f"### Trang {p}. Tiêu đề phần: {nx['section']}", "", f"*Người nói: {PRESENTERS[nx['speaker']]}. Lướt qua, 0 giây.*", ""]
            continue
        t = spoken(x)
        if n_tieng(t) > limit(x):
            over.append(p)
        L += [f"### Trang {p}. {x['title']}", "",
              f"*Người nói: {PRESENTERS[x['speaker']]} ({'phần chung' if x['who'] == 'chung' else 'phần riêng'}). "
              f"{x['sec']} giây; lời nói {n_tieng(t)} tiếng (giới hạn {limit(x)}).*", "", x.get("notes", ""), ""]
        if x.get("why"):
            L += ["**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):", ""]
            L += [f"- *Nếu thầy hỏi: {q}* Trả lời: {a}" + (f" Bảng: {r}." if r and r.startswith("PL") else "") for q, a, r in x["why"]] + [""]
        if x.get("handoff"):
            L += [f"**Chuyển người:** {x['handoff']}", ""]
    if over:
        print(f"CẢNH BÁO kịch bản: lời nói vượt giới hạn ở trang {over}")
    fixed = (ROOT / "docs" / "kich-ban-phan-co-dinh.md").read_text(encoding="utf-8").strip()
    fixed = fixed.replace("{{BANG_THANG_GIA_TRI}}", "\n".join(scale_table()))
    L += [fill(fixed, {x["key"]: p for p, x in zip(pages, main)}, pl), ""]
    out.write_text("\n".join(L), encoding="utf-8")
