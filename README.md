# Nhận diện giống chuối từ ảnh: Đồ án CS231

Nhận diện 4 giống chuối Bangladesh (Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola) từ ảnh. Các phương pháp chính đều nằm trong bài giảng CS231: đặc trưng màu (histogram, moment, màu chủ đạo, CCV), vector cạnh (Roberts, Prewitt, Sobel, Laplacian), HOG, KNN, Logistic Regression, CNN (LeNet học từ đầu, VGG16 transfer learning đóng băng) và phân đoạn tách nền; ngoài bài giảng chỉ có momentum của SGD (giúp SGD bớt dao động) và phép mở/đóng làm sạch mask sau Otsu. Các phương pháp được so sánh qua các thí nghiệm kiểm chứng và các lưới chọn cấu hình (lưới chính và các lưới bổ sung), để mỗi lựa chọn chính đều có số liệu so với phương án thay thế. Kết quả cuối là 6 mô hình: 4 truyền thống, 2 CNN.

- **Input:** ảnh chụp chuối. **Output:** giống chuối dự đoán và xác suất từng lớp.
- Vì sao chọn cấu hình này (lựa chọn, thí nghiệm chứng minh, số liệu, code): [docs/lua-chon-va-thuc-nghiem.md](docs/lua-chon-va-thuc-nghiem.md)
- Kế hoạch thực nghiệm: [docs/ke-hoach-thuc-nghiem.md](docs/ke-hoach-thuc-nghiem.md)
- Đối chiếu tài liệu tham khảo (link, chữ để Ctrl+F, vị trí trong code): [docs/doi-chieu-tai-lieu.md](docs/doi-chieu-tai-lieu.md)
- Nhật ký thực nghiệm (đã làm gì, vì sao, bằng chứng): [docs/nhat-ky-thuc-nghiem.md](docs/nhat-ky-thuc-nghiem.md)
- Báo cáo: [report/report.pdf](report/report.pdf) (LaTeX, template UIT: [report/latex/](report/latex/); bản .docx, [.md](report/report.md)) · Slide Beamer style UIT: bản nộp [slides/bao-cao-do-an-nop.pdf](slides/bao-cao-do-an-nop.pdf) (chỉ các trang chính), bản đủ có phụ lục [slides/bao-cao-do-an.pdf](slides/bao-cao-do-an.pdf) ([.tex](slides/bao-cao-do-an.tex), bản kèm lời thuyết trình, .pptx), bản tóm tắt 5 phút trước demo [slides/tom-tat-5-phut.pdf](slides/tom-tat-5-phut.pdf) (soạn tay, [.tex](slides/tom-tat-5-phut.tex)) · Kịch bản thuyết trình và câu hỏi dự trù: [docs/kich-ban-thuyet-trinh.md](docs/kich-ban-thuyet-trinh.md) · Hỏi đáp chi tiết: [docs/hoi-dap-bao-ve.md](docs/hoi-dap-bao-ve.md)
- Tổng hợp mọi kết quả: [results/summary.md](results/summary.md), [results/summary.csv](results/summary.csv)

## Về repo này

