"""Slide phần chung (người nói theo từng slide: SPEAKER; không tính vào khối lượng của ai): mở đầu, bài toán, tổng quan phương pháp, điểm khác biệt,
dataset, độ đo, so sánh 6 mô hình, độ bền, demo, nhận xét, kết luận, tài liệu tham khảo; backup() là trang dự phòng cho phụ lục.
Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự.
Số đọc từ results/ (trường src); số gõ tay chỉ là số nguyên. Lời viết theo số liệu nào thì có assert ở đó, số đổi thì dừng để sửa lời.
Tài liệu ở góc slide: trường refs (khóa của refs.REFS)."""
from __future__ import annotations

import json
from collections import Counter

from ... import params as P
from ...config import ROOT
from ...core.stress import STRESS
from ..beamer_builder import esc
from .helpers import COURSE, F, MEMBERS, PRESENTERS, REPO, TEACHER, TITLE, crop, dicts, err_pairs, f4, fin, j, ref, split_rows

QD, TD, K = (PRESENTERS[k] for k in ("quocduy", "thaiduy", "khoa"))
MODELS = {"trad_color": ("Màu", "CCV + Logistic Regression"), "trad_edge": ("Cạnh", "Roberts + KNN"), "trad_hog": ("HOG", "HOG + Logistic Regression"),
          "trad_fusion": ("Ghép", "Histogram H-S + HOG + Logistic Regression"), "a_lenet": ("LeNet", "học từ đầu"), "a_vgg16": ("VGG16", "đóng băng, học sẵn ImageNet")}
STRESS_NAME = {"v0.6": "Làm tối", "v1.4": "Làm sáng", "noise10": "Thêm nhiễu", "rot30": "Xoay 30 độ", "occlude25": "Che 25%"}
# người nói từng slide chung; who của slide chung vẫn là "chung"
SPEAKER = {**dict.fromkeys(("chung-cover", "chung-toc", "chung-reason", "chung-problem", "chung-scope", "chung-illustration", "chung-diff"), "quocduy"),
           **dict.fromkeys(("chung-methods", "chung-data", "chung-split", "chung-metric", "chung-conclusion", "chung-refs", "chung-thanks"), "thaiduy"),
           **dict.fromkeys(("chung-compare", "chung-confusion", "chung-robust", "chung-demo", "chung-review", "chung-vs-paper"), "khoa")}


def _own(slides):
    """Gán phần "chung" và người nói cho từng slide."""
    for x in slides:
        x.update(who="chung", speaker=SPEAKER[x["key"]])
    return slides


def _items(items) -> str:
    """Tạo danh sách itemize LaTeX từ các chuỗi."""
    return "\\begin{itemize}\\setlength{\\itemsep}{4pt}\n" + "\n".join("\\item " + esc(i) for i in items) + "\n\\end{itemize}"


def _groups(groups, cols=False) -> dict:
    """Từ [(tiêu đề, [ý])]: trường tex cho bản Beamer (các khối bo góc xếp dọc, hoặc hai cột có tiêu đề gạch chân) và trường blocks cho bản pptx (cols: đặt cạnh nhau)."""
    if cols:
        tex = "\\begin{columns}[T]\n" + "\n".join(
            f"\\begin{{column}}{{0.46\\textwidth}}\n{{\\large\\bfseries\\color{{uitblue}}\\strut {esc(t)}\\par}}\\vspace{{2mm}}{{\\color{{uitorange}}\\hrule}}\\vspace{{3mm}}\n{_items(it)}\n\\end{{column}}"
            for t, it in groups) + "\n\\end{columns}"
    else:
        tex = "\n\\vspace{2mm}\n".join(f"\\begin{{block}}{{{esc(t)}}}\n{_items(it)}\n\\end{{block}}" for t, it in groups)
    return {"tex": tex, "blocks": groups, "blocks_side": cols}


PROBLEM_TEX = r"""
\textbf{Đầu vào (Input):}
\begin{itemize}
\item Tập $N$ ảnh đã gán nhãn: $\mathcal{D}=\{(x_i,y_i)\}_{i=1}^{N}$
\item $x_i\in\{0,\dots,255\}^{H\times W\times3}$: ảnh màu chụp một quả chuối
\item $y_i\in\mathcal{L}=\{\text{Bangla Kola},\ \text{Champa Kola},\ \text{Sabri Kola},\ \text{Sagor Kola}\}$
\end{itemize}
\vspace{3mm}
\textbf{Đầu ra (Output):} mô hình $f$; với ảnh mới $x$, $f$ cho xác suất của bốn giống
\[ f(x)=(p_1,p_2,p_3,p_4),\qquad p_k\ge 0,\quad \sum_{k=1}^{4}p_k=1 \]
và nhãn dự đoán là \textbf{giống có xác suất cao nhất}: $\hat{y}=\arg\max_k p_k$
"""

