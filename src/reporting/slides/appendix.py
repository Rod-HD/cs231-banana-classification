"""Slide phụ lục cho bộ slide chính (src.reporting.slides.build), đứng sau các trang backup() viết tay của từng người.
Mọi bảng và số đọc từ results/ (không gõ tay số); mỗi thí nghiệm một slide hình (results/figures/<mã>_*.png) và một slide cho mỗi bảng
results/<mã>/table*.md, trừ các bảng đã có ở nơi khác (IN_BACKUP). Tiêu đề dùng nhãn tiếng Việt; mã thí nghiệm và đường dẫn chỉ ở ghi chú.
"""
from __future__ import annotations

import re

from ...config import RESULTS_DIR
from ..pptx_builder import md_rows
from .helpers import N_MODELS, cm_example, crop, dicts, j, table
from .refs import APPENDIX

F = RESULTS_DIR / "figures"
R = RESULTS_DIR
# bảng đã có trên trang backup() của từng người hoặc trên slide chính; thí nghiệm có mọi số ở backup() thì không nằm trong DETAIL, NEW_EXP
IN_BACKUP = {"tach_nen/table.md", "thien_lech_nen/table_corners.md", "thien_lech_nen/table_cnn.md", "cnn_luong_du_lieu/table.md",
             "luoi_hog/table_rule.md", "luoi_ghep_ba/table_rule.md", "luoi_embedding/table_rule.md"}
MODEL = {"trad_color": "Màu", "trad_edge": "Cạnh", "trad_hog": "HOG", "trad_fusion": "Ghép"}
# tên trong code → tên trên slide, áp cho ô bảng và dòng dẫn đọc từ results/
NATURAL = [(r" \(select_traditional\)", ""), (r"\[bg\+crop\]", "(nền phẳng, cắt)"), (r"\[bg\]", "(nền phẳng)"), (r"\[crop\]", "(cắt khung)"), (r"\bedge \+", "Cạnh +"),
           (r"Bộ tối ưu: adam", "Adam"), (r"Bộ tối ưu: sgd", "SGD"), (r"Learning rate: ", "lr "), (r"Lô: ", "lô "), (r"Ảnh vào: ", "Ảnh "), (r"^nan$", "NaN"),
           (r"^Lưới .* của (?:LeNet|VGG16): (?=a_)", ""), (r"CNN a_lenet_frac25", "LeNet, 25% train"), (r"\ba_lenet \(LeNet, từ đầu\)", "LeNet (học từ đầu)"), (r"\ba_vgg16 \(VGG16 đóng băng\)", "VGG16 (đóng băng)"),
           (r"\ba_lenet\w*(?:[-.]\w+)*", "LeNet"), (r"\ba_vgg16\w*(?:[-.]\w+)*", "VGG16"), *((rf"\b{k}\b", v) for k, v in MODEL.items()),
           (r"\bhsv_hist\b", "Hist HSV"), (r"\bhog\b", "HOG"), (r"\bknn\b", "KNN"), (r"\blogreg\b", "LogReg"), (r"\bmodel\.summary\(\)", "Keras"), (r"^[A-Z]\d\w?: ", "")]
# bảng lưới CNN: bỏ cột phụ, rút tên cột để chữ đủ to
DROP_COLS = {"Run", "Loss val", "Accuracy train", "Epoch chọn / tổng"}
SHORT_COLS = {"Macro-F1 val": "Val, seed 42", "Seed 43": "Val, seed 43", "Seed 44": "Val, seed 44", "Macro-F1 val TB ± ĐLC (3 seed)": "Val, TB 3 seed", "Loss val TB": "Loss val",
              "Macro-F1 test (seed 42)": "Test, seed 42", "Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)": "Test, TB 3 seed"}


def _natural(text: str) -> str:
    """Đổi một số cụm từ trong bảng, tiêu đề sang cách viết tự nhiên theo danh sách NATURAL."""
    for pat, new in NATURAL:
        text = re.sub(pat, new, text)
    return text


def _head(path) -> str:
    """Dòng tiêu đề "### ..." của một bảng markdown trong results/."""
    return _natural(next((l.lstrip("# ").strip() for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("#")), ""))


