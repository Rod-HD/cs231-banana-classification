"""Gom kết quả của mọi thí nghiệm thành results/summary.csv và results/summary.md.

    python -m src.experiments.chung.summarize
"""
from __future__ import annotations

import argparse
import json

import pandas as pd

from ...config import RESULTS_DIR

ORDER = ["ro_ri_du_lieu", "phien_ban_du_lieu", "mau_xao_tron", "mau_do_sang", "mau_so_bin", "mau_so_sanh", "mau_ccv", "mau_anh_xam", "canh_nhieu", "hog_do_sang", "hog_tham_so", "hog_che_khuat", "ghep_mau_hog", "knn_chon_k", "knn_khoang_cach", "knn_binh_chon", "knn_tim_lang_gieng", "thoi_gian_phan_lop", "logreg_so_knn",
         "select_traditional", "cnn", "cnn_so_tham_so", "cnn_luong_du_lieu", "so_embedding", "do_ben_val", "lech_lop", "tach_nen", "thien_lech_nen", "final", "kiem_tra_kho"]
TITLE = {"ro_ri_du_lieu": "Rò rỉ do tăng cường trước khi chia", "phien_ban_du_lieu": "Version 1 hay Version 2 của bộ dữ liệu", "mau_xao_tron": "Xáo trộn lưới 4×4", "mau_do_sang": "Đổi độ sáng (kênh V)",
         "mau_so_bin": "Số bin histogram", "mau_so_sanh": "So sánh đặc trưng màu", "mau_ccv": "CCV", "mau_anh_xam": "Ảnh xám",
         "canh_nhieu": "Toán tử cạnh và nhiễu", "hog_do_sang": "HOG và độ sáng", "hog_tham_so": "Tham số HOG", "hog_che_khuat": "Che 25%",
         "ghep_mau_hog": "Ghép màu + HOG",
         "knn_chon_k": "KNN theo k", "knn_khoang_cach": "Độ đo và chuẩn hóa", "knn_binh_chon": "Bình chọn uniform/distance",
         "knn_tim_lang_gieng": "Brute, K-D Tree, Ball Tree",
         "thoi_gian_phan_lop": "Thời gian huấn luyện/dự đoán", "logreg_so_knn": "Tuyến tính so với KNN", "cnn_so_tham_so": "Số tham số", "cnn_luong_du_lieu": "Lượng dữ liệu",
         "so_embedding": "Embedding", "do_ben_val": "Độ bền của CNN", "lech_lop": "Accuracy và macro-F1", "tach_nen": "Phương pháp phân đoạn",
         "thien_lech_nen": "Thiên lệch nền"}


def tables_of(exp):
    """Liệt kê tên các file bảng trong thư mục kết quả của một thí nghiệm."""
    d = RESULTS_DIR / exp
    return sorted(p.name for p in d.glob("table*.md")) if d.exists() else []


def main():
    """Gom kết quả mọi thí nghiệm thành results/summary.csv và results/summary.md."""
    argparse.ArgumentParser(description=__doc__).parse_args()
    rows = []
    for exp in ORDER:
        f = RESULTS_DIR / exp / "summary_rows.json"
        if f.exists():
            rows += json.loads(f.read_text())
    df = pd.DataFrame(rows)
    cols = ["experiment", "group", "config", "condition", "eval_set", "macro_f1", "macro_f1_std", "accuracy",
            "n_features", "extract_ms_per_image", "fit_time_s", "predict_ms_per_image"]
    df = df.reindex(columns=[c for c in cols if c in df.columns])
    df.to_csv(RESULTS_DIR / "summary.csv", index=False)

    md = ["# Tổng hợp kết quả", "",
          "File này do `python -m src.experiments.chung.summarize` sinh ra từ các file trong `results/`. "
          "Bảng đầy đủ mọi cấu hình: [`summary.csv`](summary.csv) "
          f"({len(df)} dòng). Số trong bảng dùng dấu chấm thập phân.", ""]
    fin = RESULTS_DIR / "final" / "table.md"
    if fin.exists():
        md += ["## 1. Kết quả chính: đánh giá cuối trên tập test", "",
               "\n".join(l for l in fin.read_text().splitlines() if l.startswith("|")), "",
               "Chi tiết từng mô hình (classification report, confusion matrix): `results/final/<tên>/`. "
               "So sánh từng cặp: [`final/table_pairs.md`](final/table_pairs.md). "
               "Ảnh sai: [`final/errors.csv`](final/errors.csv).", ""]
    sel = RESULTS_DIR / "select_traditional" / "table_selected.md"
    if sel.exists():
        md += ["## 2. Cấu hình truyền thống đã chốt (5-fold CV trên train+val)", "",
               "\n".join(l for l in sel.read_text().splitlines() if l.startswith("|")), ""]
    runs = RESULTS_DIR / "cnn" / "table_runs.md"
    if runs.exists():
        md += ["## 3. Các lần huấn luyện CNN (chấm trên val)", "",
               "\n".join(l for l in runs.read_text().splitlines() if l.startswith("|")), ""]
    md += [f"## 4. Danh mục {len(TITLE)} thí nghiệm kiểm chứng", "", "| Mã | Nội dung | Bảng số liệu | Hình |",
           "|---|---|---|---|"]
    figs = sorted(p.name for p in (RESULTS_DIR / "figures").glob("*.png"))
    for exp in ORDER:
        if exp in TITLE:
            t = ", ".join(f"[`{exp}/{n}`]({exp}/{n})" for n in tables_of(exp)) or "chưa có"
            g = ", ".join(f"[`{n}`](figures/{n})" for n in figs if n.startswith(exp + "_")) or "chưa có"
            md.append(f"| {exp} | {TITLE[exp]} | {t} | {g} |")
    g = RESULTS_DIR / "kiem_tra_kho" / "table.md"
    if g.exists():
        md += ["", "## 5. Bộ kiểm tra khó: mô hình đã chốt trên test và bộ kiểm tra khó", "",
               "\n".join(l for l in g.read_text().splitlines() if l.startswith("|")), ""]
    md += ["", "## 6. Số dòng trong summary.csv theo thí nghiệm", "",
           "| Thí nghiệm | Số cấu hình | Macro-F1 cao nhất (ảnh gốc) | Cấu hình đạt cao nhất |", "|---|---|---|---|"]
    for exp, g in df.groupby("experiment", sort=False):
        c = g[g["condition"] == "clean"]
        if len(c):
            b = c.loc[c["macro_f1"].idxmax()]
            md.append(f"| {exp} | {len(g)} | {b['macro_f1']:.4f} | {b['config']} ({b['eval_set']}) |")
    (RESULTS_DIR / "summary.md").write_text("\n".join(md) + "\n")
    print(f"summary.csv: {len(df)} dòng; summary.md đã ghi")


if __name__ == "__main__":
    main()