def intro():
    """Bìa, nội dung, lý do, phát biểu, phạm vi, minh họa, tổng quan phương pháp."""
    return _own([
        {"key": "chung-cover", "layout": "title", "title": TITLE,
         "bullets": [f"Đồ án môn {COURSE}", f"Giảng viên hướng dẫn: {TEACHER}"] + [f"{n} ({m})" for n, m in MEMBERS] + [f"Mã nguồn: {REPO}"],
         "notes": f"Kính chào thầy và các bạn. Em là {QD}, cùng nhóm với hai bạn {TD} và {K}. Hôm nay nhóm em báo cáo đồ án nhận diện giống chuối từ ảnh."},
        {"key": "chung-toc", "title": "Nội dung báo cáo", "toc": True,
         "bullets": ["Lý do, cơ sở thực hiện đề tài", "Phát biểu và minh họa bài toán", "Phương pháp giải quyết", "Thực nghiệm", "Nhận xét và kết luận"],
         "notes": "Bài có năm phần. Phần nào thầy đã dạy thì nhóm em nói nhanh, để dành thời gian cho chỗ nhóm em làm khác."},
        {"key": "chung-reason", "section": "Lý do, cơ sở thực hiện đề tài", "title": "Lý do chọn đề tài", "refs": "nutrition data-paper",
         **_groups([("Nhu cầu thực tế", ["Mỗi giống chuối có **thành phần dinh dưỡng khác nhau**: đạm, carbohydrate, khoáng, chất chống oxy hóa.",
                                         "Muốn chọn chuối đúng nhu cầu ăn uống, chế biến thì trước hết phải xác định được giống."]),
                    ("Cơ sở học thuật", ["Bốn giống khác nhau **cả màu lẫn hình dạng**, nên so được nhiều loại đặc trưng.",
                                         "Có bộ dữ liệu công khai và bài báo để đối chiếu."])], cols=True),
         "notes": "Mỗi giống chuối có thành phần dinh dưỡng khác nhau, nên muốn chọn chuối đúng nhu cầu ăn uống hay chế biến thì trước hết phải xác định được giống. "
                  "Bài toán này cũng hợp với môn học: bốn giống khác nhau cả màu lẫn hình dạng, nên nhóm em so được đặc trưng màu, đặc trưng hình dạng và CNN."},
        {"key": "chung-problem", "section": "Phát biểu và minh họa bài toán", "title": "Phát biểu bài toán", "tex": PROBLEM_TEX,
         "bullets": ["**Đầu vào (Input):** tập N ảnh đã gán nhãn (x_i, y_i); x_i là ảnh màu chụp một quả chuối, y_i là một trong bốn giống Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola",
                     "**Đầu ra (Output):** mô hình f; với ảnh mới x, f(x) = (p1, p2, p3, p4), p_k ≥ 0, tổng bằng 1; nhãn dự đoán ŷ là giống có xác suất cao nhất"],
         "notes": "Đây là bài toán phân loại ảnh. Từ tập ảnh đã ghi sẵn tên giống, nhóm em học ra mô hình f. "
                  "Đưa vào ảnh một quả chuối, mô hình trả về bốn xác suất, giống nào cao nhất thì lấy làm kết quả."},
        {"key": "chung-scope", "title": "Phạm vi và giả định",
         **_groups([("Phạm vi", ["Bốn giống chuối trong bộ dữ liệu BananaImageBD.", "Phân loại ảnh tĩnh; không tìm vị trí quả, không xét độ chín."]),
                    ("Giả định đầu vào", ["Mỗi ảnh có đúng một quả chuối, đặt trên nền trơn.", "Ảnh ngoài bốn giống **vẫn bị gán vào một trong bốn lớp**."])]),
         "notes": "Nhóm em chỉ làm với bốn giống có trong bộ dữ liệu, mỗi ảnh một quả trên nền trơn. "
                  "Mô hình luôn trả lời một trong bốn giống, nên nếu đưa vào giống khác hoặc ảnh không phải chuối thì kết quả không có ý nghĩa."},
        {"key": "chung-illustration", "title": "Minh họa bài toán", "image": crop("problem_io", (0, 20, 1288, 512)),   # 2 ví dụ đầu: hình to hơn
         "notes": "Đây là hai ảnh thật chạy qua LeNet. [Chỉ hàng trên] Ảnh này đoán đúng là Bangla, gần như chắc chắn. "
                  "[Chỉ hàng dưới] Ảnh này đoán đúng là Champa, nhưng vẫn chia một ít xác suất cho Sabri.",
         "handoff": f"Bạn {TD} trình bày tổng quan và nhóm phương pháp đầu tiên."},
        {"key": "chung-methods", "section": "Phương pháp giải quyết", "title": "Tổng quan phương pháp",
         "image": crop("method_overview", (20, 8, 1214, 518)), "stack": True, "img_h": "0.60\\textheight", "bsize": "\\small",
         "bullets": [f"**{TD}:** đặc trưng màu, cạnh, KNN, phân đoạn", f"**{QD}:** HOG, Logistic Regression, ghép đặc trưng, chọn mô hình", f"**{K}:** LeNet, VGG16, huấn luyện CNN"],
         "notes": "Nhóm em làm theo hai hướng. [Chỉ hàng trên] Hướng truyền thống rút đặc trưng màu và hình dạng rồi đưa vào bộ phân lớp. "
                  "[Chỉ hàng dưới] Hướng học sâu để CNN tự học đặc trưng. Hai hướng dùng chung cách chia dữ liệu và độ đo. Em bắt đầu với đặc trưng màu."}])