Mỗi thành viên tự đưa phần mình phụ trách lên repo này ([hướng dẫn](HUONG-DAN-UP-CODE.md)). Ngày commit ở đây là ngày đưa code lên. Quá trình phát triển và các lần chạy thí nghiệm nằm ở [repo phát triển](https://github.com/Rod-HD/banana-classification).

## Ba phần của đồ án

Mỗi người: 4 mảng kiến thức và 2 mô hình cuối.

| Phần | Người phụ trách | 4 mảng kiến thức | Thí nghiệm | Mô hình cuối |
|---|---|---|---|---|
| 1 | Nguyễn Thái Duy (`thaiduy`) | màu; toán tử cạnh; KNN; phân đoạn (ngưỡng, Otsu) | Các thí nghiệm đặc trưng màu, toán tử cạnh và nhiễu, các thí nghiệm KNN, so các cách tách nền, mô hình nhìn quả hay nhìn nền, lưới chính họ màu và họ cạnh, lưới vùng ảnh, lưới số bin, lưới màu chủ đạo và CCV | `trad_color`, `trad_edge` |
| 2 | Hoàng Quốc Duy (`quocduy`) | HOG; Logistic Regression; ghép đặc trưng; đánh giá và chọn mô hình (accuracy so với macro-F1 khi lệch lớp, quy tắc 1 ĐLC) | Các thí nghiệm HOG và ghép, thời gian phân lớp và Logistic Regression so với KNN, accuracy so với macro-F1 khi lệch lớp, lưới chính họ HOG/ghép, chốt cấu hình truyền thống, các lưới bổ sung của phần 2 | `trad_hog`, `trad_fusion` |
| 3 | Nguyễn Anh Khoa (`khoa`) | LeNet; huấn luyện (SGD momentum, Adam, lr, lô, dừng sớm); transfer learning VGG16 và embedding; độ bền, mô hình nhìn quả hay nhìn nền với CNN, Grad-CAM trong demo | Số tham số của CNN, lượng dữ liệu huấn luyện, đặc trưng thủ công so với embedding, độ bền khi ảnh bị biến đổi (val), lưới embedding VGG16, các lưới CNN 3 seed, mô hình nhìn quả hay nhìn nền với CNN | `a_lenet`, `a_vgg16` |

Phần chung (`chung`): chia dữ liệu, rò rỉ dữ liệu, Version 1 hay Version 2, lưới chính gộp, đánh giá cuối, bộ kiểm tra khó, phân tích lỗi, demo. Phần chung không tính vào khối lượng của ai; khi thuyết trình Quốc Duy nói mở đầu, bài toán, tổng quan, tổng kết, kết luận; Thái Duy nói dữ liệu, chia dữ liệu, độ đo; Khoa nói so sánh, độ bền, khác tài liệu tham khảo, demo. Chủ của từng thí nghiệm: `python -m src.run --list` hoặc [results/OWNERS.md](results/OWNERS.md).

## Kết quả chính

Đánh giá cuối trên tập test (371 ảnh, không dùng để chọn cấu hình). Nhóm truyền thống học lại trên train+val (2100 ảnh) và chọn siêu tham số bằng 5-fold CV; CNN học trên train (1729 ảnh), chọn theo trung bình macro-F1 val của 3 seed, bảng dùng mô hình seed 42. Nguồn: [results/final/table.md](results/final/table.md).

<!-- T:results/final/table.md -->
| Nhóm | Mô hình | Macro-F1 test | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | 0.9973 | 1 | 0.9872 (Sagor) | 0.9967 ± 0.0020 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN | a_lenet (biến thể: a_lenet_s128_sgd1e-3_b16) | 0.9583 | 0.9623 | 14 | 0.9103 (Sagor) | 0.9689 ± 0.0027 (TB 3 seed val) |
| CNN | a_vgg16 (biến thể: a_vgg16_lr1e-3_adam1e-3_b16) | 0.9933 | 0.9946 | 2 | 0.9851 (Bangla) | 0.9910 ± 0.0016 (TB 3 seed val) |
<!-- /T -->

- Mô hình đại diện của nhóm truyền thống: **Hist H-S + HOG + Logistic Regression**, hạng 1 lưới chính (`trad_color` sau lưới màu chủ đạo và CCV có CV cao hơn 0.0003, nhỏ hơn ĐLC, nên coi như ngang); đúng 371/371 (test chỉ 371 ảnh nên không có nghĩa là chắc chắn đúng 100%). CNN tốt nhất: **`a_vgg16`** (VGG16 đóng băng, Adam lr 1e-3, lô 16, sai 2 ảnh; seed 42 là seed có test cao nhất, trung bình 3 seed 0.9879 ± 0.0038).
- **Lưu ý quan trọng (thí nghiệm mô hình nhìn quả hay nhìn nền):** bộ dữ liệu có thiên lệch theo bối cảnh chụp. Chỉ dùng 4 góc ảnh 64 × 64, hầu như không chứa quả chuối, HOG + LogReg vẫn đạt macro-F1 0.9679 (5-fold CV, [results/thien_lech_nen/table_corners.md](results/thien_lech_nen/table_corners.md)). Con số gần 100% là độ chính xác trên bộ dữ liệu này, không phải trong điều kiện chụp bất kỳ.

## Pipeline của 6 mô hình

Chung: ảnh RGB resize 256×256; chia 70/15/15 (train/val/test) phân tầng theo lớp, seed 42. Truyền thống chọn cấu hình bằng 5-fold CV trên train + val rồi học lại trên train + val; CNN học trên train, dừng sớm và chọn cấu hình theo macro-F1 trên val. Test chỉ để báo cáo.

| Mô hình | Pipeline | Cấu hình được chọn thế nào |
|---|---|---|
| `trad_color` | ảnh → lượng tử 8 mức mỗi kênh (512 màu) → CCV: mỗi màu tách phần liên kết (vùng liền ≥ 0.5% ảnh) và không liên kết, 1024 chiều → z-score → LogReg C=10 | Lưới chính chọn họ màu; lưới màu chủ đạo và CCV dò số mức và ngưỡng của CCV; quy tắc "chỉ thay khi hơn quá 1 ĐLC" cho thay Hist HSV (sát ngưỡng) |
| `trad_edge` | ảnh xám → toán tử Roberts → độ lớn gradient → cộng theo 256 hàng và 256 cột (512 chiều) → z-score → KNN k=1, Manhattan | cả 4 toán tử (Sobel, Prewitt, Roberts, Laplacian) vào lưới chính; thí nghiệm toán tử cạnh và nhiễu đo riêng độ nhạy nhiễu |
| `trad_hog` | ảnh xám 64×128 → gradient → histogram 9 hướng mỗi cell 8×8 (phiếu chia cho 2 bin gần nhất) → chuẩn hóa L2 theo block 2×2, 3780 chiều → z-score → LogReg C=0.1 | tham số theo bài giảng (`HOG` trong `src/params.py`); thí nghiệm tham số HOG và lưới tham số HOG dò lại |
| `trad_fusion` | Hist H-S (8×8, bỏ kênh V) ghép HOG → z-score rồi nhân mỗi phần với 1/√(số chiều) → LogReg C=100 | hạng 1 trong 1925 cấu hình của lưới chính |
| `a_lenet` | ảnh 128×128 → chia 255 → Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Dense 120 → Dense 84 → Softmax 4 | học từ đầu, SGD momentum 0.9, lr 1e-3, lô 16; chọn qua lưới ảnh vào và learning rate của LeNet, lưới bộ tối ưu và lô của LeNet (mỗi ô 3 seed) |
| `a_vgg16` | ảnh 224×224 → trừ trung bình ImageNet → thân VGG16 ImageNet đóng băng → Flatten → Dense 1024 → Dense 256 → Softmax 4 | transfer learning, chỉ học phần đầu, Adam lr 1e-3, lô 16; chọn qua lưới learning rate của VGG16, lưới bộ tối ưu và lô của VGG16 (mỗi ô 3 seed) |

Phân đoạn tách nền (Otsu trên khoảng cách màu tới nền + hậu xử lý) không nằm trong 6 mô hình; nó dùng ở thí nghiệm so các cách tách nền, mô hình nhìn quả hay nhìn nền và lưới vùng ảnh để kiểm tra mô hình dựa vào quả hay vào nền.

## Lưới chọn cấu hình

Mỗi cấu hình đã chốt được đặt cạnh mọi tổ hợp thay thế. Code: `src/experiments/chung/grid.py` (phần dùng chung, gộp lưới chính), `src/experiments/thaiduy/` (lưới chính họ màu và họ cạnh, lưới vùng ảnh, lưới số bin, lưới màu chủ đạo và CCV), `src/experiments/quocduy/` (lưới chính họ HOG/ghép, các lưới bổ sung của phần 2), `src/experiments/khoa/` (lưới embedding VGG16, các lưới CNN 3 seed).

- **Lưới chính** ([results/luoi_chinh/](results/luoi_chinh/)): 41 bộ đặc trưng (11 đặc trưng đơn, 30 cặp ghép màu × hình dạng) × mọi cấu hình KNN và Logistic Regression, 1925 cấu hình, chấm bằng 5-fold CV. Bảng so từng cặp phương án của một yếu tố khi mọi yếu tố khác giữ nguyên:

<!-- T:results/luoi_chinh/table_factors.md -->
| Yếu tố | Phương án A | Phương án B | Số cặp cấu hình | Chênh macro-F1 trung bình (A - B) | A tốt hơn | Bằng nhau | B tốt hơn |
|---|---|---|---|---|---|---|---|
| Cách bình chọn KNN | ưu tiên điểm gần | bình chọn số đông | 785 | +0.0022 | 78.1% | 20.4% | 1.5% |
| Độ đo KNN (z-score) | Manhattan | Euclidean | 710 | +0.0230 | 92.1% | 0.0% | 7.9% |
| Chuẩn hóa cho KNN, đặc trưng histogram | Hellinger | z-score + Euclidean | 40 | +0.0072 | 97.5% | 0.0% | 2.5% |
| Chuẩn hóa cho KNN, đặc trưng đơn | vector đơn vị | z-score | 110 | -0.0253 | 14.5% | 0.0% | 85.5% |
| Cách ghép, KNN | chuẩn hóa từng phần | z-score chung | 600 | +0.0196 | 85.0% | 13.3% | 1.7% |
| Cách ghép, LogReg | chuẩn hóa từng phần | z-score chung | 150 | -0.0554 | 40.7% | 0.0% | 59.3% |
| Số láng giềng k=3 so với k=1 | k=3 | k=1 | 314 | -0.0049 | 10.2% | 0.0% | 89.8% |
| Số láng giềng k=5 so với k=1 | k=5 | k=1 | 314 | -0.0105 | 3.8% | 0.0% | 96.2% |
| Số láng giềng k=7 so với k=1 | k=7 | k=1 | 314 | -0.0156 | 3.2% | 0.0% | 96.8% |
| Số láng giềng k=9 so với k=1 | k=9 | k=1 | 314 | -0.0213 | 2.5% | 0.0% | 97.5% |
<!-- /T -->

- **Các lưới bổ sung của hướng truyền thống** (phần 2, vùng ảnh, số bin, embedding VGG16, màu chủ đạo và CCV): mỗi lưới ghi phép so với cấu hình đã chốt ở `results/<tên>/table_rule.md`, theo quy tắc ghi trước khi chạy: chỉ thay khi hơn quá 1 độ lệch chuẩn CV. Chỉ lưới màu chủ đạo và CCV "thay": `trad_color` đổi từ Hist HSV sang CCV (+0.0054 so với ĐLC 0.0051, quyết định sát ngưỡng).
- **Các lưới CNN 3 seed** (CNN): kích thước ảnh, learning rate, bộ tối ưu (Adam, SGD momentum 0.9) và lô; mỗi ô 3 seed, chọn theo trung bình macro-F1 val của 3 seed. Quy tắc này và lưới bộ tối ưu được đặt sau khi đã xem kết quả, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước (mục 4.6 và 6.3 của báo cáo). Ở lưới bộ tối ưu và lô của LeNet, ô được chọn hơn theo val nhưng kém trên test: chọn theo val không bảo đảm test.

## Bộ kiểm tra khó

6 mô hình cuối được chấm thêm trên 5 bản biến đổi của tập test: V×0.6, V×1.4, nhiễu σ=10, xoay +30°, che 25%. Code: `src/core/stress.py`. Nguồn: [results/kiem_tra_kho/table.md](results/kiem_tra_kho/table.md).

<!-- T:results/kiem_tra_kho/table.md -->
| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | Accuracy test | Số ảnh sai / 371 | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% |
|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 1.0000 | 0.9965 | 0.9973 | 1 | 0.1413 | 0.4690 | 0.7642 | 0.9930 | 0.2994 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9570 | 0.9641 | 0.9677 | 12 | 0.6907 | 0.9012 | 0.0850 | 0.7301 | 0.7548 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9834 | 0.9899 | 0.9919 | 3 | 0.9867 | 0.7755 | 0.4842 | 0.5051 | 0.8047 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9976 | 1.0000 | 1.0000 | 0 | 0.9973 | 0.8562 | 0.1716 | 0.9716 | 0.9587 |
| CNN | a_lenet | 0.9695 | 0.9583 | 0.9623 | 14 | 0.8834 | 0.9298 | 0.9546 | 0.8487 | 0.3890 |
| CNN | a_vgg16 | 0.9933 | 0.9933 | 0.9946 | 2 | 0.9846 | 0.9753 | 0.9815 | 0.8986 | 0.8550 |
<!-- /T -->

## Tải repo

```bash
git clone https://github.com/Rod-HD/cs231-banana-classification.git
cd cs231-banana-classification
```

Repo này không kèm `checkpoints/` (trọng số của mọi lần huấn luyện CNN, khoảng 165 MB), bản `.docx` của báo cáo, bản `.pptx` và bản kèm lời thuyết trình của slide; các bản này dựng lại được bằng lệnh ở mục "Dựng báo cáo, slide, kịch bản". Demo và mọi kết quả vẫn dùng được. Muốn chạy lại các bước có CNN mà không huấn luyện lại thì chép thư mục `checkpoints/` từ [repo phát triển](https://github.com/Rod-HD/banana-classification) vào đây.

## Cài đặt

Cần Python 3.13 và kết nối mạng (lần đầu chạy, Keras tải trọng số ImageNet của VGG16; thí nghiệm Version 1 hay Version 2 tải ảnh Version 1 từ Mendeley Data). Máy chỉ cần CPU. `pymupdf` chỉ dùng cho `tests.test_slides`. Slide Beamer và báo cáo PDF cần `pdflatex` (TeX Live hoặc TinyTeX có gói `vntex`); báo cáo cần thêm `pandoc`. Hai công cụ được tìm trên PATH, rồi ở `D:\Programs\TinyTeX\bin\windows` và `D:\Programs\pandoc`; script cài đặt trên Linux thử cài bằng `apt-get`. Nếu không có thì bước dựng slide chỉ sinh file `.tex` và `.pptx`, bước dựng báo cáo bỏ qua file PDF.

```bash
bash scripts/setup_env.sh
```

Trên Windows (PowerShell), cài vào `.venv` của project bằng [uv](https://docs.astral.sh/uv/) và bật UTF-8 cho Python trước khi chạy bất kỳ lệnh nào của repo (code ghi file tiếng Việt):

```powershell
uv venv .venv --python 3.13; uv pip install --python .venv\Scripts\python.exe -r requirements.txt
$env:PYTHONUTF8 = "1"; .venv\Scripts\Activate.ps1
```

Các script `.sh` chạy bằng Git Bash sau khi đã kích hoạt `.venv` (`source .venv/Scripts/activate; export PYTHONUTF8=1`). TensorFlow trên Windows chỉ chạy CPU.

Báo cáo PDF dựng bằng LaTeX theo template UIT: cần `pdflatex` (TinyTeX hoặc TeX Live có gói `vntex`) và `pandoc`; `python -m src.reporting.build_latex` tự tìm hai công cụ này trên PATH, hoặc ở `D:\Programs\TinyTeX\bin\windows` và `D:\Programs\pandoc`.

Lệnh `setup_env.sh` cài đúng các phiên bản trong `requirements.txt`, tức các phiên bản đã dùng để sinh `results/` (`results/environment*.txt`: `environment.txt` của bước chung, `environment_<người>.txt` do `python -m src.run --who <người>` ghi khi chạy phần của người đó). Ảnh gốc đã có sẵn trong `data/raw/`. Để tải lại từ nguồn và kiểm tra mã băm:

```bash
bash scripts/download_data.sh
```

## Những gì có sẵn trong repo (không cần chạy lại)

| Thứ có sẵn | Vị trí | Ghi chú |
|---|---|---|
| Kết quả mọi thí nghiệm | `results/` | bảng, hình, `metrics.json` của từng thí nghiệm |
| Trọng số của các lần huấn luyện CNN | `checkpoints/<run>/best.keras` | kiến trúc + trọng số tốt nhất theo macro-F1 trên val; `state.json` là lịch sử huấn luyện. Có trọng số LeNet của các run cơ sở và của ô được chọn ở các lưới CNN 3 seed (cả 3 seed). VGG16 (mỗi file ~99 MiB) chỉ commit `best.keras` của run được chọn, seed 42 (`a_vgg16_lr1e-3_adam1e-3_b16`); các run VGG16 khác chỉ có `state.json`, muốn chạy lại thì phải huấn luyện lại phần đầu |
| Mô hình cho demo | `models/` | chạy `python app/app.py` được ngay |
| Log của bước đánh giá cuối (08/12) | `logs/` | |
| Báo cáo, slide, kịch bản thuyết trình, nhật ký, hỏi đáp | `report/`, `slides/`, `docs/` | |

Kiểm tra trọng số trong repo cho lại kết quả đã ghi (nạp từng `best.keras`, dự đoán lại, so với `metrics.json`; ghi bảng `results/cnn/table_checkpoints.md`):

```bash
python -m src.models.cnn.checkpoints
```

Bản clone có `best.keras` của 19 run nên lệnh này chấm lại 19 run và ghi đè bảng; bảng đã commit (29 run) chấm khi còn đủ trọng số của các run VGG16.


## Cách đặt tên thí nghiệm

Tên thư mục `results/<tên>/` cũng là tên dùng ở lệnh `python -m src.run <tên>` (danh sách đầy đủ: `python -m src.run --list`).
Tiền tố cho biết nhóm: `mau_` đặc trưng màu; `canh_`, `hog_` cạnh và HOG (`ghep_` ghép đặc trưng); `knn_` KNN; `logreg_` Logistic Regression;
`tach_nen`, `thien_lech_nen` phân đoạn và ảnh hưởng của nền; `luoi_` các lưới tìm cấu hình; `cnn_` mạng nơ-ron.
Một số mã không có thư mục riêng: `luoi_chinh_mau`, `luoi_chinh_canh`, `luoi_chinh_hog_ghep` ghi vào `results/luoi_chinh/records/`;
`thien_lech_nen_cnn` ghi vào `results/thien_lech_nen/`.

## Cấu trúc code

Code được chia theo người phụ trách. Mỗi thí nghiệm (`mau_xao_tron`, `hog_tham_so`, `luoi_lenet_anh_lr`, ...) đăng ký bằng `@experiment` trong đúng một module, có đúng một chủ và chỉ ghi vào thư mục kết quả của mình.

```
src/
  run.py              chạy theo người hoặc theo mã (--who, --new, --list, --owners, --dry-run)
  params.py           mọi siêu tham số và thang giá trị, mỗi khóa ghi slide nào dùng nó
  config.py           đường dẫn, tên lớp, seed
  core/               dùng chung: đọc ảnh, chia tập, CV, độ đo, tiền xử lý, phân đoạn, bộ kiểm tra khó, registry thí nghiệm
  features/           đặc trưng màu (color.py), cạnh (edge.py), HOG (hog.py); base.py: rút và cache
  models/             traditional.py (KNN, Logistic Regression), cnn/ (LeNet, VGG16, huấn luyện, dự đoán, kiểm tra trọng số)
  experiments/
    thaiduy/          phần 1: đặc trưng màu, toán tử cạnh (edge.py), KNN, tách nền và thiên lệch nền, lưới chính họ màu (color_grid.py) và họ cạnh (edge_grid.py), lưới vùng ảnh, số bin, màu chủ đạo và CCV
    quocduy/          phần 2: HOG và ghép (shape.py), Logistic Regression, accuracy so với macro-F1, chốt cấu hình truyền thống, lưới chính họ HOG/ghép (grid.py), các lưới bổ sung
    khoa/             phần 3: số tham số CNN, lượng dữ liệu, embedding, độ bền, lưới embedding VGG16, các lưới CNN 3 seed, CNN nhìn quả hay nhìn nền
    chung/            chia dữ liệu, rò rỉ dữ liệu, Version 1 hay Version 2, gộp lưới chính, bảng các lần huấn luyện CNN, đánh giá cuối, phân tích lỗi, hình lỗi, bộ kiểm tra khó, tổng hợp, demo
  reporting/          báo cáo (build_report, build_latex, md2docx), slide (slides/, beamer_builder, pptx_builder), kịch bản (script.py), hình
notebooks/            notebook của từng phần (phan1_thaiduy, phan2_quocduy, phan3_khoa, chung), sinh bằng notebooks/build_notebooks.py;
                      bản trong repo đã chạy sẵn; chạy lại: python -m nbconvert --to notebook --execute --inplace notebooks/<tên>.ipynb
tests/                kiểm tra tự động (bảng ở mục "Kiểm tra")
```

Từng file có những hàm nào và mỗi hàm làm gì: [docs/cau-truc-code.md](docs/cau-truc-code.md). Mỗi lựa chọn cấu hình dựa trên thí nghiệm nào: [docs/lua-chon-va-thuc-nghiem.md](docs/lua-chon-va-thuc-nghiem.md).

Danh sách bước của từng người: `STEPS` trong `src/experiments/<người>/__main__.py` (`STEPS_NEW`: các lưới bổ sung, chạy bằng `--new`). Thí nghiệm nào thuộc ai, ghi vào đâu, đọc kết quả của ai: [results/OWNERS.md](results/OWNERS.md), sinh từ registry bằng `python -m src.run --owners`.

<details>
<summary>Bảng chủ của từng thí nghiệm (chép tự động từ results/OWNERS.md)</summary>

<!-- T:results/OWNERS.md#1 -->
| Mã | Chủ | Module | Nội dung | Ghi vào |
|---|---|---|---|---|
| mau_xao_tron | thaiduy | `src.experiments.thaiduy.color` | Xáo trộn lưới 4×4 | `results/mau_xao_tron/`, `results/figures/mau_xao_tron_*` |
| mau_do_sang | thaiduy | `src.experiments.thaiduy.color` | Đổi độ sáng (kênh V) | `results/mau_do_sang/`, `results/figures/mau_do_sang_*` |
| mau_so_bin | thaiduy | `src.experiments.thaiduy.color` | Số bin histogram | `results/mau_so_bin/`, `results/figures/mau_so_bin_*` |
| mau_so_sanh | thaiduy | `src.experiments.thaiduy.color` | So sánh đặc trưng màu | `results/mau_so_sanh/`, `results/figures/mau_so_sanh_*` |
| mau_ccv | thaiduy | `src.experiments.thaiduy.color` | CCV | `results/mau_ccv/`, `results/figures/mau_ccv_*` |
| mau_anh_xam | thaiduy | `src.experiments.thaiduy.color` | Ảnh xám | `results/mau_anh_xam/`, `results/figures/mau_anh_xam_*` |
| luoi_chinh_mau | thaiduy | `src.experiments.thaiduy.color_grid` | Lưới chính, họ màu | `results/luoi_chinh/records/mau.json` |
| canh_nhieu | thaiduy | `src.experiments.thaiduy.edge` | Toán tử cạnh và nhiễu | `results/canh_nhieu/`, `results/figures/canh_nhieu_*` |
| luoi_chinh_canh | thaiduy | `src.experiments.thaiduy.edge_grid` | Lưới chính, họ cạnh | `results/luoi_chinh/records/canh.json` |
| luoi_vung_anh | thaiduy | `src.experiments.thaiduy.grid` | Lưới vùng ảnh: tách nền, cắt theo quả | `results/luoi_vung_anh/`, `results/figures/luoi_vung_anh_*` |
| luoi_so_bin | thaiduy | `src.experiments.thaiduy.grid` | Lưới số bin: × bộ phân lớp | `results/luoi_so_bin/`, `results/figures/luoi_so_bin_*` |
| luoi_ccv | thaiduy | `src.experiments.thaiduy.grid` | Lưới màu chủ đạo và CCV | `results/luoi_ccv/`, `results/figures/luoi_ccv_*` |
| knn_chon_k | thaiduy | `src.experiments.thaiduy.knn` | KNN theo k | `results/knn_chon_k/`, `results/figures/knn_chon_k_*` |
| knn_khoang_cach | thaiduy | `src.experiments.thaiduy.knn` | Độ đo và chuẩn hóa | `results/knn_khoang_cach/`, `results/figures/knn_khoang_cach_*` |
| knn_binh_chon | thaiduy | `src.experiments.thaiduy.knn` | Bình chọn uniform/distance | `results/knn_binh_chon/`, `results/figures/knn_binh_chon_*` |
| knn_tim_lang_gieng | thaiduy | `src.experiments.thaiduy.knn` | Brute, K-D Tree, Ball Tree | `results/knn_tim_lang_gieng/`, `results/figures/knn_tim_lang_gieng_*` |
| tach_nen | thaiduy | `src.experiments.thaiduy.segment` | Phương pháp phân đoạn | `results/tach_nen/`, `results/figures/tach_nen_*` |
| thien_lech_nen | thaiduy | `src.experiments.thaiduy.segment` | Thiên lệch nền (đặc trưng thủ công) | `results/thien_lech_nen/`, `results/figures/thien_lech_nen_*` |
| luoi_chinh_hog_ghep | quocduy | `src.experiments.quocduy.grid` | Lưới chính, họ HOG và ghép | `results/luoi_chinh/records/hog.json`, `results/luoi_chinh/records/ghep.json` |
| luoi_c_mo_rong | quocduy | `src.experiments.quocduy.grid_extra` | Lưới C mở rộng: LogReg trên 41 bộ đặc trưng | `results/luoi_c_mo_rong/`, `results/figures/luoi_c_mo_rong_*` |
| luoi_ghep_ba | quocduy | `src.experiments.quocduy.grid_extra` | Lưới ghép ba phần: màu + cạnh + HOG, cạnh + HOG | `results/luoi_ghep_ba/`, `results/figures/luoi_ghep_ba_*` |
| luoi_hog | quocduy | `src.experiments.quocduy.grid_extra` | Lưới tham số HOG: × bộ phân lớp | `results/luoi_hog/`, `results/figures/luoi_hog_*` |
| lech_lop | quocduy | `src.experiments.quocduy.imbalance` | Accuracy và macro-F1 | `results/lech_lop/`, `results/figures/lech_lop_*` |
| thoi_gian_phan_lop | quocduy | `src.experiments.quocduy.linear` | Thời gian huấn luyện/dự đoán | `results/thoi_gian_phan_lop/`, `results/figures/thoi_gian_phan_lop_*` |
| logreg_so_knn | quocduy | `src.experiments.quocduy.linear` | Tuyến tính so với KNN | `results/logreg_so_knn/`, `results/figures/logreg_so_knn_*` |
| select_traditional | quocduy | `src.experiments.quocduy.select` | Chốt cấu hình truyền thống | `results/select_traditional/`, `results/figures/select_traditional_*` |
| hog_do_sang | quocduy | `src.experiments.quocduy.shape` | HOG và độ sáng | `results/hog_do_sang/`, `results/figures/hog_do_sang_*` |
| hog_tham_so | quocduy | `src.experiments.quocduy.shape` | Tham số HOG | `results/hog_tham_so/`, `results/figures/hog_tham_so_*` |
| hog_che_khuat | quocduy | `src.experiments.quocduy.shape` | Che 25% | `results/hog_che_khuat/`, `results/figures/hog_che_khuat_*` |
| ghep_mau_hog | quocduy | `src.experiments.quocduy.shape` | Ghép màu + HOG | `results/ghep_mau_hog/`, `results/figures/ghep_mau_hog_*` |
| cnn_so_tham_so | khoa | `src.experiments.khoa.cnn` | Số tham số | `results/cnn_so_tham_so/`, `results/figures/cnn_so_tham_so_*` |
| cnn_luong_du_lieu | khoa | `src.experiments.khoa.cnn` | Lượng dữ liệu | `results/cnn_luong_du_lieu/`, `results/figures/cnn_luong_du_lieu_*` |
| so_embedding | khoa | `src.experiments.khoa.cnn` | Embedding | `results/so_embedding/`, `results/figures/so_embedding_*` |
| do_ben_val | khoa | `src.experiments.khoa.cnn` | Độ bền của CNN và mô hình truyền thống | `results/do_ben_val/`, `results/figures/do_ben_val_*` |
| luoi_embedding | khoa | `src.experiments.khoa.grid_cnn` | Lưới embedding VGG16: ImageNet × lưới bộ phân lớp của lưới chính | `results/luoi_embedding/`, `results/figures/luoi_embedding_*` |
| luoi_lenet_anh_lr | khoa | `src.experiments.khoa.grid_cnn` | Lưới ảnh vào và learning rate của LeNet: a_lenet, 3 seed | `results/luoi_lenet_anh_lr/`, `results/figures/luoi_lenet_anh_lr_*` |
| luoi_vgg16_lr | khoa | `src.experiments.khoa.grid_cnn` | Lưới learning rate của VGG16: a_vgg16 đóng băng, 3 seed | `results/luoi_vgg16_lr/`, `results/figures/luoi_vgg16_lr_*` |
| luoi_lenet_toi_uu | khoa | `src.experiments.khoa.grid_cnn` | Lưới bộ tối ưu và lô của LeNet | `results/luoi_lenet_toi_uu/`, `results/figures/luoi_lenet_toi_uu_*` |
| luoi_vgg16_toi_uu | khoa | `src.experiments.khoa.grid_cnn` | Lưới bộ tối ưu và lô của VGG16 | `results/luoi_vgg16_toi_uu/`, `results/figures/luoi_vgg16_toi_uu_*` |
| thien_lech_nen_cnn | khoa | `src.experiments.khoa.segment_cnn` | Thiên lệch nền (CNN) | `results/thien_lech_nen/cnn_metrics.json`, `results/thien_lech_nen/table_cnn.md` |
| ro_ri_du_lieu | chung | `src.experiments.chung.data_leakage` | Rò rỉ do tăng cường trước khi chia | `results/ro_ri_du_lieu/`, `results/figures/ro_ri_du_lieu_*` |
| phien_ban_du_lieu | chung | `src.experiments.chung.data_versions` | Version 1 hay Version 2 của bộ dữ liệu | `results/phien_ban_du_lieu/`, `results/figures/phien_ban_du_lieu_*` |
| final | chung | `src.experiments.chung.final_eval` | Đánh giá cuối trên test | `results/final/`, `results/figures/final_*` |
| luoi_chinh | chung | `src.experiments.chung.grid` | Lưới chính: gộp bản ghi các họ và dựng bảng | `results/luoi_chinh/`, `results/figures/luoi_chinh_*` |
| cnn | chung | `src.experiments.chung.grid` | Bảng mọi lần huấn luyện CNN | `results/cnn/table_runs.md`, `results/cnn/summary_rows.json` |
| kiem_tra_kho | chung | `src.experiments.chung.pipeline` | Bộ kiểm tra khó: pipeline gốc trên test | `results/kiem_tra_kho/` |
<!-- /T -->

</details>

## Chạy thí nghiệm

Chạy lại toàn bộ bằng `bash scripts/run_all.sh`, theo thứ tự chuẩn sau (không chạy lần lượt `--who` của từng người, vì `select_traditional` chạy lại sau lưới màu chủ đạo và CCV sẽ ghi đè trad_color về Hist HSV):

1. `chung-truoc`, `select_traditional`, `luoi_c_mo_rong luoi_ghep_ba luoi_hog`, `luoi_vung_anh luoi_so_bin`, `luoi_ccv`, `quocduy.select --tables`
2. `mau_xao_tron mau_do_sang mau_so_bin mau_so_sanh mau_ccv mau_anh_xam knn_chon_k knn_khoang_cach knn_binh_chon knn_tim_lang_gieng tach_nen thien_lech_nen luoi_chinh_mau luoi_chinh_canh canh_nhieu hog_do_sang hog_tham_so hog_che_khuat ghep_mau_hog thoi_gian_phan_lop luoi_chinh_hog_ghep`
3. `luoi_embedding`, `luoi_lenet_anh_lr luoi_vgg16_lr luoi_lenet_toi_uu luoi_vgg16_toi_uu`, `cnn luoi_chinh`, `lech_lop cnn_so_tham_so cnn_luong_du_lieu so_embedding do_ben_val thien_lech_nen_cnn`
4. `final`, `src.experiments.chung.error_analysis`, `src.experiments.chung.error_figs`, `kiem_tra_kho phien_ban_du_lieu`, `src.experiments.chung.summarize`, `src.experiments.chung.export_demo`, `src.experiments.chung.hand_calc`, `src.run --owners`

Ba lệnh chính của `src/run.py`:

```bash
python -m src.run --list                     # mọi thí nghiệm: tên, chủ, module
python -m src.run --who quocduy              # các bước của một người: quocduy | thaiduy | khoa | chung-truoc | chung-sau
python -m src.run mau_xao_tron thien_lech_nen                      # chạy vài thí nghiệm
```

Các cờ khác:

```bash
python -m src.run --who khoa --dry-run       # chỉ in danh sách bước, không chạy
python -m src.run --who thaiduy --new        # các lưới bổ sung của một người (STEPS_NEW; mặc định --who không chạy chúng)
python -m src.run --who thaiduy --new --dry-run   # in số cấu hình / ô / lệnh sẽ chạy, không chạy
python -m src.run --owners                   # ghi lại results/OWNERS.md từ registry
```

Mỗi bước chạy trong một tiến trình riêng, log nối vào `logs/<bước>.log`. Mỗi người chỉ ghi vào thư mục của mình, nhưng một số mã đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong `results/OWNERS.md`): chạy riêng phần của một người được vì các file đó đã có sẵn; chạy lại toàn bộ thì giữ thứ tự mặc định. `bash scripts/run_all.sh quocduy thaiduy` chỉ chạy vài phần.

Vì trọng số đã có trong `checkpoints/`, các bước huấn luyện CNN không huấn luyện lại: mỗi lệnh nạp trọng số đã lưu rồi chấm lại. Riêng các run VGG16 không có `best.keras` trong repo (mọi run trừ `a_vgg16_lr1e-3_adam1e-3_b16`) sẽ huấn luyện lại phần đầu khi chạy `--who khoa`. Muốn huấn luyện lại từ đầu:

```bash
RETRAIN=1 bash scripts/run_all.sh
```

Huấn luyện CNN chạy trên WSL2 Ubuntu 24.04 với GPU RTX 4060 Laptop, TensorFlow 2.21; bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện, không huấn luyện lại (mục 4.3.3 của báo cáo). Thời gian chạy phụ thuộc máy nên README không ghi. Bảng dưới liệt kê nội dung theo phần; danh sách bước của từng người ở `src/experiments/<người>/__main__.py`.

| Phần | Nội dung | Module chính |
|---|---|---|
| chung (trước) | Môi trường, chia dữ liệu, ảnh gần trùng, rò rỉ dữ liệu khi tăng cường trước khi chia | `src.experiments.chung.env_info`, `src.experiments.chung.split_data`, `src.experiments.chung.data_leakage` |
| thaiduy | Các thí nghiệm đặc trưng màu, toán tử cạnh và nhiễu, các thí nghiệm KNN, phân đoạn tách nền và thiên lệch nền, lưới chính họ màu và họ cạnh, lưới vùng ảnh, lưới số bin, lưới màu chủ đạo và CCV | `src.experiments.thaiduy.color`, `.edge`, `.knn`, `.segment`, `.color_grid`, `.edge_grid`, `.grid` |
| quocduy | Các thí nghiệm HOG và ghép, thời gian phân lớp và Logistic Regression so với KNN, accuracy so với macro-F1 khi lệch lớp, chốt cấu hình truyền thống, lưới chính họ HOG/ghép, các lưới bổ sung của phần 2 | `src.experiments.quocduy.shape`, `.linear`, `.imbalance`, `.select`, `.grid`, `.grid_extra` |
| khoa | Số tham số của CNN, lượng dữ liệu huấn luyện, đặc trưng thủ công so với embedding, độ bền khi ảnh bị biến đổi (val), lưới embedding VGG16, các lưới CNN 3 seed, mô hình nhìn quả hay nhìn nền với CNN | `src.models.cnn.train`, `src.experiments.khoa.cnn`, `.grid_cnn`, `.segment_cnn` |
| chung (sau) | Gộp lưới chính, bảng các lần huấn luyện CNN, đánh giá cuối, phân tích lỗi, bộ kiểm tra khó, Version 1 hay Version 2, tổng hợp, demo, ví dụ tính tay | `src.experiments.chung.grid`, `.final_eval`, `.error_analysis`, `.error_figs`, `.pipeline`, `.data_versions`, `.summarize`, `.export_demo`, `.hand_calc` |
| dựng tài liệu | Hình minh họa, báo cáo (md + docx + pdf), slide (Beamer + pptx), kịch bản thuyết trình; chạy sau cùng | `src.reporting.fig_overview`, `src.reporting.build_report`, `src.reporting.build_latex`, `src.reporting.slides.build` |

Ghi chú:

- Seed cố định (42) cho `random`, `numpy`, TensorFlow; TensorFlow bật chế độ tính toán tất định. Phần truyền thống không phụ thuộc GPU. CNN huấn luyện trên máy hoặc phiên bản thư viện khác có thể lệch nhẹ ở chữ số cuối.
- Phần lớn bảng kết quả in 4 chữ số thập phân; một số bảng in 3 chữ số.
- Đặc trưng đã rút và đầu ra của các thân CNN đóng băng được lưu ở `data/cache/`. Thư mục này không commit (khoảng 8-11 GB, file lớn nhất gần 0.5 GB) và tự sinh lại khi chạy, không cần huấn luyện. `FRESH=1 bash scripts/run_all.sh` xóa cache trước khi chạy.
- Huấn luyện CNN lưu checkpoint mỗi epoch vào `checkpoints/<run>/`. Nếu bị ngắt, chạy lại đúng lệnh cũ sẽ tiếp tục từ epoch dở dang (`--resume`); run đã xong thì dùng lại `best.keras`.
- Bộ kiểm tra khó mặc định tính lại mọi cấu hình. `SKIP_DONE=1 bash scripts/run_all.sh chung-sau` bỏ qua cấu hình đã có kết quả, dùng khi chạy tiếp một lần chạy bị ngắt.
- Mỗi module có hướng dẫn riêng: `python -m <module> --help`. Ví dụ huấn luyện một CNN:

```bash
python -m src.models.cnn.train --model a_lenet --size 128 --optimizer sgd --lr 1e-3 --batch 16 --tag s128_sgd1e-3_b16 --resume
```

## Lưới bổ sung

Thiết kế, số cấu hình và quy tắc chọn ở mục 14 và 15 của [docs/ke-hoach-thuc-nghiem.md](docs/ke-hoach-thuc-nghiem.md); kết quả ở `results/<tên>/` và mục 5.5-5.7 của báo cáo. Tóm tắt: các lưới bổ sung của phần 2, lưới vùng ảnh, lưới số bin, lưới embedding VGG16 giữ cấu hình truyền thống đã chốt; lưới màu chủ đạo và CCV thay `trad_color` từ Hist HSV sang CCV (quyết định sát ngưỡng); các lưới CNN 3 seed chọn biến thể của hai CNN (`a_lenet_s128_sgd1e-3_b16`, `a_vgg16_lr1e-3_adam1e-3_b16`).

```bash
python -m src.run --who thaiduy --new --dry-run    # xem trước
python -m src.run --who thaiduy --new              # chạy; chạy lại là chạy tiếp (cấu hình/run đã có được bỏ qua)
```

- Quy tắc của hướng truyền thống, ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá 1 độ lệch chuẩn CV. Các lưới chỉ in bảng (`results/<tên>/table_rule.md`); riêng lưới màu chủ đạo và CCV ghi `trad_color` mới vào `results/select_traditional/selected.json`, nên `select_traditional` phải chạy trước lưới màu chủ đạo và CCV (thứ tự ở mục "Chạy thí nghiệm"). Sau khi lưới màu chủ đạo và CCV đã thay `trad_color`, chạy lẻ lưới C mở rộng, lưới số bin hoặc lưới màu chủ đạo và CCV sẽ ghi đè `table_rule.md` với mốc so sánh là CCV thay vì Hist HSV; muốn dựng lại đúng bảng thì chạy `bash scripts/run_all.sh`.
- Quy tắc của CNN: chọn ô có trung bình macro-F1 val của 3 seed cao nhất. Quy tắc này được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước (mục 4.6 và 6.3 của báo cáo). `final_run` (`src/models/cnn/runs.py`) đọc ô được chọn ở lưới bộ tối ưu và lô của LeNet, lưới bộ tối ưu và lô của VGG16.

## Dựng báo cáo, slide, kịch bản

Bước `chung-sau` dựng tất cả; dựng riêng:

```bash
python -m src.reporting.build_report     # report/report_template.md -> report/report.md, report.docx; cập nhật bảng trong README.md
python -m src.reporting.build_latex      # report/report.pdf (template LaTeX của UIT; cần pdflatex và pandoc)
python -m src.reporting.slides.build     # slides/bao-cao-do-an.{tex,pdf,pptx}, bao-cao-do-an-ghi-chu.pdf, docs/kich-ban-thuyet-trinh.md
```

- Bảng và số trong báo cáo, slide, kịch bản đọc từ `results/` lúc dựng: báo cáo dùng `{{T:bảng.md}}`, `{{V:file.json:khóa}}`, `{{N:file.csv}}`, `{{C:bảng.md|regex}}`, `{{IF?:file|chữ}}`; slide và kịch bản đọc thẳng JSON. Bảng trong README nằm giữa `<!-- T:đường_dẫn -->` và `<!-- /T -->` được `build_report` chép lại.
- Lời nói, câu "Nếu thầy hỏi" và chỗ chuyển người của từng slide nằm trong `src/reporting/slides/{common,thaiduy,quocduy,khoa,appendix}.py`; phần cố định của kịch bản (hỏi đáp, demo) ở `docs/kich-ban-phan-co-dinh.md`.
- Dựng lại các bảng tổng hợp từ kết quả đã lưu, không chạy lại thí nghiệm: `python -m src.experiments.chung.final_eval --tables`, `python -m src.experiments.chung.pipeline --tables`, `python -m src.experiments.chung.grid --only luoi_chinh --tables`, `python -m src.experiments.chung.grid --only RUNS`, `python -m src.experiments.quocduy.select --tables`, rồi `python -m src.experiments.chung.summarize` (luôn sau cùng, vì nó chép các bảng kia).

## Kiểm tra

Mọi bài kiểm tra chạy bằng `python -m tests.<tên>`, không huấn luyện, không ghi vào `results/` (trừ khi ghi rõ).

| Lệnh | Kiểm gì | Thời gian |
|---|---|---|
| `tests.test_equivalence` | code hiện tại cho đúng kết quả đã lưu, so với `tests/golden/`: T1 đặc trưng trên 8 ảnh trùng từng bit, T2 tên file cache của 11 đặc trưng đơn (cần `data/cache/` đã sinh), T10 demo cho lại số đã ghi; chạy riêng: `python -m tests.test_equivalence T1 T2` | vài giây |
| `tests.test_smoke` | T9: import mọi module, `--help` của mọi module có argparse | 1-2 phút |
| `tests.test_registry` | T11: mỗi mã một chủ, `STEPS` của mỗi người chỉ gồm mã của người đó, mọi file trong `results/` có đúng một chủ, gộp `results/luoi_chinh/records/` cho lại đúng `results/luoi_chinh/metrics.json` | vài giây |
| `tests.test_params` | `src/params.py` khớp giá trị còn nằm trong code | vài giây |
| `tests.test_exp_grid` | code lưới chính (`src/experiments/chung/grid.py`): 1925 cấu hình, quy tắc chọn | vài giây |
| `tests.test_new_grids` | code các lưới bổ sung: số cấu hình hoặc ô từng lưới, tên run, quy tắc chọn trên số giả (kể cả ca sát ngưỡng), chạy tiếp từ chỗ dở, CNN trên đầu vào giả | vài giây |
| `tests.test_slides` | slide: số trang chính, mỗi phương pháp có slide ý tưởng và cách áp dụng, mỗi mô hình cuối có slide phân tích lỗi, số khớp nguồn, người nói và cân thời lượng giữa ba người, câu chữ bắt buộc, pptx khớp Beamer | vài giây (đọc PDF đã dựng) |
| `tests.test_script` | kịch bản: thứ tự trang, số giây mỗi trang theo số tiếng, số khớp nguồn, `file:dòng` đúng, bản rút trong khoảng `CUT_RANGE` của `src/reporting/script.py` (tổng thời lượng in ở đầu `docs/kich-ban-thuyet-trinh.md`) | vài giây |
| `tests.test_report` | báo cáo: bản dựng từ template hiện tại, số 4 chữ số có trong file nguồn của mục, trích dẫn khớp danh mục, đường dẫn code và hình có thật, không có tên phương pháp ngoài phạm vi đồ án, các điểm phải viết đúng có mặt, có khai báo AI | vài giây |

Mọi bài chạy được ngay sau khi clone; riêng T2 của `tests.test_equivalence` cần `data/cache/` đã sinh.

## Dùng công cụ AI

Nhóm dùng Claude Code (Anthropic, mô hình Claude Opus và Claude Fable) và Codex CLI (OpenAI). AI **đề xuất**, nhóm xem xét rồi mới dùng: kế hoạch thực hiện, thiết kế các lưới bổ sung và quy tắc chọn cấu hình, dàn ý slide và kịch bản, câu hỏi dự trù. AI **hỗ trợ thực hiện** theo yêu cầu của nhóm: viết và tổ chức lại code, chạy và theo dõi thí nghiệm, soạn bản nháp báo cáo, slide, kịch bản, rà soát chéo kết quả, rà lỗi và đối chiếu tài liệu tham khảo. Cách kiểm soát: mọi số liệu do code của nhóm sinh ra và lưu trong `results/` (cấu hình máy ghi trong `results/environment*.txt`), tài liệu đọc số từ đó lúc dựng; các bài kiểm tra ở mục trên chứng minh code hiện tại cho đúng kết quả đã lưu và mọi số trong báo cáo, slide có nguồn. Khai báo đầy đủ: mục 7.3 của [báo cáo](report/report.pdf).

## Demo

```bash
python app/app.py
```

Lệnh trên mở giao diện web tại http://127.0.0.1:7860, chỉ máy đang chạy vào được (thêm `--share` để Gradio cấp một link công khai tạm thời; muốn máy khác trong mạng LAN vào thì đổi `server_name` trong `app/app.py` thành `"0.0.0.0"`). Giao diện có 7 tab:

| Tab | Chức năng | Nút và điều khiển chính |
|---|---|---|
| 1. Dự đoán | Tải ảnh, chụp webcam hoặc dán ảnh; giống dự đoán, xác suất 4 lớp, thời gian dự đoán, thông tin giống; nhắc khi xác suất cao nhất dưới 0.6 | chọn mô hình, **Dự đoán**, **Xóa**, ảnh ví dụ |
| 2. So sánh mô hình | Một ảnh qua cả 2 mô hình trong `models/`: bảng xác suất, thời gian, dung lượng; biểu đồ xác suất | **Chạy tất cả mô hình** |
| 3. Giải thích (Grad-CAM) | Bản đồ nhiệt: vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán (`a_lenet`); ảnh sau khi resize đúng như mô hình nhìn thấy | chọn mô hình CNN, chọn lớp cần giải thích, độ đậm lớp phủ, **Tạo bản đồ nhiệt** |
| 4. Thử độ bền | Biến đổi ảnh bằng đúng các phép của bộ kiểm tra khó (độ sáng V, nhiễu, xoay, che, ảnh xám, lật) rồi so dự đoán trước và sau | mẫu phép biến đổi, các thanh trượt, chọn nền, **Áp dụng và dự đoán**, **Đặt lại** |
| 5. Nhiều ảnh | Dự đoán hàng loạt; nếu tên file chứa tên giống thì đếm số ảnh đúng | **Dự đoán tất cả**, **Tải CSV** |
| 6. Đánh giá theo metric | Tính lại accuracy, precision, recall, F1 (từng lớp, macro, weighted), TP/FP/FN, ma trận nhầm lẫn và ảnh bị đoán sai trên val hoặc test, với ảnh gốc hoặc từng phép của bộ kiểm tra khó; đối chiếu với kết quả đã ghi | chọn mô hình, tập, phiên bản ảnh, **Tính metric**, **So sánh mọi mô hình** |
| 7. Kết quả thực nghiệm | Xem mọi bảng `results/**/table*.md` và hình `results/figures/` | chọn bảng, chọn hình |

Số liệu trong demo hoặc tính trực tiếp từ ảnh trong `data/raw` và mô hình trong `models/`, hoặc đọc từ `results/`. Kết quả của tab 6 đối chiếu được với `results/final/table.md` (ảnh gốc; ví dụ `a_lenet` trên test sai 14/371 ảnh, macro-F1 0.9583) và `results/kiem_tra_kho/table.md` (các phép của bộ kiểm tra khó). Phần xử lý nằm trong `app/core.py`, giao diện trong `app/app.py`.

![Tab Dự đoán](results/figures/demo_screenshot.png)

![Tab Giải thích (Grad-CAM)](results/figures/demo_gradcam.png)

![Tab Đánh giá theo metric](results/figures/demo_metric.png)

Dự đoán một ảnh trên dòng lệnh:

```bash
python app/app.py --image app/examples/sabri_kola_sabri_kola_104.jpg --model a_lenet
```

Mô hình nằm trong `models/` (`models/models.json`): `a_lenet` (run `a_lenet_s128_sgd1e-3_b16`, ảnh 128 × 128) và `trad_best` (Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần, tức `trad_fusion`). `a_vgg16` không có trong demo vì quá nặng (khoảng 40.7 triệu tham số, phần thân VGG16 chạy trên ảnh 224 × 224 cho mỗi lần dự đoán). `app/variety_info.json` chỉ ghi thông tin có nguồn dẫn, chỗ chưa có nguồn để `"TODO"`. Mô hình chỉ học ảnh một quả chuối trên nền trơn của 4 giống; với ảnh khác bối cảnh, kết quả không đáng tin.

## Dữ liệu

| Lớp | Số ảnh gốc | train | val | test |
|---|---|---|---|---|
| Bangla Kola | 444 | 311 | 66 | 67 |
| Champa Kola | 994 | 695 | 150 | 149 |
| Sabri Kola | 509 | 356 | 76 | 77 |
| Sagor Kola | 524 | 367 | 79 | 78 |
| **Tổng** | **2471** | **1729** | **371** | **371** |

Ảnh nằm trong `data/raw/<lớp>/`; danh sách chia tập cố định (stratified 70/15/15, seed 42) nằm trong `data/splits/`. Tên thư mục lớp đã được đổi sang dạng `snake_case` so với bản gốc; nội dung ảnh giữ nguyên.

**Nguồn và giấy phép.** Dữ liệu thuộc bộ *BananaImageBD: A Comprehensive Image Dataset of Common Banana Varieties with Different Ripeness Stages in Bangladesh* (Ferdaus và cộng sự, Mendeley Data, Version 2, DOI: [10.17632/ptfscwtnyz.2](https://doi.org/10.17632/ptfscwtnyz.2); bài báo mô tả: *Data in Brief* 58, 111239), phát hành theo giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Repo chứa phần ảnh gốc phân loại giống chuối (`data/raw/`). Bản Augmented của tác giả (7413 ảnh) không dùng nên không có trong repo (lý do: thí nghiệm rò rỉ dữ liệu khi tăng cường trước khi chia). Logo trong `slides/figures/uit-logo.png` là logo của Trường ĐH Công nghệ Thông tin, lấy từ trang uit.edu.vn, chỉ dùng cho slide của đồ án. Bốn ảnh trong `app/examples/` được sao từ tập test của bộ dữ liệu này.

## Cấu trúc thư mục

```
data/raw/         ảnh gốc theo lớp
data/splits/      danh sách train/val/test cố định
data/cache/       đặc trưng đã rút (không commit; tự sinh lại khi chạy)
notebooks/        notebook của từng phần
src/              code, chia theo người phụ trách (mục "Cấu trúc code"); chạy bằng python -m src.run hoặc python -m <module>
results/          kết quả từng thí nghiệm (results/<tên>/), hình (results/figures/), tổng hợp (summary.*), chủ của từng thí nghiệm (OWNERS.md)
models/           mô hình dùng cho demo
checkpoints/      trọng số của từng lần huấn luyện CNN: <run>/best.keras, <run>/state.json
logs/             log của các lần chạy (logs/<bước>.log)
app/              demo: giao diện (app.py), phần xử lý (core.py), thông tin giống chuối, ảnh ví dụ
report/           báo cáo (report_template.md → report.md, report.docx; report/latex/ → report.pdf theo template LaTeX của UIT)
slides/           slide trình bày: Beamer LaTeX style UIT (.tex, .pdf, bản kèm ghi chú, theme beamerthemeUIT.sty) và bản .pptx; tom-tat-5-phut.tex là bản 5 phút soạn tay
docs/             kế hoạch, nhật ký thực nghiệm, kịch bản thuyết trình, phần cố định của kịch bản, hỏi đáp khi bảo vệ,
                  cấu trúc code (cau-truc-code.md), lựa chọn và thực nghiệm chứng minh (lua-chon-va-thuc-nghiem.md), đối chiếu tài liệu tham khảo
scripts/          cài môi trường, tải dữ liệu, chạy toàn bộ thí nghiệm, sinh docs/cau-truc-code.md
tests/            kiểm tra tự động (mục "Kiểm tra"); tests/golden/: kết quả đối chứng của tests.test_equivalence
```
