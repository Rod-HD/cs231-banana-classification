"""Hằng số và hàm đọc kết quả dùng chung cho mọi file slide (j, dicts, table, have, f4, ...).

Trường của một slide (ngoài các trường bố cục của beamer_builder/pptx_builder):
  key      khóa ổn định (src/params.py ghi khóa slide dùng tham số; tests/test_slides kiểm khóa tồn tại)
  who      phần của ai: "chung", "quocduy", "thaiduy", "khoa"
  speaker  người nói (mặc định = who); slide chung đặt speaker riêng (common.SPEAKER); sec: số giây dự kiến
  src      các file trong results/ mà số trên slide lấy từ đó (tests/test_slides đối chiếu từng số 4 chữ số thập phân)
  why      lý giải "vì sao A mà không B": [(câu hỏi, trả lời, khóa slide phụ lục hoặc None)]; chỉ in ra trang ghi chú và kịch bản
  handoff  câu chuyển sang người nói sau (ở slide cuối trước khi đổi người)
Chuỗi "{PL:khóa}" trong mọi trường chữ được build.py thay bằng số trang phụ lục "PL k" của slide có khóa đó.
"""
from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter

from ...config import CLASS_NAMES, RESULTS_DIR, ROOT
from ..pptx_builder import md_rows

F = RESULTS_DIR / "figures"
R = RESULTS_DIR

TITLE = "Nhận diện giống chuối từ ảnh"
COURSE = "CS231.R12: Nhập môn Thị giác máy tính"
MEMBERS = [("Hoàng Quốc Duy", "24520373"), ("Nguyễn Thái Duy", "24520390"), ("Nguyễn Anh Khoa", "24520819")]
REPO = "github.com/Rod-HD/cs231-banana-classification"
TEACHER = "TS. Mai Tiến Dũng"
# người trình bày từng phần; tên lấy từ MEMBERS
PRESENTERS = {"quocduy": MEMBERS[0][0], "thaiduy": MEMBERS[1][0], "khoa": MEMBERS[2][0]}
WORDS_PER_SEC = 3.5      # tốc độ nói dùng để ước lượng thời lượng từ độ dài lời thuyết trình (mỗi tiếng là một từ)
N_VAL = 371              # số ảnh val: đổi chênh lệch accuracy trên val ra số ảnh
SHORT = {"Bangla Kola": "Bangla", "Champa Kola": "Champa", "Sabri Kola": "Sabri", "Sagor Kola": "Sagor"}


def j(path):
    """Đọc một file JSON trong results/."""
    return json.loads((R / path).read_text(encoding="utf-8"))


N_MODELS = len(j("final/summary.json")["models"])   # số mô hình cuối (cột "Số mô hình sai / N" của results/final/table_hard_images.md)


def ref(*words, need=True):
    """"[k]" của tài liệu đầu tiên chứa một trong `words` ở mục 7.1 của report/report_template.md."""
    txt = (ROOT / "report" / "report_template.md").read_text(encoding="utf-8")
    sec = txt.split("### 7.1", 1)[1].split("\n### ", 1)[0]
    items = re.findall(r"^(\d+)\. (.*)$", sec, re.M)
    for w in words:
        k = next((n for n, t in items if w in t), None)
        if k:
            return f"[{k}]"
    if need:
        raise KeyError(f"không thấy tài liệu {words} ở mục 7.1 của report/report_template.md")
    return None


def crop(name: str, *boxes, src=None) -> "Path":
    """Bản cắt của results/figures/<name>.png (hoặc của file src) để hình to hơn trên slide: các vùng (trái, trên, phải, dưới) theo pixel,
    cùng bề rộng, ghép dọc theo thứ tự. Ghi slides/figures/<name>_cat.png (không ghi gì vào results/)."""
    from PIL import Image
    im = Image.open(src or F / f"{name}.png").convert("RGB")
    parts = [im.crop(b) for b in boxes]
    assert len({p.width for p in parts}) == 1, "các vùng cắt phải cùng bề rộng"
    out = Image.new("RGB", (parts[0].width, sum(p.height for p in parts)), "white")
    y = 0
    for p in parts:
        out.paste(p, (0, y)); y += p.height
    f = ROOT / "slides" / "figures" / f"{name}_cat.png"
    f.parent.mkdir(exist_ok=True)
    out.save(f)
    return f


