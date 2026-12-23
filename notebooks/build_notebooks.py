"""Dựng 4 notebook (chưa chạy, chưa có output) trong notebooks/. Chạy từ gốc repo:
    PYTHONUTF8=1 .venv/Scripts/python notebooks/build_notebooks.py
Notebook chỉ hiển thị kết quả đã lưu trong results/ và chạy lại nhanh vài con số bằng hàm lõi (không ghi vào results/)."""
from pathlib import Path

import nbformat as nbf

OUT = Path(__file__).resolve().parent

SETUP = '''import os, sys, json
from pathlib import Path
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
ROOT = Path.cwd()
if not (ROOT / "src").exists():          # notebook nằm trong notebooks/
    ROOT = ROOT.parent
os.chdir(ROOT); sys.path.insert(0, str(ROOT))
from IPython.display import Markdown, Image, display
R = ROOT / "results"

def jload(rel):
    return json.loads((R / rel).read_text(encoding="utf-8"))

def tables(code, *files):
    """Hiện bảng đã lưu: results/<code>/table*.md, hoặc các file nêu tên (đường dẫn tính từ results/)."""
    fs = [R / f for f in files] or sorted((R / code).glob("table*.md"))
    if not fs:
        print(f"(chưa có bảng cho {code})")
    for f in fs:
        display(Markdown(f.read_text(encoding="utf-8")) if f.exists() else Markdown(f"*(thiếu {f.name})*"))

def figs(*patterns):
    """Hiện hình trong results/figures/ theo mẫu tên, ví dụ figs("mau_xao_tron_*")."""
    for p in patterns:
        for f in sorted((R / "figures").glob(p + ".png")):
            display(Image(filename=str(f)))
'''

REPRO_NOTE = ("Các ô \"Tái lập nhanh\" tính lại một con số bằng đúng hàm lõi mà module thí nghiệm dùng, "
              "rồi `assert` khớp với giá trị đã lưu (sai số dưới 1e-6). Không ô nào ghi vào `results/`.")


def md(s):
    """Tạo một ô markdown của notebook."""
    return nbf.v4.new_markdown_cell(s)


def code(s):
    """Tạo một ô code của notebook."""
    return nbf.v4.new_code_cell(s)


def head(title, owner, topics, codes, extra=""):
    """Tạo ô tiêu đề notebook: tên phần, người làm, chủ đề bài giảng và danh sách thí nghiệm."""
    return md(f"# {title}\n\n**Người làm:** {owner}  \n**Chủ đề bài giảng:** {topics}  \n"
              f"**Mã thí nghiệm:** {', '.join(codes)}\n\n"
              "Các lần chạy nặng (huấn luyện CNN, lưới lớn) nằm trong các module `.py` và chạy bằng "
              "`python -m src.run ...`. Notebook này dùng lại các hàm lõi và đọc kết quả đã lưu trong `results/`.\n\n"
              + extra)


def section(code_, question, fig_patterns=None, files=()):
    """Tạo hai ô của một thí nghiệm: câu hỏi, rồi code hiện bảng và hình đã lưu."""
    pats = fig_patterns if fig_patterns is not None else [f"{code_}_*"]
    cells = [md(f"## {code_}\n\n{question}")]
    body = f"tables({code_!r}" + "".join(f", {f!r}" for f in files) + ")\n"
    if pats:
        body += "figs(" + ", ".join(repr(p) for p in pats) + ")\n"
    cells.append(code(body))
    return cells