def differences():
    """Điểm khác biệt giữa các phương pháp (phiếu chấm mục 3)."""
    return _own([{"key": "chung-diff", "title": "Điểm khác biệt giữa các phương pháp", "stack": True, "tab_h": "0.56\\textheight",
                  "table": [["Phương pháp", "Đặc trưng từ đâu", "Giữ vị trí", "Phải học từ ảnh chuối"],
                            ["Màu", "người thiết kế", "không", "bộ phân lớp"],
                            ["Cạnh", "người thiết kế", "theo hàng, cột", "bộ phân lớp"],
                            ["HOG", "người thiết kế", "theo từng ô", "bộ phân lớp"],
                            ["LeNet", "mạng tự học", "có", "toàn bộ mạng"],
                            ["VGG16 đóng băng", "học sẵn trên ImageNet", "có", "phần đầu mới"]],
                  "bullets": ["**Màu và HOG bù nhau:** màu bỏ vị trí, HOG không biết màu"],
                  "notes": "Các phương pháp khác nhau nhất ở chỗ đặc trưng từ đâu ra. Màu, cạnh và HOG do người thiết kế, chỉ có bộ phân lớp phải học. "
                           "LeNet phải học cả mạng nên cần nhiều ảnh nhất. [Chỉ cột Giữ vị trí] Màu bỏ hết vị trí, HOG giữ vị trí nhưng không biết màu, nên nhóm em ghép hai thứ lại.",
                  "handoff": f"Bạn {TD} trình bày dữ liệu, độ đo và phần thực nghiệm đầu tiên."}])


def _mean(cell: str) -> str:
    """"0.9992 ± 0.0009" → "0.9992"."""
    return cell.split("±")[0].strip()


def _leak():
    """Accuracy của histogram HSV + KNN khi (a) tăng cường rồi chia, (b) chia rồi tăng cường phần train."""
    d = next(d for d in dicts("ro_ri_du_lieu/table.md") if d["Mô hình"].startswith("hsv_hist + knn"))
    return _mean(d["(a) tăng cường rồi chia"]), _mean(d["(b) chia rồi tăng cường train"])