def _rows(path) -> list:
    """Bảng markdown trong results/ với tên tự nhiên; bỏ cột DROP_COLS và cột trống."""
    rows = md_rows(path)
    keep = [i for i, c in enumerate(rows[0]) if c not in DROP_COLS and any(r[i] for r in rows[1:])]
    rows[0] = [SHORT_COLS.get(c, c) for c in rows[0]]
    return [[_natural(r[i]) for i in keep] for r in rows]


def _exp_slides(code: str, label: str, note: str = "") -> list:
    """Slide hình rồi slide bảng của một thí nghiệm; slide đầu mang khóa = mã thí nghiệm."""
    tabs = [p for p in sorted((R / code).glob("table*.md")) if f"{code}/{p.name}" not in IN_BACKUP and len(md_rows(p)) <= 60]   # bảng quá dài co lại không đọc được
    base = {"title": label[0].upper() + label[1:], **({"refs": APPENDIX[code]} if code in APPENDIX else {})}
    out = [{**base, "image": f, "notes": f"Hình results/figures/{f.name}; bảng ở results/{code}/.{note}"} for f in sorted(F.glob(f"{code}_*.png"))]
    out += [{**base, "lead": _head(p), "table": _rows(p), "table_size": 10 if len(md_rows(p)) <= 20 else 8,
             "notes": f"Bảng {p.relative_to(R.parent).as_posix()}.{note}"} for p in tabs]
    if out:
        out[0]["key"] = code
    return out


# thí nghiệm kiểm chứng lý thuyết và thí nghiệm phụ: mã → nội dung ngắn
DETAIL = {"ro_ri_du_lieu": "rò rỉ dữ liệu khi tăng cường ảnh trước khi chia", "mau_xao_tron": "histogram bỏ vị trí (xáo trộn ô)", "mau_do_sang": "đổi độ sáng với histogram màu",
          "mau_so_bin": "số bin histogram", "mau_so_sanh": "so sánh các đặc trưng màu", "mau_ccv": "CCV so với histogram cùng số màu", "mau_anh_xam": "bỏ thông tin màu (ảnh xám)",
          "canh_nhieu": "toán tử cạnh dưới nhiễu", "hog_do_sang": "HOG khi đổi độ sáng", "hog_tham_so": "tham số HOG", "hog_che_khuat": "che 25% ảnh", "ghep_mau_hog": "ghép màu và HOG",
          "knn_binh_chon": "KNN: cách bình chọn",
          "thoi_gian_phan_lop": "thời gian huấn luyện, dự đoán", "logreg_so_knn": "bộ phân lớp tuyến tính so với KNN theo số chiều", "lech_lop": "mất cân bằng dữ liệu",
          "tach_nen": "phân đoạn tách nền", "thien_lech_nen": "mô hình dựa vào quả hay vào nền", "cnn_luong_du_lieu": "lượng dữ liệu huấn luyện"}


def detail_slides():
    """Thí nghiệm kiểm chứng của từng phần, cấu hình truyền thống đã chốt, độ bền trên test (ví dụ ảnh, bảng đủ 6 mô hình)."""
    out = [x for code, label in DETAIL.items() for x in _exp_slides(code, label)]
    out.append({"key": "selected", "title": "Cấu hình truyền thống đã chốt (5-fold trên dev)", "table": _rows(R / "select_traditional" / "table_selected.md"),
                "notes": "Bảng results/select_traditional/table_selected.md: bốn cấu hình truyền thống đã chốt sau lưới chính và các lưới bổ sung."})
    out.append({"key": "kiem_tra_kho-examples", "title": "Độ bền trên test: ví dụ ảnh bị biến đổi", "image": F / "kiem_tra_kho_examples.png",
                "notes": "Mỗi lớp một ảnh test: ảnh gốc và các phiên bản biến đổi (src/core/stress.py)."})
    robust = dicts("kiem_tra_kho/table.md")
    out.append({"key": "kiem_tra_kho", "title": f"Độ bền trên test: đủ {N_MODELS} mô hình",
                "table": table("kiem_tra_kho/table.md", ["Mô hình", "Macro-F1 test", *(c for c in robust[0] if c.startswith(("V×", "Nhiễu", "Xoay", "Che")))], rename={"Macro-F1 test": "Ảnh gốc"}),
                "lead": "Macro-F1 trên 371 ảnh test đã biến đổi, không huấn luyện lại.", "notes": "Bảng results/kiem_tra_kho/table.md."})
    out[-1]["table"] = [[_natural(c) for c in r] for r in out[-1]["table"]]
    return out