def build(name, header, sections, repros, extra=()):
    """Ghép tiêu đề, ô chuẩn bị, các mục thí nghiệm và phần tái lập nhanh thành một file notebook."""
    cells = [header, code(SETUP)]
    for s in sections:
        cells += section(*s)
    cells += extra
    cells.append(md("## Tái lập nhanh\n\n" + REPRO_NOTE))
    cells += repros
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    nbf.write(nb, OUT / name, version=4)  # newline="\n" bên dưới
    p = OUT / name
    p.write_text(p.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")


# ================================================================ phần 1
tach_nen_ = [
    ("mau_xao_tron", "Xáo trộn lưới 4×4 có làm hỏng đặc trưng màu không (màu toàn ảnh không đổi, bố cục đổi)?"),
    ("mau_do_sang", "Đổi độ sáng (kênh V) ảnh hưởng đặc trưng màu đến đâu?"),
    ("mau_so_bin", "Số bin của histogram ảnh hưởng thế nào?"),
    ("mau_so_sanh", "Đặc trưng màu nào tốt nhất, so về macro-F1, số chiều và thời gian?"),
    ("mau_ccv", "CCV (vector liên kết màu) có hơn histogram thường không?"),
    ("mau_anh_xam", "Bỏ màu (ảnh xám) mất bao nhiêu điểm?"),
    ("canh_nhieu", "Toán tử cạnh nào bền với nhiễu?"),
    ("luoi_chinh_mau", "Lưới đầy đủ trên họ màu: bảng đặc trưng đơn × bộ phân lớp (bảng gộp đầy đủ ở `chung.ipynb`).", [],
     ["luoi_chinh/table_single.md"]),
    ("luoi_chinh_canh", "Lưới đầy đủ trên họ cạnh: 4 dòng \"cạnh\" của bảng đặc trưng đơn ở mục lưới chính, họ màu (bảng gộp đầy đủ ở "
     "`chung.ipynb`).", [], ["luoi_chinh/table_single.md"]),
    ("luoi_vung_anh", "Rút đặc trưng trên vùng nào (cả ảnh, chỉ vùng chuối, cắt theo quả) thì tốt hơn?", []),
    ("luoi_so_bin", "Đổi số bin của histogram thì macro-F1 của KNN và LogReg thay đổi thế nào?", []),
    ("luoi_ccv", "Tham số màu chủ đạo và CCV có đáng chỉnh không?", []),
    ("knn_chon_k", "KNN: chọn k = số lớp + 1 hay chọn k bằng cross-validation?"),
    ("knn_khoang_cach", "Độ đo khoảng cách và cách chuẩn hóa nào hợp với KNN?"),
    ("knn_binh_chon", "Bình chọn đa số (uniform) hay theo khoảng cách (distance)?"),
    ("knn_tim_lang_gieng", "Brute, K-D Tree, Ball Tree: kết quả giống nhau, thời gian khác nhau thế nào?"),
    ("tach_nen", "Các phương pháp phân đoạn tách chuối khỏi nền khác nhau ra sao?"),
    ("thien_lech_nen", "Mô hình màu có dựa vào nền không (đặc trưng thủ công)?"),
]
R1 = [
    md("### KNN chọn k: macro-F1 5-fold tại k = 5\n\nHàm `src.core.experiment.run` là hàm chọn k dùng (không ghi file)."),
    code('''from src.core.experiment import run
saved = jload("knn_chon_k/metrics.json")
for f in ("moments", "hsv_hist"):
    r = run(f, "knn", cparams={"n_neighbors": 5})
    print(f, round(r["macro_f1"], 6), "đã lưu:", round(saved[f]["5"]["macro_f1"], 6))
    assert abs(r["macro_f1"] - saved[f]["5"]["macro_f1"]) < 1e-6
'''),
    md("### Hist HSV + LogReg"),
    code('''saved = jload("mau_so_sanh/metrics.json")
r = run("hsv_hist", "logreg", fparams={})
print(round(r["macro_f1"], 6), "đã lưu:", round(saved["hsv_hist+logreg"]["macro_f1"], 6))
assert abs(r["macro_f1"] - saved["hsv_hist+logreg"]["macro_f1"]) < 1e-6
'''),
    md("### Tỉ lệ diện tích vật của hai phương pháp phân đoạn\n\nChọn mẫu 100 ảnh mỗi lớp với cùng seed như `s1`."),
    code('''import numpy as np
from src.config import SEED
from src.core import segmentation as S
from src.core.data import list_images, load_all_images
saved = jload("tach_nen/metrics.json")
df = list_images(); imgs = load_all_images(256)
rng = np.random.default_rng(SEED)
for c in range(4):                                   # s1 rút 2 ảnh/lớp cho hình trước, giữ nguyên để cùng trạng thái rng
    rng.choice(np.where(df["label_id"].values == c)[0], 2, replace=False)
sample = np.concatenate([rng.choice(np.where(df["label_id"].values == c)[0], 100, replace=False) for c in range(4)])
methods = {"Ngưỡng toàn cục (T=127)": dict(S.METHODS)["Ngưỡng toàn cục (T=127)"],
           "Otsu khoảng cách màu + hậu xử lý (dùng cho mô hình nhìn quả hay nhìn nền)": S.banana_mask}
for name, fn in methods.items():
    v = float(np.mean([(fn(np.asarray(imgs[i])) > 0).mean() for i in sample]))
    print(name, round(v, 6), "đã lưu:", round(saved[name]["mean_foreground_fraction"], 6))
    assert abs(v - saved[name]["mean_foreground_fraction"]) < 1e-6
'''),
]
build("phan1_thaiduy.ipynb",
      head("Phần 1: đặc trưng màu, toán tử cạnh, KNN, phân đoạn", "Nguyễn Thái Duy",
           "đặc trưng màu (histogram, moment, CCV), toán tử cạnh, KNN, phân đoạn ảnh",
           [s[0] for s in tach_nen_]),
      [(s[0], s[1], *(s[2:])) for s in tach_nen_], R1)

# ================================================================ phần 2
thien_lech_nen_ = [
    ("hog_do_sang", "HOG có bền với đổi độ sáng không?"),
    ("hog_tham_so", "Kích thước ảnh, kích thước ô (cell) và số bin hướng của HOG ảnh hưởng thế nào?"),
    ("hog_che_khuat", "Che 25% ảnh làm tụt bao nhiêu điểm?"),
    ("ghep_mau_hog", "Ghép màu + HOG có hơn từng phần riêng không?"),
    ("luoi_chinh_hog_ghep", "Lưới đầy đủ trên họ HOG và ghép (bảng gộp đầy đủ ở `chung.ipynb`).", [],
     ["luoi_chinh/table_fusion_best.md"]),
    ("luoi_c_mo_rong", "Mở rộng C của LogReg trên 41 bộ đặc trưng có đổi kết quả chọn không?", []),
    ("luoi_ghep_ba", "Ghép 3 phần màu + cạnh + HOG, hoặc cạnh + HOG, có hơn không?", []),
    ("luoi_hog", "Tham số HOG × bộ phân lớp.", []),
    ("lech_lop", "Accuracy và macro-F1 khác nhau thế nào khi lớp mất cân bằng?"),
    ("thoi_gian_phan_lop", "LogReg: thời gian huấn luyện và dự đoán."),
    ("logreg_so_knn", "Mô hình tuyến tính so với KNN."),
    ("select_traditional", "Cấu hình truyền thống nào được chốt cho 4 mô hình trad_*?", []),
]
R2 = [
    md("### CV macro-F1 của cấu hình đã chốt\n\nDùng đúng các bước của `select.py`: `features_all`, tập `dev_set`, `cv_eval` với `build_clf`."),
    code('''from src.core.cv import cv_eval
from src.core.experiment import dev_set
from src.models.traditional import build_clf, features_all
sel = jload("select_traditional/selected.json")
ids, y = dev_set()

def cv_of(key):
    cfg = sel[key]
    X, dims = features_all(cfg)
    r = cv_eval(X[ids], y, lambda: build_clf(cfg, dims))
    print(key, cfg["name"], round(r["macro_f1"], 6), "đã lưu:", round(cfg["cv_macro_f1"], 6))
    assert abs(r["macro_f1"] - cfg["cv_macro_f1"]) < 1e-6
    return r
'''),
    code('cv_of("trad_hog")'),
    code('cv_of("trad_fusion")'),
    code('cv_of("trad_color"); cv_of("trad_edge")'),
]
build("phan2_quocduy.ipynb",
      head("Phần 2: HOG, hồi quy logistic, ghép đặc trưng, đánh giá và chọn mô hình", "Hoàng Quốc Duy",
           "HOG, Logistic Regression, ghép đặc trưng, mất cân bằng lớp, chọn mô hình",
           [s[0] for s in thien_lech_nen_]),
      [(s[0], s[1], *(s[2:])) for s in thien_lech_nen_], R2)

# ================================================================ phần 3
S3_ = [
    ("cnn_so_tham_so", "Số tham số của a_lenet: tính tay có khớp Keras không?"),
    ("cnn_luong_du_lieu", "Cần bao nhiêu dữ liệu huấn luyện (đường cong học)?"),
    ("so_embedding", "Embedding của VGG16 có tách các lớp không?"),
    ("do_ben_val", "CNN và mô hình truyền thống bền thế nào khi ảnh bị biến đổi?"),
    ("luoi_embedding", "Embedding VGG16 ImageNet + lưới bộ phân lớp của lưới chính.", []),
    ("luoi_lenet_anh_lr", "Kích thước ảnh vào × learning rate của a_lenet (3 seed).", []),
    ("luoi_vgg16_lr", "Learning rate của a_vgg16 đóng băng (3 seed).", []),
    ("luoi_lenet_toi_uu", "Bộ tối ưu (Adam, hoặc SGD với momentum 0.9) và kích thước lô của a_lenet; ô chọn là ô có trung bình macro-F1 val 3 seed cao nhất.", []),
    ("luoi_vgg16_toi_uu", "Bộ tối ưu (Adam, hoặc SGD với momentum 0.9) và kích thước lô của a_vgg16.", []),
    ("thien_lech_nen_cnn", "Thiên lệch nền của CNN (bảng riêng của CNN; hình của phần 1 xem ở thí nghiệm mô hình nhìn quả hay nhìn nền).", [], ["thien_lech_nen/table_cnn.md"]),
]
R3 = [
    md("### Số tham số của a_lenet, tính tay và Keras"),
    code('''from src.models.cnn import models as M
from src.models.cnn.runs import final_run, meta
size = meta(final_run("a_lenet"))["input_size"]
model = M.a_lenet(size)
s = ((size - 4) // 2 - 4) // 2; n_flat = s * s * 16
hand = (5*5*3+1)*6 + (5*5*6+1)*16 + (n_flat+1)*120 + (120+1)*84 + (84+1)*4
saved = jload("cnn_so_tham_so/metrics.json")["totals"]["a_lenet"]["total"]
print("đầu vào", size, "tính tay", hand, "keras", model.count_params(), "đã lưu", saved)
assert hand == model.count_params() == saved
'''),
    md("### Macro-F1 val của a_lenet đã chốt, tải từ checkpoint"),
    code('''from sklearn.metrics import f1_score
from src.core.data import load_split
from src.models.cnn.predict import CNNModel
from src.models.cnn.train import images_at
run_name = final_run("a_lenet"); m = meta(run_name)
va = load_split("val")
p = CNNModel(run_name)(images_at(m["input_size"])[va["idx"].values]).argmax(1)
f1 = f1_score(va["label_id"].values, p, average="macro")
print(run_name, round(f1, 6), "đã lưu:", round(m["macro_f1"], 6))
assert abs(f1 - m["macro_f1"]) < 1e-6
'''),
    md("### lưới bộ tối ưu và lô của LeNet: `pick_cell` chọn lại đúng ô đã lưu"),
    code('''from src.experiments.chung.grid import pick_cell, seeded
from src.experiments.khoa.grid_cnn import luoi_lenet_anh_lr_grids, opt_grids
from src.params import CNN_SEEDS
cells = opt_grids("luoi_lenet_anh_lr", luoi_lenet_anh_lr_grids())["a_lenet"]
stats = {}
for r, a in cells.values():
    rs = [seeded(r, a, sd)[0] for sd in CNN_SEEDS]
    stats[r] = ([meta(x)["macro_f1"] for x in rs], [meta(x)["val_loss"] for x in rs])
pick = pick_cell(stats)
saved = jload("luoi_lenet_toi_uu/metrics.json")["a_lenet"]
print(len(stats), "ô; chọn:", pick, "| đã lưu:", saved["pick"])
assert pick == saved["pick"]
import numpy as np
assert abs(np.mean(stats[pick][0]) - saved["val_macro_f1_mean"]) < 1e-6
'''),
    md("## Grad-CAM\n\nMô hình a_lenet của demo (`models/`), 3 ảnh test thuộc 3 lớp khác nhau. Vùng đỏ là vùng ảnh có ảnh hưởng lớn tới điểm của lớp dự đoán (theo Grad-CAM)."),
    code('''import io
import numpy as np, matplotlib.pyplot as plt
from app.core import CLASS_NAMES, get_model, overlay, split_data
df, raw = split_data("test")
gm = get_model("a_lenet")
picks = [int(np.where(df["label_id"].values == c)[0][0]) for c in range(3)]
fig, ax = plt.subplots(2, 3, figsize=(9, 6))
for j, i in enumerate(picks):
    cam, probs, c, _ = gm.gradcam(raw[i])
    ax[0, j].imshow(raw[i]); ax[0, j].set_title("thật: " + CLASS_NAMES[df["label_id"].values[i]], fontsize=8)
    ax[1, j].imshow(overlay(raw[i], cam, 0.5)); ax[1, j].set_title(f"đoán: {CLASS_NAMES[c]} ({probs[c]:.2f})", fontsize=8)
for a in ax.ravel():
    a.axis("off")
plt.tight_layout()
buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100)   # backend Agg: display(fig) chỉ ra chữ, nên ghi PNG rồi hiện
plt.close(fig); display(Image(data=buf.getvalue()))
'''),
]
X3 = [
    md("## Đường cong huấn luyện và ma trận nhầm lẫn của hai run đã chốt\n\nTên run lấy từ `src.params.CNN_FINAL`; hình do `src.models.cnn.train` ghi trong `results/cnn/<run>/`."),
    code('''from src.params import CNN_FINAL
for model, (run, _) in CNN_FINAL.items():
    for name in ("curves", "confusion_matrix"):
        f = R / "cnn" / run / f"{name}.png"
        if f.exists():
            display(Markdown(f"**{run}**: {name}")); display(Image(filename=str(f)))
'''),
]
build("phan3_khoa.ipynb",
      head("Phần 3: CNN", "Nguyễn Anh Khoa",
           "mạng tích chập (LeNet, VGG16 chuyển giao), số tham số, tối ưu, Grad-CAM",
           [s[0] for s in S3_] + ["Grad-CAM"],
           "Mỗi ô lưới CNN chạy 3 seed; ô được chọn là ô có trung bình macro-F1 val cao nhất."),
      [(s[0], s[1], *(s[2:])) for s in S3_], R3, X3)

# ================================================================ chung
SC_ = [
    ("ro_ri_du_lieu", "Tăng cường ảnh trước khi chia tập có gây rò rỉ không?"),
    ("phien_ban_du_lieu", "Dùng Version 1 hay Version 2 của bộ dữ liệu?"),
    ("luoi_chinh", "Bảng gộp lưới chính của các họ đặc trưng."),
    ("cnn", "Bảng mọi lần huấn luyện CNN.", [], ["cnn/table_runs.md"]),
    ("final", "Kết quả cuối trên test của 6 mô hình đã chốt.", ["final_*"]),
    ("kiem_tra_kho", "Bộ kiểm tra khó: pipeline gốc trên test và bộ kiểm tra khó.", ["kiem_tra_kho_examples"]),
]
RC = [
    md("### Test macro-F1 của trad_fusion\n\n`final_eval.py` huấn luyện lại trên train+val rồi dự đoán test; ô này làm lại đúng như vậy."),
    code('''from src.core.data import dev_and_test
from src.core.metrics import compute_metrics
from src.models.traditional import build_clf, features_all
dev, te = dev_and_test()
idev, ydev, ite, yte = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
cfg = jload("select_traditional/selected.json")["trad_fusion"]
X, dims = features_all(cfg)
p = build_clf(cfg, dims).fit(X[idev], ydev).predict(X[ite])
f1 = compute_metrics(yte, p)["macro_f1"]
saved = jload("final/trad_fusion/metrics.json")["macro_f1"]
print(round(f1, 6), "đã lưu:", round(saved, 6))
assert abs(f1 - saved) < 1e-6
'''),
    md("### Macro-F1 test của các mô hình đã chốt, tính từ dự đoán đã lưu"),
    code('''import numpy as np
from sklearn.metrics import f1_score
d = np.load(R / "final" / "test_predictions.npz")
for k in ("trad_color", "trad_edge", "trad_hog", "trad_fusion", "a_lenet", "a_vgg16"):
    f1 = f1_score(d["y"], d[k], average="macro")
    saved = jload(f"final/{k}/metrics.json")["macro_f1"]
    print(f"{k:12s} {f1:.6f}  đã lưu: {saved:.6f}")
    assert abs(f1 - saved) < 1e-6
'''),
]
XC = [
    md("## Chia dữ liệu\n\nKết quả của `split_data` trong `results/data/`: số ảnh mỗi lớp theo tập, và ảnh gần trùng (pHash)."),
    code('''import pandas as pd
st = jload("data/data_stats.json")
display(pd.DataFrame(st["counts_per_split"], index=st["class_names"]).assign(tong=st["total_per_class"]))
display(pd.DataFrame(jload("data/near_duplicates.json")["thresholds"]).T)
figs("data_*", "near_duplicates_*")
'''),
    md("## Tính tay (hand_calc)\n\nVí dụ tính tay moment màu và ma trận nhầm lẫn của a_vgg16 từ `results/hand_calc/`."),
    code('tables("hand_calc")'),
    md("## Môi trường\n\nPhiên bản thư viện và phần cứng đã sinh kết quả (`results/environment*.txt`)."),
    code('''for f in sorted(R.glob("environment*.txt")):
    print("=====", f.name); print(f.read_text(encoding="utf-8"))
'''),
]
build("chung.ipynb",
      head("Phần chung", "cả nhóm (3 người)",
           "chia dữ liệu, rò rỉ dữ liệu, chọn mô hình theo CV, đánh giá cuối trên test",
           [s[0] for s in SC_] + ["demo"],
           "Gồm chia dữ liệu, rò rỉ dữ liệu khi tăng cường trước khi chia, Version 1 hay Version 2, đánh giá cuối (6 mô hình: trad_color, trad_edge, trad_hog, trad_fusion, "
           "a_lenet, a_vgg16), bộ kiểm tra khó, bảng gộp lưới chính và demo (`app/`, chạy riêng)."),
      [(s[0], s[1], *(s[2:])) for s in SC_], RC, XC)
print("ok")