def data_metrics():
    """Dataset (nguồn, phiên bản, rò rỉ khi tăng cường trước khi chia; chia tập), độ đo."""
    v = {d["Lớp"]: d for d in dicts("phien_ban_du_lieu/table_versions.md")}
    v2 = {k: int(d["Version 2"]) for k, d in v.items()}
    n1 = v["Tổng"]["Chỉ có ở Version 1"]
    ver = dicts("phien_ban_du_lieu/table.md")
    assert all(float(d["Chênh CV"]) <= 0 and abs(float(d["Chênh CV"])) < float(d["CV, Version 2"].split("±")[1]) for d in ver), "lời viết cho: thêm ảnh Version 1 không cấu hình nào tốt hơn"
    leak, clean = _leak()
    top = j("lech_lop/metrics.json")["Luôn đoán lớp đông nhất (Champa Kola)"]
    why_f1 = f"Dữ liệu lệch lớp: luôn đoán Champa vẫn được accuracy {f4(top['accuracy'])}, nhưng macro-F1 chỉ **{f4(top['macro_f1'])}**."
    return _own([
        {"key": "chung-data", "section": "Thực nghiệm", "title": "Bộ dữ liệu: nguồn ảnh", "refs": "data data-paper",
         "src": ["ro_ri_du_lieu/table.md"], "image": crop("data_samples", (0, 48, 880, 924)), "ratio": 0.50, "bsize": "\\small", "valign": "c", "img_h": "0.70\\textheight",
         "bullets": [f"BananaImageBD, Version 2: {v2['Tổng']} ảnh của bốn giống chuối phổ biến ở Bangladesh",
                     "Mỗi ảnh một quả đặt trên giấy trắng, chụp bằng điện thoại, cỡ 256 × 256",
                     "Nhóm dùng ảnh gốc, **không dùng bản tăng cường sẵn** của tác giả và không tự tăng cường"],
         "why": [("Vì sao dùng Version 2 mà không Version 1?", f"Nhóm thêm {n1} ảnh chỉ có ở Version 1 (đều là Champa) vào phần huấn luyện của 4 cấu hình truyền thống đã chốt. Macro-F1 5-fold không tăng ở cấu hình nào, "
                  "mức giảm nhỏ hơn độ lệch chuẩn giữa các fold. Version 2 là bản tác giả cập nhật sau.", "phien_ban_du_lieu"),
                 ("Vì sao không tăng cường dữ liệu?", "Bản tăng cường sẵn của tác giả trộn ảnh gốc với bản biến đổi của nó; chia sau khi tăng cường thì bản biến đổi của ảnh test lọt vào train. "
                  "Nhóm cũng không tự tăng cường khi huấn luyện, để mọi mô hình học trên cùng một tập ảnh và giữ đúng cách huấn luyện trong bài giảng.", None),
                 ("Đo rò rỉ dữ liệu như thế nào?", f"Cùng histogram HSV + KNN, chia 80/20 năm lần. Tăng cường rồi mới chia: accuracy {leak}; chia rồi mới tăng cường train: {clean}. "
                  "Với HOG thì hai cách gần như bằng nhau. Code: src/experiments/chung/data_leakage.py.", "ro_ri_du_lieu")],
         "notes": "Nhóm em dùng bộ BananaImageBD, bản hai, mỗi ảnh là một quả chuối đặt trên giấy trắng. "
                  "Tác giả có kèm một bản đã tăng cường, nhưng nếu lấy bản đó rồi mới chia thì bản biến đổi của ảnh test lọt vào train, điểm cao nhưng là điểm ảo. "
                  "Vì vậy nhóm em chỉ dùng ảnh gốc."},
        {"key": "chung-split", "title": "Bộ dữ liệu: chia train / val / test", "table": split_rows(), "stack": True, "tab_h": "0.44\\textheight", "bsize": "\\normalsize",
         "bullets": [f"Chia một lần, phân tầng theo lớp, tỉ lệ {' / '.join(str(round(100 * x)) for x in P.SPLIT)}",
                     f"Truyền thống chọn cấu hình bằng {P.N_FOLDS}-fold trên dev (train + val); CNN chọn trên val",
                     "**Test không dùng để chọn cấu hình**"],
         "why": [("Vì sao tỉ lệ 70 / 15 / 15 và 5 fold?", "Val và test mỗi phần 371 ảnh, lớp ít nhất vẫn có 66 ảnh. 5 fold cho thêm độ lệch chuẩn để biết chênh lệch có đáng kể không. "
                  "Code: src/experiments/chung/split_data.py, hàm make_splits; tham số ở src/params.py.", None),
                 ("Mỗi quả chụp nhiều mặt, có tách theo quả không?", "Không, bộ dữ liệu không ghi ảnh nào cùng một quả nên nhóm không tách được. Bỏ các ảnh test gần trùng với ảnh khác (đo bằng pHash) thì mô hình ghép vẫn đúng hết, nhưng cách đo này bỏ sót cùng một quả chụp mặt khác, nên nhóm ghi đây là hạn chế.", None)],
         "notes": "Nhóm em chia một lần rồi giữ cố định. Tập test chỉ để chấm, không dùng để chọn cấu hình. "
                  "Mô hình truyền thống học nhanh nên chọn bằng năm fold, CNN học lâu hơn nên chọn trên một tập val cố định."},
        {"key": "chung-metric", "title": "Độ đo đánh giá", "src": ["lech_lop/metrics.json"], "refs": "sk-macro macro-f1",
         "stack": True, "tab_h": "0.50\\textheight", "colspec": "l l l", "bsize": "\\small",
         "table": [["Độ đo", "Công thức", "Ý nghĩa"],
                   ["Accuracy", "số ảnh đúng / tổng số ảnh", "tỉ lệ ảnh được phân loại đúng"],
                   ["Precision của lớp k", "P = TP / (TP + FP)", "ảnh được đoán là lớp k: bao nhiêu ảnh đúng"],
                   ["Recall của lớp k", "R = TP / (TP + FN)", "ảnh thật sự thuộc lớp k: nhận ra bao nhiêu"],
                   ["F1 của lớp k", "F1 = 2PR / (P + R)", "trung bình điều hòa của P và R"],
                   ["**Macro-F1**", "**trung bình cộng F1 của 4 lớp**", "**mỗi giống có trọng số bằng nhau**"]],
         "bullets": ["**Macro-F1 là độ đo chính** để chọn mô hình; " + why_f1[0].lower() + why_f1[1:],
                     "Ma trận nhầm lẫn cho biết giống nào bị đoán thành giống nào"],
         "why": [("Macro-F1 tính bằng công thức nào?", "Tính F1 từng lớp rồi lấy trung bình cộng (như scikit-learn), không phải lấy F1 của precision trung bình và recall trung bình.", "metric-example")],
         "notes": "Độ đo thì thầy đã dạy, em chỉ nói vì sao chọn macro-F1. Champa nhiều ảnh gấp hơn hai lần Bangla, nên mô hình lúc nào cũng đoán Champa vẫn có accuracy khoảng bốn mươi phần trăm. "
                  "Macro-F1 tính riêng từng giống rồi mới lấy trung bình, nên lộ ra lỗi này."}])