def error_all_slides():
    """Hình đủ mọi ảnh sai của mô hình có hơn 6 ảnh sai (results/figures/errors_<mô hình>_all.png, do error_figs sinh); thiếu file thì bỏ qua."""
    name = {"trad_edge": "đặc trưng cạnh", "a_lenet": "LeNet", "trad_fusion": "mô hình ghép (trên dev)"}
    return [{"key": f"errors-all-{m}", "title": f"Phân tích lỗi: mọi ảnh sai của {name[m]}", "image": F / f"errors_{m}_all.png",
             "notes": "Đủ mọi ảnh sai (slide chính chỉ hiện 6 ảnh). Nguồn: "
                      + ("ảnh sai khi chấm 5-fold trên dev; trên test cấu hình này không sai ảnh nào." if m == "trad_fusion" else "results/final/errors.csv.")}
            for m in name if (F / f"errors_{m}_all.png").exists()]


# thí nghiệm bổ sung: mã → nội dung ngắn (mỗi bảng results/<mã>/table*.md một slide phụ lục)
NEW_EXP = {"luoi_c_mo_rong": "C mở rộng của LogReg", "luoi_ghep_ba": "ghép màu + cạnh + HOG", "luoi_hog": "tham số HOG × bộ phân lớp", "luoi_vung_anh": "tách nền, cắt vùng quả × lưới bộ phân lớp",
           "luoi_embedding": "embedding ImageNet × lưới bộ phân lớp",
           "luoi_lenet_anh_lr": "LeNet: ảnh vào và learning rate, 3 seed", "luoi_vgg16_lr": "VGG16: learning rate, 3 seed", "luoi_lenet_toi_uu": "LeNet: bộ tối ưu và lô, 3 seed", "luoi_vgg16_toi_uu": "VGG16: bộ tối ưu và lô, 3 seed"}


def new_exp_slides():
    """Slide của các lưới bổ sung: mỗi bảng results/<mã>/table*.md một slide."""
    note = " Quy tắc chọn ghi trước khi chạy: docs/ke-hoach-thuc-nghiem.md mục 14."
    return [x for code, label in NEW_EXP.items() for x in _exp_slides(code, label, note)]


