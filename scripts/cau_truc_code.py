"""Sinh docs/cau-truc-code.md: mỗi file code có những hàm, lớp nào và chúng làm gì (lấy từ docstring).

Chạy từ gốc repo:  python scripts/cau_truc_code.py
"""
import ast
import subprocess
from pathlib import Path

OUT = Path("docs/cau-truc-code.md")
# File thuộc phần riêng của ai; file không khớp dòng nào là phần chung.
OWN = [("src/experiments/thaiduy/", "td"), ("src/features/color.py", "td"), ("src/features/edge.py", "td"),
       ("src/core/segmentation.py", "td"), ("src/core/preprocess.py", "td"), ("src/reporting/slides/thaiduy.py", "td"),
       ("src/experiments/quocduy/", "qd"), ("src/features/hog.py", "qd"), ("src/reporting/slides/quocduy.py", "qd"),
       ("src/experiments/khoa/", "k"), ("src/models/cnn/", "k"), ("src/reporting/slides/khoa.py", "k")]
NAMES = {"chung": "Phần chung (cả ba người dùng)",
         "td": "Phần của Nguyễn Thái Duy: đặc trưng màu, đặc trưng cạnh, phân đoạn, các thí nghiệm KNN",
         "qd": "Phần của Hoàng Quốc Duy: HOG, các thí nghiệm Logistic Regression, ghép đặc trưng, chọn mô hình",
         "k": "Phần của Nguyễn Anh Khoa: LeNet, VGG16, huấn luyện CNN"}
# Thứ tự in trong phần chung: file nền trước, công cụ dựng báo cáo và kiểm tra sau.
ORDER = ["src/config.py", "src/params.py", "src/run.py", "src/core/", "src/features/", "src/models/", "src/experiments/",
         "app/", "src/reporting/", "notebooks/", "scripts/", "tests/"]

HEAD = """# Cấu trúc code

File này liệt kê từng file code của đồ án: file đó để làm gì, có những hàm và lớp nào, mỗi hàm làm gì.
Nội dung lấy từ docstring trong code và sinh bằng `python scripts/cau_truc_code.py`, nên sửa code xong thì chạy lại lệnh đó.

Cách đọc:

- Phần chung đứng trước, sau đó là phần riêng của từng người. File nào cả ba người cùng dùng thì chỉ nằm ở phần chung.
- Tên hàm **in đậm** là một thí nghiệm: chạy bằng `python -m src.run <tên>`, kết quả ghi vào `results/<tên>/`, hình ghi vào `results/figures/<tên>_*`.
- Mở file trong VS Code bằng Ctrl+P rồi gõ tên file; tìm hàm bằng Ctrl+F. Mọi tham số đã chốt nằm ở `src/params.py`.
- Lựa chọn nào dựa trên thí nghiệm nào: [lua-chon-va-thuc-nghiem.md](lua-chon-va-thuc-nghiem.md). Câu hỏi hay gặp và chỗ mở code: [hoi-dap-bao-ve.md](hoi-dap-bao-ve.md), mục G.

## Thư mục

| Thư mục | Chứa gì |
|---|---|
| `src/config.py`, `src/params.py` | đường dẫn, tên 4 lớp, seed; mọi siêu tham số và các giá trị đã thử |
| `src/run.py` | lệnh chạy thí nghiệm theo tên hoặc theo người |
| `src/core/` | phần dùng chung: đọc ảnh, 5-fold, độ đo, phân đoạn, biến đổi ảnh, bộ kiểm tra khó, đăng ký thí nghiệm |
| `src/features/` | đặc trưng thủ công: màu (`color.py`), cạnh (`edge.py`), HOG (`hog.py`) |
| `src/models/` | bộ phân lớp truyền thống (`traditional.py`: KNN, Logistic Regression, chuẩn hóa) và CNN (`cnn/`) |
| `src/experiments/<người>/` | thí nghiệm của từng người; `chung/` là các bước cả nhóm dùng (chia dữ liệu, lưới chính, đánh giá cuối) |
| `src/reporting/` | dựng báo cáo, slide và kịch bản từ `results/` |
| `app/` | chương trình demo (Gradio) |
| `notebooks/` | notebook của từng phần, sinh bằng `build_notebooks.py` |
| `scripts/` | cài môi trường, tải dữ liệu, chạy lại toàn bộ |
| `tests/` | kiểm tra tự động |

## Ai trình bày file nào

`src/models/traditional.py` nằm ở phần chung vì cả hai bạn dùng: Thái Duy trình bày KNN và chuẩn hóa (`make_scaler`, `make_clf`), Quốc Duy trình bày Logistic Regression và ghép đặc trưng (`make_clf`, `BlockScaler`).
`src/core/segmentation.py` do Thái Duy trình bày; thí nghiệm nền của Khoa và demo cũng gọi nó.
`src/core/cv.py` (5-fold) và bước chọn cấu hình `src/experiments/quocduy/select.py` do Quốc Duy trình bày.
`app/core.py` có hàm `gradcam`, Quốc Duy trình bày nếu được hỏi.
"""