def closing():
    """So sánh 6 mô hình, ma trận nhầm lẫn, độ bền, demo, nhận xét, kết luận, tài liệu, cảm ơn."""
    res = {m: fin(m) for m in MODELS}
    err = {m: d["n_errors"] for m, d in res.items()}
    n_test = sum(map(sum, res["trad_fusion"]["confusion_matrix"]))
    near = ("trad_color", "trad_hog", "a_vgg16")
    assert err["trad_fusion"] == 0 and all(0 < err[m] <= 3 for m in near) and min(err["trad_edge"], err["a_lenet"]) > 10, "lời viết cho: ghép đúng hết; màu, HOG, VGG16 sai 1-3 ảnh; cạnh, LeNet sai hơn 10"
    rows = [[*MODELS[m], f4(d["macro_f1"]), f4(d["accuracy"])] for m, d in res.items()]
    s = [{"key": "chung-compare", "title": f"So sánh {len(MODELS)} mô hình trên test", "stack": True, "tab_h": "0.52\\textheight", "bsize": "\\normalsize",
          "src": [f"final/{m}/metrics.json" for m in MODELS],
          "table": [["Mô hình", "Đặc trưng / kiến trúc", "Macro-F1", "Accuracy"]] + [[f"**{c}**" for c in r] if m == "trad_fusion" else r for m, r in zip(MODELS, rows)],
          "bullets": [f"Mô hình ghép đúng cả {n_test} ảnh test",
                      f"Màu, HOG, VGG16 sai {min(err[m] for m in near)} đến {max(err[m] for m in near)} ảnh, quá ít để xếp hạng"],
          "why": [("Mô hình ghép đạt 1.0000, có phải hoàn hảo không?", f"Không. Kết quả này chỉ đúng với {n_test} ảnh test chụp cùng điều kiện với ảnh huấn luyện. Khi thêm nhiễu, macro-F1 của nó giảm mạnh (trang độ bền).", "kiem_tra_kho"),
                  ("So như vậy có công bằng không?", "Cùng tập test và cùng độ đo. Mô hình truyền thống học lại trên train + val; CNN chỉ học trên train vì val dùng để dừng sớm. "
                   "CNN báo cáo lần chạy seed 42. Code: src/experiments/chung/final_eval.py.", None)],
          "notes": "Đây là sáu mô hình trên cùng tập test. Histogram màu ghép với HOG đúng toàn bộ. Tuy vậy màu, HOG và VGG16 cũng chỉ sai vài ảnh, nên nhóm em không nói cái nào hơn hẳn trong nhóm này. "
                   "Khác biệt rõ là ở vector cạnh và LeNet, mỗi mô hình sai hơn mười ảnh."}]

    pairs = {m: dict(err_pairs(m)) for m in MODELS}
    (p1, k1), (p2, k2) = sum(map(Counter, pairs.values()), Counter()).most_common(2)
    rest = sum(pairs[m].get(p, 0) for m in MODELS if m not in ("trad_edge", "a_lenet") for p in (p1, p2))
    assert (p1, p2, rest) == ("Sagor → Bangla", "Sagor → Champa", 2), "lời viết cho: hai cặp nhầm nhiều nhất đều là Sagor, bốn mô hình còn lại chỉ mắc hai lần"
    s.append({"key": "chung-confusion", "title": "Ma trận nhầm lẫn trên test", "image": F / "final_confusion_all.png", "stack": True, "img_h": "0.68\\textheight", "bsize": "\\small",
              "src": ["final/errors.csv"],
              "bullets": [f"**{k1 + k2} trên {sum(err.values())} lượt sai** là Sagor bị đoán thành Bangla hoặc Champa"],
              "notes": "[Chỉ hàng Sagor của vector cạnh và LeNet] Hơn một nửa số lượt sai là quả Sagor bị đoán thành Bangla hoặc Champa. "
                       "Lỗi này gần như chỉ có ở vector cạnh và LeNet; bốn mô hình còn lại chỉ mắc hai lần."})

    g = {m: j(f"kiem_tra_kho/{m}/metrics.json") for m in MODELS}
    low = {m: min(d["stress"][k]["macro_f1"] for k in STRESS) for m, d in g.items()}
    assert max(low, key=low.get) == "a_vgg16" and low["a_vgg16"] > 0.85 and all(x < 0.5 for m, x in low.items() if m != "a_vgg16"), "lời viết cho: chỉ VGG16 không giảm sâu ở phép nào"
    assert low["trad_fusion"] == g["trad_fusion"]["stress"]["noise10"]["macro_f1"] and low["trad_color"] == g["trad_color"]["stress"]["v0.6"]["macro_f1"]
    show = ("trad_color", "trad_fusion", "a_lenet", "a_vgg16")       # 4 / 6 mô hình cho vừa bảng 5 cột; cạnh và HOG ở why
    line = lambda name, get: [name] + [f4(get(g[m])) for m in show]
    other = lambda m: ", ".join(f"{STRESS_NAME[k].lower()} {f4(g[m]['stress'][k]['macro_f1'])}" for k in STRESS)
    s.append({"key": "chung-robust", "title": "Độ bền khi ảnh bị biến đổi", "stack": True, "tab_h": "0.54\\textheight", "bsize": "\\normalsize",
              "src": [f"kiem_tra_kho/{m}/metrics.json" for m in MODELS],
              "table": [["Macro-F1", *(MODELS[m][0] for m in show)], line("Ảnh gốc", lambda d: d["macro_f1"])]
                       + [line(STRESS_NAME[k], lambda d, k=k: d["stress"][k]["macro_f1"]) for k in STRESS],
              "bullets": ["**VGG16 bền nhất:** không phép biến đổi nào kéo macro-F1 xuống dưới 0.85"],
              "why": [("Cạnh và HOG thì sao?", f"Cạnh: {other('trad_edge')}. HOG: {other('trad_hog')}. Cả hai đều có phép làm macro-F1 xuống dưới 0.5.", "kiem_tra_kho"),
                      ("Biến đổi ảnh như thế nào?", "Nhân kênh V với 0.6 hoặc 1.4, cộng nhiễu Gauss σ = 10, xoay 30 độ, che 25% ảnh. Chỉ áp lên ảnh test, không huấn luyện lại. Code: src/core/transforms.py, hàm apply_transform.", None)],
              "notes": "Nhóm em biến đổi ảnh test rồi chấm lại, không huấn luyện lại. "
                       "Mô hình ghép đúng hết ảnh gốc, nhưng khi thêm nhiễu macro-F1 chỉ còn {}. Mô hình màu thì hỏng khi ảnh tối đi. ".format(f4(low["trad_fusion"]))
                       + "VGG16 không đứng đầu trên ảnh gốc, nhưng là mô hình duy nhất không giảm sâu ở phép nào."})

    demo = {e["key"]: e for e in json.loads((ROOT / "models" / "models.json").read_text(encoding="utf-8"))}
    assert demo["a_lenet"]["run"] == res["a_lenet"]["run"], f"LeNet của demo ({demo['a_lenet']['run']}) khác biến thể chốt ({res['a_lenet']['run']}): chạy export_demo"
    s.append({"key": "chung-demo", "title": "Chương trình demo", "sec": 80, "image": crop("demo_screenshot", (90, 0, 1330, 760)), "ratio": 0.36, "img_h": "0.68\\textheight", "bsize": "\\small", "valign": "c",
              "refs": "gradio",
              "bullets": ["Đưa ảnh vào, nhận **tên giống và xác suất** bốn lớp", "So sánh LeNet với mô hình ghép trên cùng một ảnh",
                          "Chức năng khác: thử độ bền, chấm lại tập test, Grad-CAM"],
              "why": [("Vì sao demo không có VGG16?", "File mô hình VGG16 nặng, còn demo cần nạp nhanh trên CPU. LeNet và mô hình ghép đều nhỏ. Code: app/app.py, app/core.py.", None)],
              "notes": "Nhóm em xin chạy thử chương trình. [Tab 1: ảnh Sabri Kola, Dự đoán] Em đưa vào một ảnh test, chương trình trả về tên giống và xác suất của bốn lớp. "
                       "[Tab 2: ảnh Champa Kola, Chạy tất cả] Cùng một ảnh, em chạy LeNet và mô hình ghép để so. "
                       "[Tab 6: LeNet, Tính metric] Tab này chấm lại cả tập test, số ra khớp với bảng lúc nãy."})

    s.append({"key": "chung-review", "section": "Nhận xét và kết luận", "title": "Nhận xét: ưu điểm và hạn chế", "stack": True, "tab_h": "0.52\\textheight", "bsize": "\\normalsize",
              "table": [["Phương pháp", "Ưu điểm", "Hạn chế"],
                        ["Màu", "đơn giản, sai rất ít", "hỏng khi đổi độ sáng"],
                        ["Cạnh, HOG", "không phụ thuộc màu", "kém khi ảnh có nhiễu"],
                        ["Ghép màu + HOG", "đúng hết test, học nhanh", "kém khi ảnh có nhiễu"],
                        ["LeNet", "chịu nhiễu tốt", "điểm test thấp nhất"],
                        ["VGG16", "bền nhất khi ảnh thay đổi", "mô hình nặng"]],
              "bullets": ["**Ảnh chụp giống bộ dữ liệu: dùng mô hình ghép. Ảnh thay đổi nhiều: dùng VGG16.**"],
              "notes": "Không mô hình nào tốt ở mọi mặt. Mô hình ghép có điểm test cao nhất nhưng yếu khi ảnh có nhiễu. "
                       "LeNet chịu nhiễu tốt, đổi lại điểm trên ảnh gốc thấp nhất. Nếu ảnh chụp giống bộ dữ liệu thì nhóm em chọn mô hình ghép, còn nếu điều kiện chụp thay đổi thì chọn VGG16.",
              "handoff": f"Bạn {TD} trình bày kết luận."})
    noise = {m: d["stress"]["noise10"]["macro_f1"] for m, d in g.items()}
    assert max(noise["trad_edge"], noise["trad_hog"], noise["trad_fusion"]) < 0.5 and noise["a_lenet"] > 0.95 and min(res, key=lambda m: res[m]["macro_f1"]) == "a_lenet"
    corner = _mean(max(dicts("thien_lech_nen/table_corners.md"), key=lambda d: float(_mean(d["Macro-F1"])))["Macro-F1"])
    s.append({"key": "chung-conclusion", "title": "Kết luận", "src": ["thien_lech_nen/table_corners.md"],
              **_groups([("Kết quả đạt được", [f"So sánh {len(MODELS)} mô hình; mô hình ghép đúng cả {n_test} ảnh test.",
                                               "Đo được độ bền của từng mô hình và ảnh hưởng của nền.",
                                               "Có chương trình demo chạy trên máy cá nhân."]),
                         ("Hạn chế còn tồn tại", [f"Nền ảnh để lộ giống: chỉ nhìn bốn góc ảnh đã đạt macro-F1 **{corner}**.",
                                                  "Ảnh của cùng một quả có thể nằm ở cả train và test."])]),
              "why": [("Bốn góc ảnh là thí nghiệm gì?", "Cắt bốn góc 64 x 64, gần như không có quả chuối, rút HOG rồi đưa vào Logistic Regression, chấm bằng 5-fold trên dev. "
                       "Điểm cao cho thấy điều kiện chụp của mỗi giống khác nhau. Code: src/experiments/thaiduy/segment.py.", None)],
              "notes": "Nhóm em đã so sáu mô hình trong cùng điều kiện. Hạn chế lớn nhất là nền ảnh: chỉ nhìn bốn góc, gần như không thấy quả, mô hình vẫn đoán đúng phần lớn. "
                       "Vì vậy điểm cao ở đây chưa chắc giữ được khi chụp chỗ khác. Hướng tiếp theo là chụp thêm trên nhiều loại nền và chia dữ liệu theo từng quả."})
    s.append({"key": "chung-refs", "title": "Tài liệu tham khảo", "size": 14, "bsize": "\\footnotesize",
              # số [k] đọc từ mục 7.1 của báo cáo, đặt cuối dòng: mở đầu bằng [k] thì beamer đọc thành nhãn mục
              "bullets": [f"Ferdaus và cộng sự (2024). BananaImageBD, Version 2. Mendeley Data {ref('ptfscwtnyz.2')}",
                          f"Bài giảng môn CS231, Nhập môn Thị giác máy tính, Trường ĐH Công nghệ Thông tin {ref('CS231')}",
                          f"Pass, Zabih, Miller (1996). Comparing Images Using Color Coherence Vectors. ACM Multimedia {ref('Pass, G.')}",
                          f"Dalal, Triggs (2005). Histograms of Oriented Gradients for Human Detection. CVPR {ref('Dalal')}",
                          f"Cover, Hart (1967). Nearest Neighbor Pattern Classification. IEEE Trans. Information Theory {ref('Cover, T.')}",
                          f"LeCun và cộng sự (1998). Gradient-Based Learning Applied to Document Recognition. Proc. IEEE {ref('LeCun')}",
                          f"Simonyan, Zisserman (2015). Very Deep Convolutional Networks. ICLR {ref('Simonyan')}",
                          f"Pedregosa và cộng sự (2011). Scikit-learn: Machine Learning in Python. JMLR {ref('Pedregosa')}",
                          f"Ergün (2025). High precision banana variety identification. Scientific Reports {ref('Ergün')}",
                          "**Khai báo:** nhóm có dùng công cụ AI (Claude Code, Codex CLI) hỗ trợ lập kế hoạch thí nghiệm, viết code, soạn nháp báo cáo và slide; chi tiết ở mục 7.3 của báo cáo."],
              "notes": "Đây là các tài liệu chính, danh sách đầy đủ có trong báo cáo. Nhóm em có dùng công cụ AI hỗ trợ và đã khai báo ở đây."})
    s.append({"key": "chung-thanks", "title": "Cảm ơn thầy và các bạn đã lắng nghe",
              "bullets": [f"Mã nguồn, báo cáo, slide và demo: {REPO}"],
              "notes": "Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe."})
    return _own(s)