def have(path) -> bool:
    """File kết quả đã có chưa (đường dẫn tương đối trong results/)."""
    return (R / path).exists()


def f4(x) -> str:
    """Định dạng số với 4 chữ số thập phân."""
    return f"{x:.4f}"


def num(x) -> str:
    """Tham số (lr, C) như cách ghi trong lệnh huấn luyện: 1e-3 thay cho 0.001; số khác giữ dạng ngắn."""
    e = -math.log10(x) if x > 0 else 0
    return f"1e-{round(e)}" if 0 < x < 0.01 and abs(e - round(e)) < 1e-9 else f"{x:g}"


def dicts(path):
    """Các hàng của một bảng markdown trong results/, mỗi hàng là một dict theo tên cột."""
    rows = md_rows(R / path)
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def table(path, cols, keep=None, rename=None):
    """Bảng markdown trong results/: giữ các cột `cols`, các hàng thỏa `keep`, đổi tên cột theo `rename`."""
    body = [[d[c] for c in cols] for d in dicts(path) if keep is None or keep(d)]
    return [[(rename or {}).get(c, c) for c in cols]] + body


def rule_row(code):
    """Hàng quyết định chính của một thí nghiệm bổ sung truyền thống (table_rule.md): cấu hình ghép nếu có, CV mới cao nhất."""
    ds = dicts(f"{code}/table_rule.md")
    return max([d for d in ds if d["Mô hình"] == "trad_fusion"] or ds, key=lambda d: float(d["CV mới"].split()[0]))


def split_rows():
    """Số ảnh từng lớp trong train, val, test (đọc từ data/splits/)."""
    import pandas as pd
    from ...config import SPLIT_DIR
    cnt = {sp: pd.read_csv(SPLIT_DIR / f"{sp}.csv")["label_id"].value_counts() for sp in ("train", "val", "test")}
    rows = [["Lớp", "Train", "Val", "Test", "Tổng"]]
    rows += [[n, *(str(cnt[sp][i]) for sp in cnt), str(sum(cnt[sp][i] for sp in cnt))] for i, n in enumerate(CLASS_NAMES)]
    return rows + [["Tổng", *(str(cnt[sp].sum()) for sp in cnt), str(sum(cnt[sp].sum() for sp in cnt))]]


# ---- kết quả cuối trên test (results/final/)
def fin(m):
    """Trả kết quả test đã lưu của một mô hình."""
    return j(f"final/{m}/metrics.json")


def n_test(m) -> int:
    """Số ảnh test, tính từ ma trận nhầm lẫn của một mô hình."""
    return sum(map(sum, fin(m)["confusion_matrix"]))


def errors(m) -> list:
    """Các dòng của results/final/errors.csv cho một mô hình (ảnh test bị đoán sai), xếp theo prob_pred giảm dần."""
    with open(R / "final" / "errors.csv", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["model"] == m]
    return sorted(rows, key=lambda r: -float(r["prob_pred"]))


def err_pairs(m) -> list:
    """[(lớp thật → lớp đoán, số ảnh)] của một mô hình, nhiều nhất trước."""
    return Counter(f"{SHORT[r['true']]} → {SHORT[r['pred']]}" for r in errors(m)).most_common()


def err_name(r) -> str:
    """Trả tên file ảnh (không đuôi) của một dòng lỗi."""
    return r["path"].rsplit("/", 1)[-1].rsplit(".", 1)[0]


# ---- cấu hình truyền thống đã chốt
def selected(m):
    """Trả cấu hình truyền thống đã chốt theo khóa mô hình."""
    return j("select_traditional/selected.json")[m]


def cm_example():
    """Hàng Bangla Kola trong ma trận nhầm lẫn của VGG16 trên test, đọc theo tỉ lệ hàng (slide phụ lục). Trả về câu thường."""
    row = fin("a_vgg16")["confusion_matrix"][0]; n = sum(row)
    wrong = [(c, CLASS_NAMES[k]) for k, c in enumerate(row) if k and c]
    return f"hàng {CLASS_NAMES[0]} có {n} ảnh: {row[0]}/{n} = {row[0] / n:.4f} đoán đúng (recall của lớp); " + "; ".join(f"{c}/{n} = {c / n:.4f} nhầm thành {name}" for c, name in wrong)