first = lambda d: " ".join((d or "").strip().split("\n\n")[0].split()).replace("|", "/")


def exp_code(node):
    """Tên thí nghiệm nếu hàm có decorator @experiment("tên", ...), ngược lại None."""
    for d in node.decorator_list:
        if isinstance(d, ast.Call) and getattr(d.func, "id", "") == "experiment" and d.args:
            return d.args[0].value
    return None


def rows_of(tree):
    """Các dòng (tên, mô tả) của hàm và lớp cấp module, kèm phương thức public có docstring."""
    rows = []
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and not n.name.startswith("__"):
            code = exp_code(n)
            name = f"**`{n.name}`**" if code else f"`{n.name}`"
            if code and code != n.name:
                name += f" (thí nghiệm `{code}`)"
            rows.append((name, first(ast.get_docstring(n))))
        elif isinstance(n, ast.ClassDef):
            rows.append((f"lớp `{n.name}`", first(ast.get_docstring(n))))
            rows += [(f"`{n.name}.{m.name}`", first(ast.get_docstring(m))) for m in n.body
                     if isinstance(m, ast.FunctionDef) and not m.name.startswith("_") and ast.get_docstring(m)]
    return rows


def sh_doc(path):
    """Mô tả của file .sh: các dòng chú thích liền nhau ngay sau dòng #!."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.startswith("#"):
            break
        out.append(line.lstrip("# ").rstrip())
    return " ".join(out)


def main():
    """Đọc mọi file .py và .sh do git quản lý, nhóm theo người, ghi docs/cau-truc-code.md."""
    files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.py", "*.sh"],
                           capture_output=True, text=True, encoding="utf-8").stdout.split()
    groups = {k: [] for k in NAMES}
    missing = []
    for f in files:
        p = Path(f)
        if p.name == "__init__.py" and p.stat().st_size < 200:
            continue
        if p.suffix == ".sh":
            groups["chung"].append((f, sh_doc(p), []))
            continue
        tree = ast.parse(p.read_text(encoding="utf-8"))
        rows = rows_of(tree)
        missing += [f"{f}: {a}" for a, b in rows if not b]
        owner = next((o for prefix, o in OWN if f.startswith(prefix)), "chung")
        groups[owner].append((f, first(ast.get_docstring(tree)), rows))
    rank = lambda item: (next((i for i, prefix in enumerate(ORDER) if item[0].startswith(prefix)), len(ORDER)), item[0])
    out = [HEAD]
    for k, title in NAMES.items():
        out.append(f"\n## {title}\n")
        for f, doc, rows in sorted(groups[k], key=rank):
            out.append(f"### `{f}`\n\n{doc}\n")
            if rows:
                out.append("| Hàm / lớp | Làm gì |\n|---|---|")
                out += [f"| {a} | {b} |" for a, b in rows]
                out.append("")
    OUT.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"đã ghi {OUT}: {sum(len(g) for g in groups.values())} file, {sum(len(r) for g in groups.values() for _, _, r in g)} hàm và lớp")
    assert not missing, "thiếu docstring:\n  " + "\n  ".join(missing)


if __name__ == "__main__":
    main()