def backup():
    """Trang dự phòng (phụ lục): khác gì với bài báo dùng cùng bộ dữ liệu."""
    leak, clean = _leak()
    n_cfg = j("luoi_chinh/summary.json")["n_configs"]
    corner = next(_mean(d["Macro-F1"]) for d in dicts("thien_lech_nen/table_corners.md") if d["Đặc trưng + bộ phân lớp"].startswith("HOG"))
    vgg = j("kiem_tra_kho/a_vgg16/metrics.json")
    worst = min(vgg["stress"][k]["macro_f1"] for k in STRESS)
    return _own([{"key": "chung-vs-paper", "title": "Thực nghiệm khác với tài liệu tham khảo", "stack": True, "tab_h": "0.58\\textheight", "bsize": "\\small", "refs": "ergun",
                  "src": ["ro_ri_du_lieu/table.md", "thien_lech_nen/table_corners.md", "kiem_tra_kho/a_vgg16/metrics.json"], "colspec": "p{2.6cm} p{3.8cm} p{4.2cm} p{4.4cm}",
                  "table": [["Nội dung", f"Bài báo {ref('Ergün')}", "Nhóm", "Kết quả đo"],
                            ["Chia dữ liệu", "5-fold trên bản đã tăng cường", "chia trên ảnh gốc trước, tăng cường sau", f"histogram HSV + KNN: accuracy {leak} nếu tăng cường trước, {clean} nếu chia trước"],
                            ["Ảnh hưởng của nền", "không khảo sát", "chỉ đưa vào bốn góc ảnh", f"HOG + Logistic Regression: macro-F1 {corner}"],
                            ["Độ bền", "không khảo sát", "5 phép biến đổi ảnh test", f"VGG16: macro-F1 thấp nhất {f4(worst)}"],
                            ["Chọn cấu hình", "không nêu cách chọn cho bộ phân lớp", f"lưới {n_cfg} cấu hình truyền thống; mỗi CNN chạy 3 seed", "bảng chọn cấu hình ở từng phương pháp"]],
                  "bullets": ["Không so trực tiếp điểm số với bài báo, vì hai bên chia dữ liệu khác nhau"],
                  "notes": "Bài báo này dùng cùng bộ dữ liệu nhưng chia fold trên bản đã tăng cường, nên ảnh gốc và bản biến đổi của nó có thể nằm ở hai phía. "
                           "Nhóm em chia trên ảnh gốc trước, rồi kiểm tra thêm ảnh hưởng của nền và độ bền, là hai phần bài báo không có. Vì cách chia khác nhau nên nhóm em không so trực tiếp điểm số."}])