def appendix_slides():
    """Ví dụ độ đo, Version 1 hay Version 2, các bảng của lưới chính, ảnh lỗi gộp."""
    phien_ban_du_lieu = j("phien_ban_du_lieu/metrics.json"); d2r = phien_ban_du_lieu["results"]; d2t = dicts("phien_ban_du_lieu/table.md")
    ham = phien_ban_du_lieu["nearest_hamming_to_v2"]
    diff = sorted((d["Chênh CV"] for d in d2t), key=float)
    std = sorted(float(d["CV, Version 2"].split("±")[1]) for d in d2t)
    same = [m for m, r in d2r.items() if r["test_errors_v2"] == r["test_errors_v2_plus"]]
    moved = [f"mô hình {_natural(m)} từ {r['test_errors_v2']} thành {r['test_errors_v2_plus']} ảnh sai" for m, r in d2r.items() if m not in same]

    byc = dicts("luoi_chinh/table_fusion_by_c.md")
    CH = "Chênh (từng phần - chung)"; WIN = "Số cặp đặc trưng (trên 30) mà chuẩn hóa từng phần tốt hơn"
    first_pos = next(d for d in byc if float(d[CH]) > 0)
    pos = [d for d in byc if float(d["C"]) >= float(first_pos["C"])]
    best_lr = next(d for d in dicts("luoi_chinh/table_fusion_best.md") if d["Bộ phân lớp"] == "LogReg")["C hoặc k hay gặp nhất, từng phần"]
    luoi_c_mo_rong = next(d for d in dicts("luoi_c_mo_rong/table_rule.md") if d["Mô hình"] == "trad_fusion")

    hog = dicts("luoi_chinh/table_fusion_hog.md")
    kc = sorted(d["KNN: ghép, z-score chung"] for d in hog); kp = sorted(d["KNN: ghép, chuẩn hóa từng phần"] for d in hog)
    k_win = sum(float(d["KNN: ghép, chuẩn hóa từng phần"]) > max(float(d["KNN: màu riêng"]), float(d["KNN: HOG riêng"])) for d in hog)

    knn = dicts("luoi_chinh/table_knn.md"); ks = [c for c in knn[0] if c.startswith("k=")]
    k1 = sum(float(d["k=1"]) == max(float(d[c]) for c in ks) for d in knn)
    sc = dicts("luoi_chinh/table_knn_scale.md")
    man = sum(float(d["z-score, Manhattan"]) > float(d["z-score, Euclidean"]) for d in sc)
    hel = [d["Đặc trưng"] for d in sc if d["Hellinger"] != "-" and float(d["Hellinger"]) == max(float(v) for k, v in d.items() if k != "Đặc trưng" and v != "-")]

    top = dicts("luoi_chinh/table_top.md")
    top_lr_hog = sum(d["Bộ phân lớp"] == "LogReg" and d["Đặc trưng"].endswith("+ HOG") for d in top)

    return [
        {"key": "metric-example", "title": "Độ đo: ví dụ đọc ma trận nhầm lẫn (VGG16, test)", "image": crop("confusion_vgg16", (60, 50, 1130, 500), src=R / "final" / "a_vgg16" / "confusion_matrix.png"), "ratio": 0.5,
         "bullets": ["Hàng là lớp thật, cột là lớp dự đoán; chia theo tổng hàng thì đường chéo là recall", "Ví dụ: " + cm_example()],
         "notes": "Ví dụ tính tay cho slide độ đo."},
        {"key": "phien_ban_du_lieu", "title": "Version 1 hay Version 2 của bộ dữ liệu", "stack": True, "refs": "data data-v1", "src": ["phien_ban_du_lieu/metrics.json", "phien_ban_du_lieu/table.md"],
         "table": table("phien_ban_du_lieu/table.md", ["Cấu hình", "CV, Version 2", "CV, thêm 41 ảnh của Version 1 vào phần huấn luyện", "Chênh CV", "Test, Version 2", "Test, thêm ảnh Version 1"],
                        rename={"CV, thêm 41 ảnh của Version 1 vào phần huấn luyện": "CV, thêm 41 ảnh Version 1", "Test, thêm ảnh Version 1": "Test, thêm ảnh"}),
         "tab_h": "0.36\\textheight", "bsize": "\\footnotesize",
         "bullets": [f"Hai phiên bản chỉ khác nhau ở {phien_ban_du_lieu['n_only_v1']} ảnh Champa Kola có trong Version 1 mà không có trong Version 2; không ảnh nào gần trùng với ảnh Version 2 "
                     f"(khoảng cách Hamming gần nhất từ {min(ham)} đến {max(ham)}, ngưỡng gần trùng là 2)",
                     f"Thêm các ảnh này vào phần huấn luyện, giữ nguyên phần đánh giá: chênh CV từ {diff[0]} đến {diff[-1]}, nhỏ hơn độ lệch chuẩn giữa các fold "
                     f"({std[0]:.4f} đến {std[-1]:.4f}) ở cả {len(d2t)} cấu hình",
                     f"Trên test: {len(same)} cấu hình giữ nguyên số ảnh sai" + (f"; {'; '.join(moved)}" if moved else "") + ". Kết luận: thêm ảnh của Version 1 không có lợi",
                     "Các ảnh thêm đều thuộc Champa Kola, lớp đã đông nhất và không phải lớp bị nhận kém"],
         "notes": "Thí nghiệm Version 1 hay Version 2: thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện của 4 cấu hình truyền thống đã chốt, đánh giá trên cùng fold giữ lại và cùng tập test "
                  "của Version 2. Bảng: results/phien_ban_du_lieu/table.md, table_versions.md."},
        {"key": "luoi_chinh-factors", "title": "Lưới chính: mọi yếu tố, so từng cặp phương án (bảng đầy đủ)",
         "table": table("luoi_chinh/table_factors.md", ["Yếu tố", "Phương án A", "Phương án B", "Số cặp cấu hình", "Chênh macro-F1 trung bình (A - B)", "A tốt hơn", "Bằng nhau", "B tốt hơn"],
                        rename={"Số cặp cấu hình": "Số cặp", "Chênh macro-F1 trung bình (A - B)": "Chênh (A - B)"}),
         "notes": "Bảng đầy đủ của results/luoi_chinh/table_factors.md. Các dòng \"Cách ghép\" so ở cùng một giá trị C; với LogReg phép so này không công bằng, xem hai slide sau."},
        {"key": "luoi_chinh-fusion-best", "title": "Lưới chính: hai cách ghép ở tham số tốt nhất", "stack": True, "tab_h": "0.30\\textheight",
         "lead": "Macro-F1 5-fold CV, trung bình trên 30 cặp đặc trưng màu × hình dạng; mỗi cách ghép lấy C hoặc k tốt nhất của chính nó trên từng cặp. Chênh tính trước khi làm tròn.",
         "table": table("luoi_chinh/table_fusion_best.md", ["Bộ phân lớp", "z-score chung", "Chuẩn hóa từng phần", "Chênh trung bình", "Từng phần tốt hơn / bằng / kém hơn",
                                                     "C hoặc k hay gặp nhất, z-score chung", "C hoặc k hay gặp nhất, từng phần"],
                        rename={"Chuẩn hóa từng phần": "Từng phần", "Chênh trung bình": "Chênh", "Từng phần tốt hơn / bằng / kém hơn": "Tốt hơn / bằng / kém (30 cặp)",
                                "C hoặc k hay gặp nhất, z-score chung": "C, k tốt nhất: chung", "C hoặc k hay gặp nhất, từng phần": "C, k tốt nhất: từng phần"}),
         "bullets": ["So ở cùng một giá trị C thì kết luận đảo ngược với LogReg (trang sau): chia đặc trưng cho căn số chiều d tương đương chia C cho d",
                     "Kết luận: giữ chuẩn hóa từng phần, kèm điều kiện phải chọn lại C"],
         "notes": "Bảng cho câu hỏi \"vì sao ghép bằng chuẩn hóa từng phần\"; lời lý giải nằm trong kịch bản."},
        {"key": "luoi_chinh-fusion-by-c", "title": "Lưới chính: hai cách ghép theo từng mức C", "table": R / "luoi_chinh" / "table_fusion_by_c.md", "stack": True, "tab_h": "0.52\\textheight",
         "bsize": "\\footnotesize", "src": ["luoi_chinh/table_fusion_by_c.md", "luoi_chinh/table_fusion_best.md", "luoi_c_mo_rong/table_rule.md"],
         "bullets": [f"Chênh lệch âm đến từ các mức C nhỏ: ở C = {byc[0]['C']}, chuẩn hóa từng phần chỉ còn {byc[0]['Chuẩn hóa từng phần']} ({byc[0]['Bộ phân lớp']})",
                     f"Từ C = {first_pos['C']} trở lên, chuẩn hóa từng phần hơn và thắng ở " + ", ".join(f"{d[WIN]}/30" for d in pos) + " cặp đặc trưng",
                     f"Giới hạn: C tốt nhất của chuẩn hóa từng phần hay gặp nhất là {best_lr}, mức cao nhất của lưới chính. Thử thêm C lớn hơn thì tốt nhất cũng chênh "
                     f"{luoi_c_mo_rong['Chênh (mới - đã chốt)']} so với cấu hình đã chọn, nên giữ ({{PL:luoi_c_mo_rong}})"],
         "notes": "Macro-F1 5-fold CV trung bình trên 30 cặp đặc trưng màu × hình dạng, theo từng mức C. Chia đặc trưng cho căn số chiều d tương đương với chia C cho d, "
                  "nên cùng một C mà hai cách ghép ứng với hai mức điều chuẩn khác nhau."},
        {"key": "luoi_chinh-fusion-hog", "title": "Lưới chính: ghép từng đặc trưng màu với HOG so với dùng riêng", "src": ["luoi_chinh/table_fusion_hog.md"],
         "table": [[c.replace("màu riêng", "màu").replace("HOG riêng", "HOG").replace("ghép, z-score chung", "ghép chung").replace("ghép, chuẩn hóa từng phần", "ghép từng phần") for c in r]
                   for r in md_rows(R / "luoi_chinh" / "table_fusion_hog.md")],
         "lead": "Macro-F1 5-fold CV của cấu hình tốt nhất. \"Ghép chung\": z-score chung; \"ghép từng phần\": chuẩn hóa từng phần.",
         "notes": f"Với KNN, ghép theo z-score chung cho {kc[0]} đến {kc[-1]}, gần điểm của HOG dùng riêng ({hog[0]['KNN: HOG riêng']}): phần màu hầu như không có tiếng nói "
                  f"trong khoảng cách. Chuẩn hóa từng phần cho {kp[0]} đến {kp[-1]}, cao hơn cả hai phần dùng riêng ở {k_win}/{len(hog)} đặc trưng màu."},
        {"title": "Lưới chính: KNN theo k trên từng đặc trưng đơn", "lead": _head(R / "luoi_chinh" / "table_knn.md") + ". k = 1 thì hai cách bình chọn cho cùng kết quả.", "table": R / "luoi_chinh" / "table_knn.md", "src": ["luoi_chinh/table_knn.md"],
         "notes": f"Macro-F1 tốt nhất của KNN theo từng giá trị k, lấy trên mọi độ đo, mọi cách chuẩn hóa và hai cách bình chọn. k = 1 tốt nhất trên {k1}/{len(knn)} đặc trưng đơn."},
        {"title": "Lưới chính: KNN theo cách chuẩn hóa và độ đo", "lead": _head(R / "luoi_chinh" / "table_knn_scale.md"), "table": R / "luoi_chinh" / "table_knn_scale.md", "src": ["luoi_chinh/table_knn_scale.md"],
         "notes": f"Cùng chuẩn hóa z-score, Manhattan hơn Euclidean trên {man}/{len(sc)} đặc trưng. Hellinger (chỉ áp cho histogram và HOG) là cách tốt nhất của: "
                  + (", ".join(hel) or "không đặc trưng nào") + "."},
        {"title": "Lưới chính: 15 cấu hình cao nhất và cấu hình đã chốt", "lead": _head(R / "luoi_chinh" / "table_top.md"), "table_size": 8,
         "table": [[_natural(c) for c in r] for r in table("luoi_chinh/table_top.md", ["Hạng (CV)", "Đặc trưng", "Bộ phân lớp", "Cấu hình", "Số chiều", "Macro-F1 (5-fold CV)", "Ghi chú"])], "src": ["luoi_chinh/table_top.md"],
         "notes": f"Cấu hình đã chốt đứng hạng 1. {top_lr_hog}/{len(top)} cấu hình đầu bảng là một đặc trưng màu ghép với HOG, bộ phân lớp Logistic Regression; "
                  "các dòng còn lại cũng là màu ghép HOG nhưng dùng KNN."},
        {"title": "Lưới chính: so các bộ phân lớp trên mọi bộ đặc trưng", "lead": _head(R / "luoi_chinh" / "table_clf.md"), "table": R / "luoi_chinh" / "table_clf.md",
         "notes": "Số bộ đặc trưng mà mỗi bộ phân lớp cho macro-F1 cao nhất, và macro-F1 trung bình của cấu hình tốt nhất. Không bộ phân lớp nào thắng ở mọi nơi."},
        {"title": "Lưới chính: các bộ đặc trưng cao nhất × bộ phân lớp", "lead": _head(R / "luoi_chinh" / "table_top_features.md"), "table": R / "luoi_chinh" / "table_top_features.md",
         "notes": "Các bộ đặc trưng có macro-F1 cao nhất trong 41 bộ."},
        {"key": "errors-all", "title": f"Phân tích lỗi: ảnh test bị ít nhất một trong {N_MODELS} mô hình đoán sai", "image": F / "final_errors_all.png", "ratio": 0.42,
         "table": R / "final" / "table_error_pairs.md",
         "notes": "Hình gộp mọi ảnh sai (mỗi mô hình có slide lỗi riêng ở phần chính). Bảng: results/final/table_error_pairs.md, table_hard_images.md, table_error_context.md."},
    ]

