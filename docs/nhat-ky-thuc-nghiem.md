# Nhật ký thực nghiệm

File này ghi từng thí nghiệm của đồ án: câu hỏi, cấu hình, lệnh chạy, file kết quả và quyết định rút ra. Số liệu đọc từ `results/`, mỗi kết luận ghi kèm đường dẫn file nguồn. Giả thuyết và thiết kế thí nghiệm nằm ở [kế hoạch thực nghiệm](ke-hoach-thuc-nghiem.md). Danh sách mã thí nghiệm, người phụ trách, module và nơi ghi kết quả nằm ở `results/OWNERS.md`.

Nhãn:

- **[đo]**: có số liệu, kèm đường dẫn tới file kết quả.
- **[lập luận]**: dựa trên tính chất phương pháp hoặc quan sát, chưa có phép đo riêng.

Quy ước chung cho mọi thí nghiệm:

- Chỉ số chính là macro-F1, vì dữ liệu lệch lớp (thí nghiệm accuracy so với macro-F1).
- Nhóm truyền thống: 5-fold stratified CV trên train+val (2100 ảnh). "a ± b" là trung bình ± độ lệch chuẩn (ĐLC) qua 5 fold.
- CNN: học trên train (1729 ảnh), dừng sớm và chọn trên val (371 ảnh). Số ảnh học của hai nhóm ghi ở tiêu đề `results/kiem_tra_kho/table.md`.
- Các phép biến đổi dùng để kiểm chứng (xáo trộn, đổi độ sáng, nhiễu, che, ảnh xám, xoay) chỉ áp lên phần chấm (fold giữ lại hoặc val). Mô hình luôn học trên ảnh sạch.
- Tập test không dùng để chọn. Cột test 3 seed của các lưới CNN 3 seed chỉ để báo cáo.

---

## 1. Môi trường và cách chạy

### Máy chạy

- Cấu hình máy và phiên bản thư viện: `results/environment.txt` (bước chung) và `results/environment_thaiduy.txt`, `results/environment_quocduy.txt`, `results/environment_khoa.txt` (mỗi người). Cả bốn file ghi cùng một máy: WSL2 trên Windows, 16 CPU, RAM 11.2 GB, GPU NVIDIA GeForce RTX 4060 Laptop GPU, Python 3.13.18, TensorFlow 2.21.0, Keras 3.15.1, scikit-learn 1.9.1, OpenCV 5.0.0, scikit-image 0.26.0.
- Huấn luyện CNN và các lưới chạy trên WSL2 + GPU. KNN và Logistic Regression chạy trên CPU.
- Các lưới thí nghiệm chạy trên WSL2 ngày 04/12/2026. Các lưới CNN 3 seed chạy trên WSL2 + GPU; hai lưới bộ tối ưu và lô (LeNet, VGG16) được nhóm chốt ngày 07/12, xong lúc 04:35 ngày 08/12.
- Bước đánh giá cuối ngày 08/12 chạy trên Windows CPU, cùng phiên bản thư viện, không huấn luyện (các lưới bổ sung của phần 2, lưới vùng ảnh, lưới số bin, lưới embedding VGG16, lưới màu chủ đạo và CCV chỉ dựng lại bảng từ bản ghi đã có): gộp lưới chính, so sánh đặc trưng màu, tham số HOG, ghép màu + HOG, thời gian phân lớp và Logistic Regression so với KNN, so các cách tách nền, mô hình nhìn quả hay nhìn nền, `select_traditional`, các lưới bổ sung của phần 2, lưới vùng ảnh, lưới số bin, lưới màu chủ đạo và CCV, lưới embedding VGG16, `final`, accuracy so với macro-F1, số tham số của CNN, lượng dữ liệu huấn luyện, đặc trưng thủ công so với embedding, độ bền trên val, CNN nhìn quả hay nhìn nền, bộ kiểm tra khó, Version 1 hay Version 2, hình lỗi, xuất mô hình demo. Phần chạy trên Windows không có file môi trường riêng trong `results/`.
- Dự đoán CNN chạy trên CPU trùng số ghi lúc huấn luyện trên GPU (đối chiếu ngày 08/12). `results/cnn/table_checkpoints.md` ghi phép dự đoán lại bằng `best.keras`: khớp 29/29 run được chấm lại. **[đo]**

### Chênh lệch số giữa WSL và Windows

Ngày 08/12 nhóm chạy lại vài cấu hình Logistic Regression trên Windows để kiểm. Lần chạy này chỉ đọc, không ghi vào `results/`, nên các số 6 chữ số dưới đây không có trong `results/`.

| Cấu hình | Chạy lại trên Windows (08/12) | Số trong `results/` |
|---|---|---|
| Hist HSV + LogReg C=0.1 | 0.991333 ± 0.005117 | 0.9913 ± 0.0051 (`results/luoi_ccv/table_rule.md`) |
| CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.996697 ± 0.001967 | 0.9967 ± 0.0020 (`results/luoi_ccv/table_rule.md`) |
| `trad_hog`, `trad_fusion` | trùng 6 chữ số | `results/select_traditional/table_selected.md` |
| Cạnh Roberts + LogReg C=1 | 0.9315 ± 0.0084 | 0.9311 ± 0.0092 (`results/canh_nhieu/table.md`, bản WSL) |

Đặc trưng rút lại trên Windows trùng cache từng bit.

Kết luận: Phần vượt ngưỡng của lưới màu chủ đạo và CCV chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (thí nghiệm toán tử cạnh và nhiễu, lưới chính họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của hai phần này tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows (Roberts + LogReg C=1: 0.9311 ở thí nghiệm toán tử cạnh và nhiễu, 0.9315 ở bảng chốt). Lưới màu chủ đạo và CCV trên Windows vẫn cho "thay" (chênh 0.005364 > ĐLC 0.005117). Nguyên nhân lệch ở vector cạnh chưa kiểm.

Ghi thêm: `results/select_traditional/table.md` chạy trên Windows ở bước đánh giá cuối, nên dòng Cạnh Roberts + LogReg C=1 trong bảng này là 0.9315 ± 0.0084 (bản Windows), khác `results/canh_nhieu/table.md`. **[đo]**

### Cách chạy

- Cài thư viện: `bash scripts/setup_env.sh`. Ảnh gốc có sẵn trong `data/raw/`; tải lại và kiểm SHA-256: `bash scripts/download_data.sh`.
- Mọi lệnh chạy từ gốc repo, với `PYTHONUTF8=1` (`scripts/run_all.sh` tự đặt).
- Chạy lại toàn bộ theo thứ tự chuẩn: `bash scripts/run_all.sh`. Thứ tự này đặt `select_traditional` trước lưới màu chủ đạo và CCV và dựng lại `table_selected.md` sau lưới màu chủ đạo và CCV (`python -m src.experiments.quocduy.select --tables`), vì luoi_ccv ghi đè `trad_color` trong `results/select_traditional/selected.json`.
- Theo người: `python -m src.run --who thaiduy|quocduy|khoa|chung-truoc|chung-sau`. Lưới bổ sung của mỗi người: thêm `--new`. Xem trước các bước: `--dry-run`. Mọi mã: `python -m src.run --list`. Sinh `results/OWNERS.md`: `python -m src.run --owners`.
- Theo mã: `python -m src.run mau_xao_tron mau_do_sang thien_lech_nen`.
- Mỗi bước chạy trong một tiến trình riêng, log nối vào `logs/<bước>.log`.
- Lưới chạy lại là chạy tiếp: cấu hình đã có trong `results/<mã>/records.jsonl` được bỏ qua. Lệnh huấn luyện CNN luôn kèm `--resume`: run đã có `checkpoints/<run>/best.keras` thì dùng lại trọng số. `FRESH=1` xóa `data/cache/`; `RETRAIN=1` xóa `checkpoints/` để huấn luyện lại.
- Mọi siêu tham số nằm ở `src/params.py`.
- Notebook `notebooks/phan1_thaiduy.ipynb`, `notebooks/phan2_quocduy.ipynb`, `notebooks/phan3_khoa.ipynb`, `notebooks/chung.ipynb` chỉ hiển thị kết quả đã lưu và tính lại nhanh vài số, không ghi vào `results/`.

### Quy tắc chọn

- **Truyền thống** (các lưới bổ sung của phần 2, lưới vùng ảnh, lưới số bin, lưới embedding VGG16, lưới màu chủ đạo và CCV): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một ĐLC CV của cấu hình đã chốt; bằng hoặc kém thì giữ ("chưa đủ cơ sở phân biệt"). Quy tắc ghi trước khi chạy, cài ở `keep_or_replace` trong `src/experiments/chung/grid.py`. Mỗi lưới in quyết định ra `results/<mã>/table_rule.md`. Quyết định "thay" được ghi vào `results/select_traditional/selected.json` (hàm `adopt`).
- **CNN** (các lưới CNN 3 seed): chọn ô có trung bình macro-F1 val qua 3 seed (42, 43, 44) cao nhất; bằng nhau thì lấy ô đứng trước (`pick_cell` trong `src/experiments/chung/grid.py`). Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế. **[lập luận]**
- Hai lưới bộ tối ưu và lô (LeNet, VGG16) được đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số liệu của thử nghiệm sơ bộ không nằm trong `results/`. **[lập luận]**
- Biến thể CNN dùng cho đánh giá cuối là ô được chọn ở lưới bộ tối ưu và lô của LeNet, lưới bộ tối ưu và lô của VGG16 (`final_run` trong `src/models/cnn/runs.py`; ghi lại ở `CNN_FINAL` trong `src/params.py`).

---

## 2. Dữ liệu và chia tập (phần chung)

### Dữ liệu gốc

- Bộ BananaImageBD, Version 2, phần phân loại giống, tải từ Mendeley Data. `scripts/download_data.sh` tải file zip và kiểm SHA-256 với giá trị Mendeley công bố.
- 4 lớp, 2471 ảnh (`results/data/near_duplicates.json`): Bangla Kola 444, Champa Kola 994, Sabri Kola 509, Sagor Kola 524 (`results/data/data_stats.json`). Lớp đông nhất gấp khoảng 2.2 lần lớp ít nhất, nên dùng macro-F1 làm chỉ số chính.
- Đọc ảnh nhận cả `.jpg` và `.JPG`, luôn resize về 256×256 (`src/core/data.py`), không giả định mọi ảnh đều đúng 256×256. Ảnh được cache vào `data/cache/`.

### Chia tập

- Lệnh: `python -m src.experiments.chung.split_data` (bước `chung-truoc`). Chia stratified 70/15/15 với seed 42 (`SPLIT`, `SEED` trong `src/params.py`), ghi `data/splits/train.csv`, `data/splits/val.csv`, `data/splits/test.csv`.
- Số ảnh mỗi tập (`results/data/data_stats.json`, hình `results/figures/data_split_counts.png`, ảnh mẫu `results/figures/data_samples.png`):

| Tập | Bangla Kola | Champa Kola | Sabri Kola | Sagor Kola | Tổng |
|---|---|---|---|---|---|
| train | 311 | 695 | 356 | 367 | 1729 |
| val | 66 | 150 | 76 | 79 | 371 |
| test | 67 | 149 | 77 | 78 | 371 |

- CNN học 1729 ảnh train; nhóm truyền thống học lại trên train+val (2100 ảnh) trước khi chấm test (ghi ở tiêu đề `results/kiem_tra_kho/table.md`).

### Ảnh gần trùng

- Cùng lệnh trên tính perceptual hash (pHash 64 bit) cho 2471 ảnh và đếm cặp ảnh theo khoảng cách Hamming (`results/data/near_duplicates.json`, hình `results/figures/near_duplicates_by_distance.png`, `results/figures/near_duplicates_closest_pairs.png`).

| Ngưỡng Hamming | Số cặp | Cặp khác lớp | Cặp train-test | Cặp train-val | Cặp val-test | Ảnh test có ảnh gần trùng trong train |
|---|---|---|---|---|---|---|
| = 0 | 3 | 0 | 0 | 1 | 0 | 0 |
| ≤ 2 | 42 | 1 | 7 | 8 | 2 | 7 |
| ≤ 4 | 383 | 10 | 83 | 86 | 15 | 44 |
| ≤ 6 | 1527 | 56 | 336 | 355 | 62 | 103 |

- Chọn Hamming ≤ 2 làm ngưỡng "gần trùng", ≤ 4 làm ngưỡng rộng hơn. Xem lại cả 42 cặp ở ngưỡng ≤ 2 bằng mắt: chỉ khoảng 4 cặp là cùng một quả chụp lại cùng một mặt (Bangla 76/77, 248/250, 427/428; Sabri 16/17), các cặp còn lại chủ yếu giống bố cục. **[đo]** `results/figures/near_duplicates_by_distance.png`.
- pHash bỏ sót cùng một quả chụp ở tư thế khác và bắt nhầm hai quả khác nhau cùng bố cục, nên số cặp trên không đo được mức trùng theo quả. Ghi vào hạn chế. **[lập luận]**
- Ảnh hưởng của ảnh gần trùng tới kết quả: xem phần phụ của thí nghiệm rò rỉ (mục 6) và `results/final/table_near_duplicates.md`.

---

## 3. Phần của Nguyễn Thái Duy (màu, toán tử cạnh, KNN, phân đoạn)

Chạy cả phần: `python -m src.run --who thaiduy` (các thí nghiệm đặc trưng màu, canh_nhieu, các thí nghiệm KNN, tach_nen, thien_lech_nen, luoi_chinh_mau, luoi_chinh_canh). Lưới bổ sung: `python -m src.run --who thaiduy --new` (luoi_vung_anh, luoi_so_bin, luoi_ccv).

### Các thí nghiệm đặc trưng màu

- **Cấu hình chung.** Đặc trưng ở `src/features/color.py`: Hist RGB (3×32), Hist HSV (8,8,8), Hist H-S (8,8), moment màu (9 chiều), màu chủ đạo (k-means, k=3), CCV và Hist 64 màu (4 mức mỗi kênh). Mỗi đặc trưng chấm bằng hai bộ phân lớp cố định: KNN k=5, Euclidean, z-score; LogReg C=1, z-score. Tinh chỉnh siêu tham số để riêng cho chọn k, độ đo khoảng cách và chuẩn hóa, cách bình chọn, lưới chính và `select_traditional`. Phép biến đổi ở `src/core/transforms.py`.
- **Lệnh.** `python -m src.experiments.thaiduy.color` (tất cả) hoặc `python -m src.experiments.thaiduy.color --only mau_so_bin`; tương đương `python -m src.run mau_xao_tron mau_do_sang mau_so_bin mau_so_sanh mau_ccv mau_anh_xam`.
- **Kết quả.** `results/mau_xao_tron/table.md` … `results/mau_anh_xam/table.md`; hình `results/figures/mau_xao_tron_shuffle.png`, `results/figures/mau_do_sang_brightness.png`, `results/figures/mau_so_bin_bins.png`, `results/figures/mau_so_sanh_color_features.png`, `results/figures/mau_ccv_ccv.png`, `results/figures/mau_anh_xam_grayscale.png`.

**Xáo trộn ô ảnh: histogram có bỏ qua bố cục không?** Xáo trộn lưới 4×4 trên ảnh chấm. Hist RGB, Hist HSV và moment màu sụt đúng +0.000. CCV sụt +0.082 (KNN) và +0.052 (LogReg). HOG sụt +0.687 và +0.699; cạnh Sobel sụt +0.658 và +0.688. Kết luận: histogram và moment không mang thông tin vị trí; HOG và vector cạnh phụ thuộc vị trí. **[đo]** `results/mau_xao_tron/table.md`.

**Đổi độ sáng: HSV có bền với độ sáng hơn RGB không?** Nhân kênh V với 0.6 và 1.4. Với V×0.6: Hist RGB sụt +0.764 đến +0.873; Hist HSV (8,8,8) vẫn sụt +0.663 đến +0.673; Hist H-S chỉ sụt +0.000 (KNN) và +0.027 (LogReg). Kết luận: chuyển sang HSV chưa đủ, phải bỏ hẳn kênh V khỏi đặc trưng. **[đo]** `results/mau_do_sang/table.md`.

**Số bin histogram ảnh hưởng thế nào?** Hist RGB 4 bin mỗi kênh kém rõ (KNN 0.9358 ± 0.0154, LogReg 0.9140 ± 0.0148); từ 8 đến 256 bin các mức gần ngang nhau. Hist HSV 16×16×16 (4096 chiều, 87% phần tử bằng 0): KNN giảm còn 0.9166 ± 0.0150 nhưng LogReg vẫn 0.9916 ± 0.0042. Kết luận: dùng (8,8,8) cho Hist HSV (`HSV_BINS` trong `src/params.py`); lưới số bin kiểm lại với lưới bộ phân lớp đầy đủ. **[đo]** `results/mau_so_bin/table.md`.

**So sánh các đặc trưng màu.** Moment màu (9 chiều) với KNN đạt 0.9716 ± 0.0084 nhưng với LogReg chỉ 0.9079 ± 0.0093. Hist HSV + LogReg cao nhất bảng: 0.9913 ± 0.0051. Kết luận: thứ hạng đặc trưng đổi theo bộ phân lớp, nên mỗi đặc trưng phải chấm bằng cả KNN và LogReg. **[đo]** `results/mau_so_sanh/table.md`.

**CCV có hơn histogram cùng mức lượng tử không?** So với Hist 64 màu: LogReg 0.9752 ± 0.0058 so với 0.9683 ± 0.0082 (chênh 0.0069, cùng cỡ với ĐLC); KNN 0.9465 ± 0.0112 so với 0.9656 ± 0.0098 (CCV kém hơn). Khi xáo trộn 4×4, CCV sụt +0.052 đến +0.082, histogram sụt ≤ +0.003. Kết luận: CCV nhạy với bố cục như dự đoán, nhưng ở tham số mặc định không hơn histogram. Tham số của CCV được dò ở lưới màu chủ đạo và CCV. **[đo]** `results/mau_ccv/table.md`. Giải thích: ảnh một quả chuối trên nền trơn có hầu hết điểm ảnh cùng màu nằm trong vùng liên thông lớn, nên phần "không liên kết" gần như rỗng. **[lập luận]**

**Ảnh xám: bỏ màu thì còn phân biệt được không?** Chế độ "học xám, chấm xám": đặc trưng màu sụt +0.038 đến +0.232; HOG gần như không đổi (LogReg 0.9865 ± 0.0049). Kết luận: bốn giống phân biệt được bằng hình dạng lẫn màu. **[đo]** `results/mau_anh_xam/table.md`. Thí nghiệm mô hình nhìn quả hay nhìn nền cho thấy một phần của con số này đến từ nền ảnh.

### Các thí nghiệm KNN

- **Cấu hình.** Ba đặc trưng đại diện: moment màu (9 chiều), Hist HSV (512 chiều), HOG 64×128 (3780 chiều). 5-fold CV.
- **Lệnh.** `python -m src.experiments.thaiduy.knn` hoặc `python -m src.experiments.thaiduy.knn --only knn_tim_lang_gieng`; tương đương `python -m src.run knn_chon_k knn_khoang_cach knn_binh_chon knn_tim_lang_gieng`.
- **Kết quả.** `results/knn_chon_k/table.md`, `results/knn_chon_k/table_all_k.md`, `results/knn_khoang_cach/table.md`, `results/knn_khoang_cach/table_rank_agreement.md`, `results/knn_binh_chon/table.md`, `results/knn_tim_lang_gieng/table.md`, `results/knn_tim_lang_gieng/table_scaling.md`; hình `results/figures/knn_chon_k_knn_k.png`, `results/figures/knn_khoang_cach_metrics.png`, `results/figures/knn_binh_chon_weights.png`, `results/figures/knn_tim_lang_gieng_knn_algorithms.png`.

**Chọn k: quy tắc k = số lớp + 1 có tốt không?** k=1 tốt nhất ở cả ba đặc trưng: moment 0.9772 ± 0.0029, Hist HSV 0.9753 ± 0.0053, HOG 0.9665 ± 0.0110; k=31 thấp nhất. Kết luận: chọn k bằng CV; lưới chính quét k ∈ {1, 3, 5, 7, 9}. **[đo]** `results/knn_chon_k/table.md`. Giải thích: các lớp tách nhau rõ và mỗi quả thường được chụp nhiều lần ở tư thế gần giống nhau, nên láng giềng gần nhất hầu như luôn cùng lớp; tăng k kéo thêm điểm xa, phần nhiều thuộc lớp đông nhất. **[lập luận]**

**Độ đo khoảng cách và chuẩn hóa.** Sau khi chuẩn hóa về vector đơn vị, Euclidean và cosine cho cùng tập 10 láng giềng ở 100.0% ảnh truy vấn (chưa chuẩn hóa: 11.2% với moment, 18.1% với Hist HSV), và cùng macro-F1 (moment 0.9698, Hist HSV 0.9364, HOG 0.9542). Manhattan tốt nhất trên HOG (0.9782 ± 0.0075). Hellinger trên Hist HSV đạt 0.9756 ± 0.0146. Kết luận: lưới chính dùng Euclidean và Manhattan trên z-score, Euclidean trên vector đơn vị (đặc trưng đơn) và Hellinger (histogram). **[đo]** `results/knn_khoang_cach/table.md`, `results/knn_khoang_cach/table_rank_agreement.md`.

**Cách bình chọn: ưu tiên điểm gần có giúp lớp ít ảnh không?** Chênh macro-F1 giữa hai cách bình chọn nhỏ hơn ĐLC ở mọi dòng; lớn nhất ở moment màu k=15: 0.9551 ± 0.0080 (bình chọn số đông) so với 0.9613 ± 0.0063 (ưu tiên điểm gần). Kết luận: chưa đủ cơ sở phân biệt; giữ cả hai cách trong lưới chính. **[đo]** `results/knn_binh_chon/table.md`.

**Cách tìm láng giềng: Brute Force, K-D Tree hay Ball Tree?** Kết quả cây trùng brute ở mọi trường hợp. Với 3780 chiều, dự đoán 420 ảnh: brute 76.2 ms, K-D Tree 2318.0 ms. Với 9 chiều và 1680 điểm tham chiếu, chênh thời gian ở mức nhiễu đo (bảng chính: brute 2.3 ms, K-D Tree 3.4 ms; bảng phụ: brute 5.3 ms, K-D Tree 5.0 ms). Từ 8400 điểm, K-D Tree nhanh hơn rõ (5.9 ms so với 25.5 ms). Kết luận: cây chỉ có lợi khi ít chiều và tập tham chiếu lớn; với dữ liệu này dùng brute (`KNN_DEFAULT` trong `src/params.py`). **[đo]** `results/knn_tim_lang_gieng/table.md`, `results/knn_tim_lang_gieng/table_scaling.md`.

### Toán tử cạnh và nhiễu

- **Câu hỏi.** Toán tử nào bền với nhiễu? Dự đoán: Prewitt, Sobel (có làm trơn) bền hơn Roberts; Laplacian (bậc hai) nhạy nhất.
- **Cấu hình.** Vector cạnh 512 chiều: tổng độ lớn gradient theo 256 hàng và 256 cột (`src/features/edge.py`). Bốn toán tử Roberts, Prewitt, Sobel, Laplacian. Nhiễu Gauss σ ∈ {2, 5, 10, 20} trên ảnh chấm. KNN k=5 và LogReg mặc định.
- **Lệnh.** `python -m src.experiments.thaiduy.edge` (hoặc `python -m src.run canh_nhieu`).
- **Kết quả.** `results/canh_nhieu/table.md`, `results/canh_nhieu/table_feature_change.md`, hình `results/figures/canh_nhieu_edge_noise.png`.
- **Kết luận.** Thay đổi tương đối của vector ở σ = 5: Prewitt 0.43, Sobel 0.46, Roberts 1.00, Laplacian 2.16. Ở σ = 2, độ sụt macro-F1 theo đúng thứ tự đó (Prewitt, Sobel +0.023 đến +0.223; Roberts +0.461 đến +0.671; Laplacian +0.601 đến +0.825). Từ σ = 10 mọi toán tử sụt ≥ +0.798. Khớp dự đoán. Ngoài dự đoán: vector "tổng theo hàng/cột" rất kém bền với mọi toán tử. Lưới nhiễu có mức σ = 2 vì từ σ = 10 các toán tử không còn phân biệt được. Trên ảnh gốc, Roberts + LogReg cao nhất (0.9311 ± 0.0092, bản WSL; xem mục 1). **[đo]** `results/canh_nhieu/table.md`, `results/canh_nhieu/table_feature_change.md`.

### Lưới chính họ màu và họ cạnh

- **Câu hỏi.** Trong lưới đầy đủ, mỗi lựa chọn của KNN và LogReg có hơn mọi phương án thay thế không?
- **Cấu hình.** Mọi đặc trưng màu (6 loại) và 4 vector cạnh × mọi cấu hình KNN (k ∈ {1, 3, 5, 7, 9} × bình chọn số đông/ưu tiên điểm gần × các cặp độ đo-chuẩn hóa `KNN_SCALINGS`) và LogReg (C ∈ {0.01, 0.1, 1, 10, 100}). 35 đến 45 cấu hình mỗi đặc trưng.
- **Lệnh.** `python -m src.experiments.thaiduy.color_grid` (mã luoi_chinh_mau, ghi `results/luoi_chinh/records/mau.json`); `python -m src.experiments.thaiduy.edge_grid` (mã luoi_chinh_canh, ghi `results/luoi_chinh/records/canh.json`). Bảng dựng ở bước chung luoi_chinh (mục 6).
- **Kết quả.** `results/luoi_chinh/table_single.md`, `results/luoi_chinh/table_knn.md`, `results/luoi_chinh/table_knn_scale.md`, `results/luoi_chinh/table_factors.md`.
- **Kết luận.** **[đo]**
  - k=1 tốt nhất trên 11/11 đặc trưng đơn (`results/luoi_chinh/table_knn.md`). So từng cặp cấu hình chỉ khác k: k=3 kém k=1 ở 89.8% số cặp, k=9 kém ở 97.5% (`results/luoi_chinh/table_factors.md`).
  - Manhattan hơn Euclidean (cùng z-score) ở 92.1% trong 710 cặp, trung bình +0.0230. Ưu tiên điểm gần hơn bình chọn số đông ở 78.1%, bằng ở 20.4% (k=1 cho hai cách như nhau), kém ở 1.5% trong 785 cặp, trung bình +0.0022. Vector đơn vị kém z-score ở 85.5% trong 110 cặp. Hellinger hơn z-score + Euclidean ở 97.5% trong 40 cặp trên histogram (`results/luoi_chinh/table_factors.md`).
  - Họ màu: tốt nhất Hist HSV + LogReg C=0.1, 0.9913 ± 0.0051. Đây là cấu hình chọn ở lưới chính cho `trad_color`; sau đó lưới màu chủ đạo và CCV thay bằng CCV.
  - Họ cạnh: Roberts + KNN k=1, Manhattan đạt 0.9550 ± 0.0147, so với Prewitt 0.9527, Sobel 0.9524, Laplacian 0.9406 (`results/luoi_chinh/table_single.md`). Chênh với Prewitt và Sobel nhỏ hơn ĐLC; giữ Roberts vì CV cao nhất. Đây là `trad_edge` (với k=1, hai cách bình chọn cho cùng kết quả; `selected.json` ghi bản ưu tiên điểm gần).

### Phương pháp phân đoạn

- **Câu hỏi.** Cách nào tách quả chuối khỏi nền tốt nhất, để dùng làm mask cho mô hình nhìn quả hay nhìn nền và lưới vùng ảnh?
- **Cấu hình.** Ngưỡng toàn cục (T=127), Otsu trên ảnh xám, ngưỡng thích nghi, k-means màu (k=2), Otsu trên khoảng cách màu tới màu nền ở viền ảnh, và phương án thứ sáu thêm hậu xử lý hình thái (đóng/mở, giữ vùng liên thông lớn nhất, lấp lỗ). Code: `src/core/segmentation.py`; tham số `SEGMENT` trong `src/params.py`. Phép mở/đóng nằm ngoài bài giảng (mask thô còn vài mảnh và lỗ).
- **Lệnh.** `python -m src.experiments.thaiduy.segment --only tach_nen`.
- **Kết quả.** `results/tach_nen/table.md` (400 ảnh, 100 ảnh mỗi lớp), hình `results/figures/tach_nen_segmentation.png`.
- **Kết luận.** Otsu trên khoảng cách màu tới nền có ít mảnh rời nhất (trung vị 1) và ít lỗ thủng nhất (0.010) trong các phương pháp chưa hậu xử lý; ngưỡng toàn cục và ngưỡng thích nghi thủng nhiều (0.085 và 0.282). Thêm hậu xử lý thì còn 1 mảnh, không lỗ. Chọn cách này làm mask (`banana_mask`). Dữ liệu không có nhãn mask, nên cột IoU chỉ đo mức giống nhau giữa các phương pháp, không phải độ chính xác. **[đo]** `results/tach_nen/table.md`.

### Thiên lệch nền với đặc trưng thủ công

- **Câu hỏi.** Mô hình dựa vào quả chuối hay vào nền ảnh?
- **Cấu hình.** Toàn ảnh; chỉ vùng chuối (nền tô màu trung vị); chỉ 4 góc ảnh 64 × 64 (không cần mask). Cấu hình: Hist HSV (8,8,8) + LogReg C=0.1 (cấu hình màu chọn ở lưới chính, đặt cố định trong code), HOG + LogReg C=0.1, Hist H-S + HOG + LogReg C=100.
- **Lệnh.** `python -m src.experiments.thaiduy.segment --only thien_lech_nen`.
- **Kết quả.** `results/thien_lech_nen/table.md`, `results/thien_lech_nen/table_corners.md`.
- **Kết luận.** **[đo]**
  - Toàn ảnh: ghép 0.9964 ± 0.0031, Hist HSV 0.9913 ± 0.0051, HOG 0.9861 ± 0.0069. Chỉ vùng chuối: ghép 0.9584 ± 0.0054, Hist HSV 0.9639 ± 0.0102, HOG 0.8844 ± 0.0090 (`results/thien_lech_nen/table.md`).
  - Chỉ 4 góc ảnh (2.5% điểm ảnh ở góc thuộc vùng chuối): HOG + LogReg 0.9679 ± 0.0084, Hist HSV 0.9395 ± 0.0086 (`results/thien_lech_nen/table_corners.md`).
  - Kết luận: mô hình dựa nhiều vào nền và bối cảnh chụp. Macro-F1 gần 1.0 là độ chính xác trên bộ dữ liệu này, không phải khả năng nhận diện giống chuối nói chung. Ghi là hạn chế chính.

### Lưới vùng ảnh đưa vào rút đặc trưng

- **Câu hỏi.** Làm phẳng nền hoặc cắt theo quả có giúp không?
- **Cấu hình.** Ba mức: nền phẳng; cắt theo khung bao của mask so các cách tách nền (lề 12% mỗi phía, `VUNG_ANH_CROP_MARGIN`); cả hai. Mức toàn ảnh lấy từ lưới chính. Mỗi mức × 11 đặc trưng đơn + 6 cặp màu + HOG × lưới bộ phân lớp của lưới chính. Cấu hình tốt nhất theo CV của mỗi mức được chấm thêm trên test gốc.
- **Lệnh.** `python -m src.experiments.thaiduy.grid --only luoi_vung_anh` (hoặc `python -m src.run luoi_vung_anh`).
- **Kết quả.** `results/luoi_vung_anh/table.md`, `results/luoi_vung_anh/table_features.md`, `results/luoi_vung_anh/table_rule.md`.
- **Kết luận.** Toàn ảnh: CV 0.9964 ± 0.0031, test 1.0000. Nền phẳng: CV 0.9928 ± 0.0029, test 0.9906. Cắt theo khung bao, giữ nền: CV 0.9904 ± 0.0052. Nền phẳng + cắt: CV 0.9945 ± 0.0016. Theo quy tắc 1 ĐLC, giữ cấu hình toàn ảnh (mọi mức đều có CV thấp hơn). **[đo]** `results/luoi_vung_anh/table.md`, `results/luoi_vung_anh/table_rule.md`.

### Lưới số bin histogram × bộ phân lớp

- **Câu hỏi.** Với lưới bộ phân lớp đầy đủ, số bin khác có tốt hơn (8,8,8) không?
- **Cấu hình.** Hist RGB 16/32/64 bin, Hist HSV 4/8/16 bin, Hist H-S 4/8/16 bin mỗi kênh (`COLOR_BINS_GRID`) × lưới chính. Ba mức đã có ở lưới chính không chạy lại.
- **Lệnh.** `python -m src.experiments.thaiduy.grid --only luoi_so_bin`.
- **Kết quả.** `results/luoi_so_bin/table.md`, `results/luoi_so_bin/table_rule.md`.
- **Kết luận.** Tốt nhất: Hist HSV 16×16×16 + LogReg C=0.1, 0.9927 ± 0.0034, hơn cấu hình đã chốt (0.9913 ± 0.0051) +0.0013, nhỏ hơn một ĐLC. Giữ (8,8,8). **[đo]** `results/luoi_so_bin/table_rule.md`.

### Lưới màu chủ đạo và CCV

- **Câu hỏi.** Màu chủ đạo và CCV ở tham số mặc định có bị đánh giá thấp không?
- **Cấu hình.** Số màu chủ đạo k ∈ {2, 3, 4, 5, 8}; CCV với mức lượng tử {2, 4, 8} mỗi kênh × ngưỡng liên kết {0.5%, 1%, 2%} (`DOMINANT_GRID`, `CCV_GRID`). Mỗi đặc trưng dùng riêng và ghép với HOG, với lưới bộ phân lớp của lưới chính. Cấu hình thắng theo quy tắc được ghi vào `results/select_traditional/selected.json`.
- **Lệnh.** `python -m src.experiments.thaiduy.grid --only luoi_ccv`, sau đó `python -m src.experiments.quocduy.select --tables` để dựng lại `results/select_traditional/table_selected.md`.
- **Kết quả.** `results/luoi_ccv/table.md`, `results/luoi_ccv/table_rule.md`.
- **Kết luận.** CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 đạt 0.9967 ± 0.0020, so với cấu hình chọn ở lưới chính cho `trad_color` (Hist HSV + LogReg C=0.1, 0.9913 ± 0.0051): chênh +0.0054, lớn hơn ĐLC 0.0051. Quyết định: thay `trad_color` bằng CCV. Đây là quyết định sát ngưỡng (xem mục 1). Với `trad_fusion`, CCV + HOG đạt 0.9938 ± 0.0028, kém cấu hình đã chốt: giữ. **[đo]** `results/luoi_ccv/table_rule.md`.

---

## 4. Phần của Hoàng Quốc Duy (HOG, Logistic Regression, ghép, đánh giá và chọn mô hình)

Chạy cả phần: `python -m src.run --who quocduy` (các thí nghiệm HOG và ghép, thoi_gian_phan_lop (ghi cả logreg_so_knn), `select_traditional`, luoi_chinh_hog_ghep, lech_lop). Lưới bổ sung: `python -m src.run --who quocduy --new` (luoi_c_mo_rong, luoi_ghep_ba, luoi_hog). luoi_c_mo_rong đọc `results/luoi_chinh/records/mau.json`, `results/luoi_chinh/records/canh.json` của Thái Duy; lech_lop đọc run CNN của Khoa. Không chạy `--who quocduy` sau luoi_ccv: bước `select_traditional` ghi đè `trad_color` trong `selected.json` về Hist HSV.

### Các thí nghiệm HOG và ghép đặc trưng

- **Cấu hình chung.** HOG theo bài giảng (`src/features/hog.py`): ảnh xám 64×128, cell 8×8, block 2×2 cell, 9 bin, chia phiếu cho hai bin gần nhất, chuẩn hóa block L2, 3780 chiều (`HOG` trong `src/params.py`). Có tùy chọn bỏ chuẩn hóa block, phiếu cứng, ảnh màu. KNN k=5 và LogReg mặc định, 5-fold CV.
- **Lệnh.** `python -m src.experiments.quocduy.shape` hoặc `python -m src.experiments.quocduy.shape --only hog_tham_so`; tương đương `python -m src.run hog_do_sang hog_tham_so hog_che_khuat ghep_mau_hog`.
- **Kết quả.** `results/hog_do_sang/table.md`, `results/hog_do_sang/table_feature_change.md`, `results/hog_do_sang/table_saturation.md`, `results/hog_tham_so/table.md`, `results/hog_tham_so/table_variants.md`, `results/hog_che_khuat/table.md`, `results/hog_che_khuat/table_hist_scaling.md`, `results/ghep_mau_hog/table.md`; hình `results/figures/hog_do_sang_hog_brightness.png`, `results/figures/hog_tham_so_hog_params.png`, `results/figures/hog_che_khuat_occlusion.png`, `results/figures/ghep_mau_hog_fusion.png`.

**HOG và độ sáng: chuẩn hóa block có làm HOG bền với độ sáng không?** V×0.6: HOG có chuẩn hóa sụt +0.009 (KNN) và +0.004 (LogReg); bỏ chuẩn hóa sụt +0.394 và +0.079. V×1.4: có chuẩn hóa sụt +0.163 và +0.215; bỏ chuẩn hóa chỉ -0.032 và +0.057. Khớp khi làm tối, trái dự đoán khi làm sáng. Giải thích: V×1.4 làm 68.7% điểm ảnh bão hòa (ảnh gốc 0.5%) và 14.1% số cell mất gradient (ảnh gốc 0.2%); đây không còn là phép nhân tuyến tính mà chuẩn hóa block khử được. **[đo]** `results/hog_do_sang/table.md`, `results/hog_do_sang/table_saturation.md`, `results/hog_do_sang/table_feature_change.md`.

**Tham số HOG.** Với LogReg, phần lớn cấu hình nằm trong một ĐLC của nhau (64×128, cell 8, 9 bin: 0.9853 ± 0.0042; 128×128, cell 8, 9 bin: 0.9861 ± 0.0040). Cell 16×16 trên ảnh 64×128 kém rõ (0.9588 đến 0.9598). Phiếu cứng: LogReg ngang (0.9855 ± 0.0042), KNN kém (0.9280 ± 0.0085 so với 0.9462 ± 0.0074). Ảnh màu: 0.9817 ± 0.0053. Kết luận: giữ cấu hình của bài giảng; chỉ tỉ lệ cell so với kích thước ảnh có tác dụng đo được. Lưới tham số HOG kiểm lại với lưới bộ phân lớp đầy đủ. **[đo]** `results/hog_tham_so/table.md`, `results/hog_tham_so/table_variants.md`.

**Che 25% diện tích ảnh.** Với z-score, Hist RGB rơi về 0.0853 ± 0.0004 và Hist HSV + KNN về 0.0773 ± 0.0026; HOG còn 0.7837 ± 0.0295 (KNN) và 0.7936 ± 0.0274 (LogReg). Khi bỏ z-score hoặc dùng Hellinger, Hist HSV + KNN chỉ sụt +0.032 và +0.012 (0.9638 ± 0.0135 sau khi che). Kết luận: histogram sụt mạnh chủ yếu do bước z-score (bin màu đen gần như luôn bằng 0 trên ảnh huấn luyện), không phải do tính toàn cục. **[đo]** `results/hog_che_khuat/table.md`, `results/hog_che_khuat/table_hist_scaling.md`.

**Cách ghép màu và HOG.** Chuẩn hóa từng phần (z-score từng chiều rồi chia mỗi phần cho căn bậc hai số chiều của phần đó) giúp KNN rõ: Hist H-S + HOG từ 0.9476 ± 0.0093 (z-score chung) lên 0.9772 ± 0.0050; Hist HSV + moment + HOG từ 0.9452 ± 0.0079 lên 0.9854 ± 0.0090. Với LogReg hai cách gần ngang (Hist H-S + HOG: 0.9890 ± 0.0029 so với 0.9921 ± 0.0031). Kết luận: dùng chuẩn hóa từng phần cho ghép; lưới chính so hai cách ở siêu tham số tốt nhất. **[đo]** `results/ghep_mau_hog/table.md`.

### Thời gian phân lớp và Logistic Regression so với KNN

- **Câu hỏi.** KNN và LogReg tốn thời gian ở đâu (huấn luyện hay dự đoán)? Biên tuyến tính có yếu ở đặc trưng ít chiều không?
- **Lệnh.** `python -m src.experiments.quocduy.linear` (hoặc `python -m src.run thoi_gian_phan_lop`; thoi_gian_phan_lop ghi cả logreg_so_knn).
- **Kết quả.** `results/thoi_gian_phan_lop/table.md`, `results/logreg_so_knn/table.md`; hình `results/figures/thoi_gian_phan_lop_time.png`, `results/figures/logreg_so_knn_linear_vs_knn.png`.
- **Kết luận.** Thời gian với HOG: KNN huấn luyện 82.4 ms, dự đoán 0.2764 ms/ảnh; LogReg huấn luyện 523.9 ms, dự đoán 0.0151 ms/ảnh. LogReg trừ KNN: moment (9 chiều) -0.064, Hist HSV (512 chiều) +0.027, HOG (3780 chiều) +0.039. Kết luận: KNN không tốn huấn luyện nhưng dự đoán chậm; biên tuyến tính yếu ở 9 chiều. Bộ phân lớp phải chọn riêng cho từng đặc trưng. **[đo]** `results/thoi_gian_phan_lop/table.md`, `results/logreg_so_knn/table.md`.

### Chốt cấu hình truyền thống (`select_traditional`)

- **Câu hỏi.** Mỗi họ đặc trưng (màu, cạnh, HOG, ghép) dùng cấu hình nào?
- **Cấu hình.** Quét KNN (k ∈ {1, 3, 5}, Euclidean/Manhattan/Hellinger, bình chọn ưu tiên điểm gần) và C của LogReg trên các đặc trưng ứng viên, 5-fold CV. Mỗi họ lấy cấu hình CV cao nhất.
- **Lệnh.** `python -m src.experiments.quocduy.select`; chỉ dựng lại bảng từ `selected.json`: `python -m src.experiments.quocduy.select --tables`.
- **Kết quả.** `results/select_traditional/selected.json`, `results/select_traditional/table.md`, `results/select_traditional/table_selected.md`, `results/select_traditional/trad_*/`.
- **Bốn cấu hình đang chốt** (`results/select_traditional/table_selected.md`) **[đo]**:

| Vai trò | Cấu hình | Macro-F1 (5-fold) |
|---|---|---|
| `trad_color` | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 (lưới màu chủ đạo và CCV thay Hist HSV + LogReg C=0.1) | 0.9967 ± 0.0020 |
| `trad_edge` | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 |
| `trad_hog` | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 |
| `trad_fusion` | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 |

- Bước này chạy trên Windows CPU ngày 08/12 (mục 1).

### Lưới chính họ HOG và ghép

- **Câu hỏi.** Ghép màu với HOG hay với vector cạnh? Cách ghép nào, bộ phân lớp nào?
- **Cấu hình.** HOG × lưới bộ phân lớp; 6 đặc trưng màu × 5 đặc trưng hình dạng (4 vector cạnh, HOG) = 30 cặp, mỗi cặp 50 cấu hình (2 cách ghép × KNN và LogReg). Toàn lưới chính có 1925 cấu hình trên 41 bộ đặc trưng.
- **Lệnh.** `python -m src.experiments.quocduy.grid --only luoi_chinh_hog_ghep` (ghi `results/luoi_chinh/records/hog.json`, `results/luoi_chinh/records/ghep.json`).
- **Kết quả.** `results/luoi_chinh/table_top.md`, `results/luoi_chinh/table_top_features.md`, `results/luoi_chinh/table_fusion.md`, `results/luoi_chinh/table_fusion_hog.md`, `results/luoi_chinh/table_fusion_best.md`, `results/luoi_chinh/table_fusion_by_c.md`, `results/luoi_chinh/table_clf.md`, `results/luoi_chinh/table_matrix.md`; hình `results/figures/luoi_chinh_fusion_matrix.png`.
- **Kết luận.** **[đo]**
  - Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần đứng hạng 1/1925 (0.9964 ± 0.0031); 9 cấu hình nằm trong một ĐLC của nó, không cấu hình nào hơn (`results/luoi_chinh/table_top.md`).
  - Ghép với HOG cao hơn màu riêng ở cả 6 đặc trưng màu (ví dụ Hist HSV 0.9913 → 0.9962). Ghép với vector cạnh luôn thấp hơn ghép với HOG; Hist HSV ghép với cạnh còn thấp hơn Hist HSV riêng (0.9883 đến 0.9899) (`results/luoi_chinh/table_fusion.md`, `results/luoi_chinh/table_fusion_hog.md`).
  - Khi mỗi cách ghép dùng siêu tham số tốt nhất của nó, chuẩn hóa từng phần tốt hơn ở 26/30 cặp với cả KNN và LogReg (`results/luoi_chinh/table_fusion_best.md`). So cùng C thì kết luận đổi dấu theo C (LogReg C=0.01: -0.2597; C=100: +0.0121), vì chuẩn hóa từng phần làm đặc trưng nhỏ đi nên cần C lớn hơn. Vì vậy so hai cách ở siêu tham số tốt nhất của từng cách (`results/luoi_chinh/table_fusion_by_c.md`).
  - KNN cho macro-F1 cao nhất ở 20/41 bộ đặc trưng, LogReg ở 21/41 (`results/luoi_chinh/table_clf.md`). Với Hist H-S + HOG, LogReg 0.9964 so với KNN 0.9898 (`results/luoi_chinh/table_top_features.md`): cấu hình ghép dùng LogReg.

### Các lưới bổ sung của phần 2

- **Lệnh.** `python -m src.experiments.quocduy.grid_extra --only luoi_c_mo_rong luoi_ghep_ba luoi_hog` (xem trước số cấu hình: thêm `--dry-run`).
- **Kết quả.** `results/luoi_c_mo_rong/table.md`, `results/luoi_c_mo_rong/table_sets.md`, `results/luoi_c_mo_rong/table_selected.md`, `results/luoi_c_mo_rong/table_rule.md`, `results/luoi_ghep_ba/table.md`, `results/luoi_ghep_ba/table_rule.md`, `results/luoi_hog/table.md`, `results/luoi_hog/table_rule.md`.

**Lưới C mở rộng: C của LogReg có cần vượt biên 100 của lưới chính không?** Thêm C ∈ {1000, 10000} trên 41 bộ đặc trưng (142 cấu hình). Với ghép chuẩn hóa từng phần, 23/30 bộ có C tốt nhất ở biên trên của lưới chính; thêm mức mới chỉ tăng nhiều nhất +0.0026. `trad_fusion` với C=10000 đạt 0.9951 ± 0.0028, kém C=100 (0.9964 ± 0.0031). Mọi cấu hình đã chốt được giữ. Dòng `trad_color` của bảng quy tắc so với Hist HSV, là cấu hình đang chốt lúc chạy lưới C mở rộng (trước lưới màu chủ đạo và CCV). **[đo]** `results/luoi_c_mo_rong/table.md`, `results/luoi_c_mo_rong/table_selected.md`, `results/luoi_c_mo_rong/table_rule.md`.

**Lưới ghép ba phần: ghép màu + cạnh + HOG có hơn không?** 24 bộ ba phần và 4 bộ cạnh + HOG, mỗi bộ dùng lưới ghép của lưới chính và C mở rộng (1512 cấu hình; số cấu hình của các lưới bổ sung của phần 2 theo docstring `src/experiments/quocduy/grid_extra.py`). Tốt nhất: Hist HSV + Cạnh Laplacian + HOG + LogReg C=100, 0.9963 ± 0.0023, kém cấu hình đã chốt -0.0002. Giữ. **[đo]** `results/luoi_ghep_ba/table_rule.md`.

**Lưới tham số HOG với lưới bộ phân lớp đầy đủ.** 12 biến thể HOG × lưới đặc trưng đơn (495 cấu hình). Tốt nhất: HOG 128×128, cell 8, 12 bin + LogReg C=0.01, 0.9871 ± 0.0045, hơn `trad_hog` +0.0009, nhỏ hơn ĐLC 0.0069. Giữ HOG 64×128 của bài giảng. **[đo]** `results/luoi_hog/table_rule.md`.

### Accuracy so với macro-F1

- **Câu hỏi.** Accuracy có che khuất lớp kém khi dữ liệu lệch lớp không?
- **Cấu hình.** Các mô hình học trên dữ liệu gốc (lệch lớp), cả mô hình yếu (KNN k=31, moment màu, cạnh) và bộ "luôn đoán lớp đông nhất". Truyền thống chấm out-of-fold 5-fold; CNN đọc kết quả val trong `results/cnn/`. Dòng `a_lenet_frac25` dùng run cơ sở (64×64, Adam lr 1e-3, lô 32).
- **Lệnh.** `python -m src.experiments.quocduy.imbalance` (hoặc `python -m src.run lech_lop`).
- **Kết quả.** `results/lech_lop/table.md`, hình `results/figures/lech_lop_accuracy_vs_macro_f1.png`.
- **Kết luận.** Luôn đoán Champa Kola: accuracy 0.402, macro-F1 0.143. HOG + KNN k=31: accuracy 0.884, macro-F1 0.871, recall Sagor chỉ 0.552. Ở mô hình mạnh hai chỉ số gần bằng nhau (ghép: 0.997 và 0.996). Kết luận: dùng macro-F1 làm chỉ số chính và báo cáo kèm recall thấp nhất. Các mô hình tốt nhất có accuracy trên 0.99 nên phải thêm mô hình yếu mới thấy hiện tượng. **[đo]** `results/lech_lop/table.md`.

---

## 5. Phần của Nguyễn Anh Khoa (CNN)

Chạy cả phần: `python -m src.run --who khoa` (huấn luyện lưới cơ sở và các run 25%, 50% dữ liệu, rồi cnn_so_tham_so, cnn_luong_du_lieu, so_embedding, do_ben_val, thien_lech_nen_cnn). Lưới bổ sung: `python -m src.run --who khoa --new` (luoi_embedding, luoi_lenet_anh_lr, luoi_vgg16_lr, luoi_lenet_toi_uu, luoi_vgg16_toi_uu; luoi_lenet_toi_uu cần luoi_lenet_anh_lr, luoi_vgg16_toi_uu cần luoi_vgg16_lr).

- **Kiến trúc** (`src/models/cnn/models.py`). `a_lenet`: kiểu LeNet-5, học từ đầu: Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4); lớp Rescaling(1/255) nằm trong mô hình. `a_vgg16`: phần tích chập VGG16 ImageNet đóng băng (ảnh 224, trừ trung bình ImageNet) + đầu Flatten → Dense(1024) → Dense(256) → Softmax(4). Đầu ra thân đóng băng được tính trước một lần và cache trong `data/cache/`.
- **Huấn luyện** (`src/models/cnn/train.py`). Cross-entropy, Adam hoặc SGD momentum 0.9, dừng sớm theo macro-F1 val, giữ trọng số tốt nhất, checkpoint mỗi epoch. Mặc định (`CNN_TRAIN` trong `src/params.py`): `a_lenet` lr 1e-3, tối đa 60 epoch, patience 10; `a_vgg16` lr 1e-4, tối đa 40 epoch, patience 8; lô 32. Ví dụ: `python -m src.models.cnn.train --model a_lenet --size 128 --tag s128 --resume`.
- **Kết quả mỗi run.** `results/cnn/<run>/` (metrics, history, đường cong). Bảng mọi run: `results/cnn/table_runs.md` (bước chung). Trọng số: `checkpoints/<run>/best.keras` (với `a_vgg16` chỉ commit `best.keras` của run được chọn, seed 42, vì mỗi file khoảng 99 MiB; các run khác chỉ có `state.json`).

### Lưới ảnh vào và learning rate của LeNet

- **Câu hỏi.** `a_lenet` nên dùng ảnh vào cỡ nào và lr nào?
- **Cấu hình.** Ảnh vào {32, 64, 128} × lr {1e-2, 1e-3, 1e-4}, Adam, lô 32: 9 ô × 3 seed.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only luoi_lenet_anh_lr`.
- **Kết quả.** `results/luoi_lenet_anh_lr/table_a_lenet.md`, `results/luoi_lenet_anh_lr/metrics.json`.
- **Kết luận.** Chọn `a_lenet_s128` (128×128, lr 1e-3): val 0.9633 ± 0.0035. Hai ô lr 1e-3 còn lại gần ngang (32×32: 0.9627 ± 0.0074; 64×64: 0.9625 ± 0.0038). lr 1e-2 không ổn định: nhiều seed dừng ở macro-F1 0.1440, tức đoán toàn lớp đông nhất. Test (chỉ báo cáo): seed 42 0.9802; 3 seed 0.9712 ± 0.0064. **[đo]** `results/luoi_lenet_anh_lr/table_a_lenet.md`.

### Lưới learning rate của VGG16 (thân đóng băng)

- **Cấu hình.** lr {1e-2, 1e-3, 1e-4, 1e-5}, Adam, lô 32: 4 ô × 3 seed.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only luoi_vgg16_lr`.
- **Kết quả.** `results/luoi_vgg16_lr/table_a_vgg16.md`, `results/luoi_vgg16_lr/metrics.json`.
- **Kết luận.** Chọn `a_vgg16_lr1e-3`: val 0.9899 ± 0.0024. lr 1e-4 nằm trong một ĐLC (0.9883 ± 0.0037); lr 1e-5 kém rõ (0.9523 ± 0.0078). Test (chỉ báo cáo): seed 42 0.9868; 3 seed 0.9867 ± 0.0024. **[đo]** `results/luoi_vgg16_lr/table_a_vgg16.md`.

### Lưới bộ tối ưu và lô của LeNet

- **Cấu hình.** Quanh ô chọn ở lưới ảnh vào và learning rate của LeNet: Adam ở lr của ô đó, và SGD momentum 0.9 ở lr ×10, ×1, ×0.1 (1e-2, 1e-3, 1e-4) × lô {16, 32, 64}: 12 ô × 3 seed (`OPT_GRID`, `BATCH_GRID`). Lưới duyệt ngày 07/12, chạy xong 04:35 ngày 08/12. Lưới này và lưới cùng loại của VGG16 được đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only luoi_lenet_toi_uu`.
- **Kết quả.** `results/luoi_lenet_toi_uu/table_a_lenet.md`, `results/luoi_lenet_toi_uu/metrics.json`.
- **Kết luận.** Chọn `a_lenet_s128_sgd1e-3_b16` (SGD lr 1e-3, lô 16): val 0.9689 ± 0.0027, cao hơn ô lưới ảnh vào và learning rate của LeNet (0.9633 ± 0.0035). Nhưng test của ô này là 0.9583 (seed 42) và 0.9583 ± 0.0005 (3 seed), thấp hơn ô lưới ảnh vào và learning rate của LeNet (0.9712 ± 0.0064, `results/luoi_lenet_anh_lr/table_a_lenet.md`). Đây là ví dụ thật của việc chọn theo val không bảo đảm test; không coi là cải thiện. Theo quy tắc, ô này là biến thể `a_lenet` dùng cho đánh giá cuối. Ô SGD lr 1e-4, lô 64 không ổn định (seed 43 dừng ở 0.1440). **[đo]** `results/luoi_lenet_toi_uu/table_a_lenet.md`.

### Lưới bộ tối ưu và lô của VGG16

- **Cấu hình.** Như lưới bộ tối ưu và lô của LeNet, quanh ô chọn ở lưới learning rate của VGG16 (lr 1e-3): 12 ô × 3 seed. Cùng ngày chạy với lưới bộ tối ưu và lô của LeNet.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only luoi_vgg16_toi_uu`.
- **Kết quả.** `results/luoi_vgg16_toi_uu/table_a_vgg16.md`, `results/luoi_vgg16_toi_uu/metrics.json`.
- **Kết luận.** Chọn `a_vgg16_lr1e-3_adam1e-3_b16` (Adam lr 1e-3, lô 16): val 0.9910 ± 0.0016, cao hơn ô lưới learning rate của VGG16 (0.9899 ± 0.0024) chưa tới một ĐLC; coi như ngang. Test: seed 42 0.9933; 3 seed 0.9879 ± 0.0038 (chỉ báo cáo). SGD lr 1e-2 không học được: val trung bình 0.0983 đến 0.1465, loss NaN ở lô 16. Nguyên nhân (đặc trưng VGG chưa chuẩn hóa) mới là giả thuyết. **[đo]** `results/luoi_vgg16_toi_uu/table_a_vgg16.md`; nguyên nhân: **[lập luận]**.

### Số tham số

- **Câu hỏi.** Số tham số tính tay theo công thức có khớp Keras không? Tham số tập trung ở đâu?
- **Lệnh.** `python -m src.experiments.khoa.cnn --only cnn_so_tham_so`.
- **Kết quả.** `results/cnn_so_tham_so/table.md`, `results/cnn_so_tham_so/table_totals.md`, hình `results/figures/cnn_so_tham_so_params.png`.
- **Kết luận.** Tính tay khớp `model.summary()` ở mọi lớp. `a_lenet` (ảnh vào 128) có 1628216 tham số, trong đó lớp fc1 chiếm 1614840. `a_vgg16` có 40669252 tham số, 25954564 được huấn luyện (phần đầu). **[đo]** `results/cnn_so_tham_so/table.md`, `results/cnn_so_tham_so/table_totals.md`.

### Lượng dữ liệu

- **Câu hỏi.** Học từ đầu có cần nhiều dữ liệu hơn transfer learning không?
- **Cấu hình.** Run cơ sở (`a_lenet` 64×64, lr 1e-3; `a_vgg16` lr 1e-4) học trên 25%, 50%, 100% tập train, chấm val.
- **Lệnh.** `python -m src.experiments.khoa.cnn --only cnn_luong_du_lieu` (sau khi huấn luyện các run `*_frac25`, `*_frac50`).
- **Kết quả.** `results/cnn_luong_du_lieu/table.md`, hình `results/figures/cnn_luong_du_lieu_learning_curve.png`.
- **Kết luận.** `a_lenet`: 0.923 → 0.955 → 0.968 (tăng +0.045). `a_vgg16`: 0.970 → 0.967 → 0.988 (tăng +0.017). Mô hình học từ đầu phụ thuộc lượng dữ liệu nhiều hơn. **[đo]** `results/cnn_luong_du_lieu/table.md`.

### Đặc trưng thủ công so với embedding của CNN

- **Cấu hình.** Học trên train, chấm val, với KNN k=5 và LogReg. Phần thủ công dùng Hist HSV (không phải CCV), HOG, Hist H-S + HOG.
- **Lệnh.** `python -m src.experiments.khoa.cnn --only so_embedding`.
- **Kết quả.** `results/so_embedding/table.md`, hình `results/figures/so_embedding_embedding.png`.
- **Kết luận.** Embedding VGG16 ImageNet (trung bình 7×7, chưa học trên chuối) + LogReg: 0.986, không hơn Hist HSV + LogReg (0.997) hay ghép (0.998). Embedding Dense(256) của `a_vgg16` + KNN: 0.990. Trên bộ dữ liệu này, embedding chưa học trên chuối không hơn đặc trưng thủ công. **[đo]** `results/so_embedding/table.md`.

### Độ bền của CNN và mô hình truyền thống

- **Cấu hình.** Mô hình học trên ảnh sạch, chấm val sau 12 phép biến đổi.
- **Lệnh.** `python -m src.experiments.khoa.cnn --only do_ben_val`.
- **Kết quả.** `results/do_ben_val/table.md`, hình `results/figures/do_ben_val_robustness.png`.
- **Kết luận.** CNN bền với nhiễu (σ=20: `a_lenet` 0.967, `a_vgg16` 0.955; ghép H-S + HOG chỉ 0.101). Khi che 25%, ghép giữ 0.918, `a_vgg16` 0.862, `a_lenet` 0.407. Xáo trộn 4×4 làm `a_vgg16` còn 0.128, vì Flatten gắn mỗi trọng số với một vị trí cố định. Không mô hình nào bền với mọi phép. **[đo]** `results/do_ben_val/table.md`; giải thích về Flatten: **[lập luận]**.

### Lưới embedding VGG16 ImageNet

- **Câu hỏi.** Embedding ImageNet đóng băng, dùng như một đặc trưng, có thay được cấu hình ghép không?
- **Cấu hình.** VGG16 ImageNet, trung bình 7×7 (512 chiều) × lưới đặc trưng đơn của lưới chính (KNN 30, LogReg 5 cấu hình), 5-fold CV trên train+val. Test chỉ chấm cho cấu hình chọn theo CV.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only luoi_embedding`.
- **Kết quả.** `results/luoi_embedding/table.md`, `results/luoi_embedding/table_rule.md`.
- **Kết luận.** LogReg C=1 đạt 0.9928 ± 0.0012, kém `trad_fusion` (0.9964 ± 0.0031) -0.0036. Giữ. Test của cấu hình này 0.9965 (chỉ báo cáo). **[đo]** `results/luoi_embedding/table_rule.md`, `results/luoi_embedding/table.md`.

### CNN nhìn quả hay nhìn nền

- **Câu hỏi.** CNN dựa vào quả hay vào nền?
- **Cấu hình.** Hai CNN đã chốt, học trên ảnh đầy đủ, chấm 371 ảnh val trên toàn ảnh và trên ảnh chỉ còn vùng chuối (mask của phần phân đoạn).
- **Lệnh.** `python -m src.experiments.khoa.segment_cnn --only thien_lech_nen_cnn` (hoặc `python -m src.run thien_lech_nen_cnn`).
- **Kết quả.** `results/thien_lech_nen/table_cnn.md`.
- **Kết luận.** `a_vgg16`: toàn ảnh 0.9933, chỉ chuối 0.9254. `a_lenet`: toàn ảnh 0.9695, chỉ chuối 0.9340. Bỏ nền thì cả hai đều giảm, nên một phần kết quả dựa vào nền. **[đo]** `results/thien_lech_nen/cnn_metrics.json`.

### Grad-CAM trong demo

- Grad-CAM vẽ bản đồ nhiệt vùng ảnh ảnh hưởng nhiều tới điểm của lớp dự đoán; chỉ để giải thích, xem ở tab 3 của demo (`a_lenet`).
- **Code.** `app/core.py` (`Model.gradcam`: trọng số mỗi kênh là trung bình gradient của điểm lớp trước softmax, trên lớp tích chập cuối), `app/app.py`. Ảnh chụp demo: `results/figures/demo_gradcam.png`.

---

## 6. Phần chung

Chạy: `python -m src.run --who chung-truoc` (môi trường, chia dữ liệu, ro_ri_du_lieu) và `python -m src.run --who chung-sau` (bảng run CNN, gộp luoi_chinh, đánh giá cuối, hình lỗi, bộ kiểm tra khó, phien_ban_du_lieu, tổng hợp, mô hình demo, báo cáo, slide).

### Rò rỉ dữ liệu khi tăng cường ảnh trước lúc chia tập

- **Câu hỏi.** Tăng cường ảnh rồi mới chia tập thì kết quả bị thổi phồng bao nhiêu?
- **Cấu hình.** Chỉ dùng train+val (2100 ảnh), không chạm test. Mỗi ảnh gốc thêm 1 bản lật ngang và 1 bản xoay. Ba cách, lặp 5 lần chia 80/20: (a) tăng cường rồi chia; (b) chia rồi chỉ tăng cường phần huấn luyện, chấm trên ảnh gốc; (c) chia theo ảnh gốc rồi tăng cường cả hai phía. (a) và (c) có cùng thành phần tập chấm, nên (a) − (c) là phần thổi phồng do rò rỉ. Phần phụ: so StratifiedKFold với StratifiedGroupKFold giữ các ảnh gần trùng (pHash) trong cùng fold.
- **Lệnh.** `python -m src.experiments.chung.data_leakage` (hoặc `python -m src.run ro_ri_du_lieu`).
- **Kết quả.** `results/ro_ri_du_lieu/table.md`, `results/ro_ri_du_lieu/table_near_duplicates.md`, `results/ro_ri_du_lieu/metrics.json`, hình `results/figures/ro_ri_du_lieu_leakage.png`.
- **Kết luận.** **[đo]**
  - Hist HSV: accuracy (a) 0.9992 ± 0.0009 (KNN k=1) và 0.9987 ± 0.0006 (LogReg); thổi phồng (a) − (c) +0.021 và +0.009, lớn hơn ĐLC. Histogram gần như không đổi khi lật/xoay, nên bản tăng cường của ảnh chấm nằm trong phần huấn luyện là "đáp án có sẵn".
  - HOG: (a) − (c) chỉ +0.005 (KNN) và +0.000 (LogReg), chưa phân biệt được với 0, vì bản lật/xoay cho vector HOG khác hẳn. Rò rỉ chỉ gây hại khi đặc trưng bất biến với phép tăng cường. Vector cạnh: +0.034.
  - Phần phụ: chênh macro-F1 giữa hai cách chia nằm trong khoảng -0.007 đến +0.002, nhỏ hơn ĐLC giữa các fold (`results/ro_ri_du_lieu/table_near_duplicates.md`). Giữ cách chia stratified ngẫu nhiên.
  - Quyết định: không dùng bản Augmented; chia trên ảnh gốc trước.

### Version 1 hay Version 2 của bộ dữ liệu

- **Câu hỏi.** Thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện có giúp không?
- **Cấu hình.** Tải ảnh gốc Version 1, tìm ảnh chỉ có ở một phiên bản, kiểm gần trùng bằng pHash, thêm vào phần huấn luyện của 4 cấu hình đã chốt. Tập đánh giá giữ nguyên.
- **Lệnh.** `python -m src.experiments.chung.data_versions` (hoặc `python -m src.run phien_ban_du_lieu`).
- **Kết quả.** `results/phien_ban_du_lieu/table.md`, `results/phien_ban_du_lieu/table_versions.md`.
- **Kết luận.** Version 1 có 2512 ảnh, nhiều hơn Version 2 (2471) đúng 41 ảnh Champa Kola, không ảnh nào gần trùng (Hamming ≤ 2) với ảnh Version 2. Thêm 41 ảnh làm CV đổi -0.0019 đến -0.0000; test không tốt lên (`trad_fusion` từ 1.0000 xuống 0.9976). Giữ Version 2. **[đo]** `results/phien_ban_du_lieu/table_versions.md`, `results/phien_ban_du_lieu/table.md`.

### Lưới chính gộp và bảng mọi run CNN

- **Lệnh.** `python -m src.experiments.chung.grid --only luoi_chinh` (nối `results/luoi_chinh/records/` thành `results/luoi_chinh/metrics.json` rồi dựng bảng; thêm `--tables` để chỉ dựng lại bảng); `python -m src.experiments.chung.grid --only RUNS` (mã `cnn`, ghi `results/cnn/table_runs.md`).
- **Kết quả.** Bảng lưới chính ở mục 3 và mục 4; `results/luoi_chinh/summary.json`; `results/cnn/table_runs.md`, `results/cnn/summary_rows.json`. Lưới chính có 1925 cấu hình (`results/luoi_chinh/table_top.md`).

### Đánh giá cuối trên test (`final`)

- **Cấu hình.** 6 mô hình đã chốt: 4 cấu hình truyền thống (học lại trên train+val, 2100 ảnh) và 2 CNN (biến thể chọn ở lưới bộ tối ưu và lô của LeNet, lưới bộ tối ưu và lô của VGG16, seed 42, học trên train 1729 ảnh). Số ảnh học ghi ở tiêu đề `results/kiem_tra_kho/table.md`. Test (371 ảnh) chỉ dùng ở bước này và các bảng chỉ để báo cáo.
- **Lệnh.** `python -m src.experiments.chung.final_eval` (chỉ dựng lại bảng: `--tables`); phân tích lỗi `python -m src.experiments.chung.error_analysis`; hình lỗi `python -m src.experiments.chung.error_figs`.
- **Kết quả.** `results/final/table.md`, `results/final/summary.json`, `results/final/errors.csv`, `results/final/test_predictions.npz`, `results/final/test_probs.npz`, `results/final/table_error_pairs.md`, `results/final/table_hard_images.md`, `results/final/table_error_context.md`, `results/final/table_near_duplicates.md`; hình `results/figures/final_test_macro_f1.png`, `results/figures/final_errors_all.png`, `results/figures/errors_<mô hình>.png`.

| Mô hình | Macro-F1 test | Ảnh sai / 371 | Lúc chọn |
|---|---|---|---|
| `trad_color`: CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | 1 | 0.9967 ± 0.0020 (CV) |
| `trad_edge`: Cạnh Roberts + KNN k=1 | 0.9641 | 12 | 0.9550 ± 0.0147 (CV) |
| `trad_hog`: HOG 64×128 + LogReg C=0.1 | 0.9899 | 3 | 0.9861 ± 0.0069 (CV) |
| `trad_fusion`: Hist H-S + HOG + LogReg C=100 | 1.0000 | 0 | 0.9964 ± 0.0031 (CV) |
| `a_lenet` (`a_lenet_s128_sgd1e-3_b16`) | 0.9583 | 14 | 0.9689 ± 0.0027 (TB 3 seed val) |
| `a_vgg16` (`a_vgg16_lr1e-3_adam1e-3_b16`) | 0.9933 | 2 | 0.9910 ± 0.0016 (TB 3 seed val) |

- **Kết luận.** **[đo]** `results/final/table.md`
  - `trad_fusion` đúng 371/371; test chỉ 371 ảnh nên không có nghĩa là chắc chắn đúng 100%.
  - Một ảnh sai tương ứng 0.27% accuracy; các cấu hình tốt nhất cách nhau vài ảnh, nên không đọc quá mức các chênh lệch nhỏ.
  - Kết quả CNN là seed 42. Test 3 seed của `a_vgg16` là 0.9879 ± 0.0038, thấp hơn 0.9933 của seed 42 (`results/luoi_vgg16_toi_uu/table_a_vgg16.md`).
  - Cặp nhầm nhiều nhất cộng trên 6 mô hình: Sagor → Bangla (10 lượt), Sagor → Champa (8 lượt) (`results/final/table_error_pairs.md`). Ảnh `Sabri_Kola_5.jpg` bị 4/6 mô hình đoán sai (`results/final/table_hard_images.md`).
  - Ảnh test có ảnh gần trùng trong train+val (Hamming ≤ 2): 9 ảnh; `trad_fusion` đúng cả hai nhóm, `a_vgg16` accuracy 0.8889 ở nhóm có và 0.9972 ở nhóm không có. Không thấy ảnh gần trùng làm kết quả tốt lên (`results/final/table_near_duplicates.md`).
  - Hình lỗi của `trad_fusion` dùng ảnh sai out-of-fold trên train+val, vì mô hình không sai ảnh test nào (`src/experiments/chung/error_figs.py`).

### Bộ kiểm tra khó

- **Câu hỏi.** Ngoài ảnh test gốc, 6 mô hình đã chốt bền đến đâu?
- **Cấu hình.** Bộ kiểm tra khó (`src/core/stress.py`): 5 phiên bản biến đổi của tập test: V×0.6, V×1.4, nhiễu σ=10, xoay +30°, che 25%. CNN nạp trọng số từ `checkpoints/`, không huấn luyện lại.
- **Lệnh.** `python -m src.core.stress` (sinh bộ kiểm tra khó), `python -m src.experiments.chung.pipeline` (hoặc `python -m src.run kiem_tra_kho`; chỉ dựng lại bảng: `--tables`; bỏ qua cấu hình đã có: `SKIP_DONE=1 bash scripts/run_all.sh chung-sau`).
- **Kết quả.** `results/kiem_tra_kho/table.md`, `results/kiem_tra_kho/summary.json`, `results/kiem_tra_kho/<mô hình>/`; ảnh mẫu `results/figures/kiem_tra_kho_examples.png`.
- **Kết luận.** Nhiễu σ=10 làm `trad_fusion` còn 0.1716, trong khi `a_lenet` giữ 0.9546. Che 25%: `trad_fusion` 0.9587, `a_lenet` 0.3890. V×0.6: `trad_color` còn 0.1413, `trad_fusion` 0.9973. Mô hình đúng nhất trên ảnh gốc không phải mô hình bền nhất ở mọi phép; kết luận phải theo từng phép thử. **[đo]** `results/kiem_tra_kho/table.md`.

### Demo và các bước tổng hợp

- **Xuất mô hình demo.** `python -m src.experiments.chung.export_demo` ghi `models/a_lenet.keras` (biến thể chốt `a_lenet_s128_sgd1e-3_b16`), `models/trad_best.joblib` (`trad_fusion`, học trên train+val) và `models/models.json`. `a_vgg16` không xuất được vì file vượt giới hạn 50 MB.
- **Chạy demo.** `python app/app.py` (giao diện Gradio 7 tab: dự đoán, so sánh mô hình, Grad-CAM, thử độ bền, nhiều ảnh, đánh giá theo metric, kết quả thực nghiệm); `python app/app.py --image <ảnh> --model trad_best` cho một ảnh trên dòng lệnh. Ảnh chụp: `results/figures/demo_screenshot.png`, `results/figures/demo_metric.png`, `results/figures/demo_gradcam.png`. Demo ghi rõ mô hình chỉ đáng tin với ảnh một quả chuối trên nền trơn (kết luận của thí nghiệm mô hình nhìn quả hay nhìn nền).
- **Tổng hợp.** `python -m src.experiments.chung.summarize` ghi `results/summary.csv`, `results/summary.md` (chạy sau luoi_ccv và `select --tables`, theo `scripts/run_all.sh`). `python -m src.experiments.chung.hand_calc` sinh số cho các ví dụ tính tay trong báo cáo (`results/hand_calc/`).

---

## 7. Bảng quyết định

| Quyết định | Phương án thay thế | Bằng chứng | Nhãn |
|---|---|---|---|
| Dùng ảnh gốc Version 2, chia stratified 70/15/15 | Version 1; chia theo nhóm ảnh gần trùng | `results/phien_ban_du_lieu/table.md`; `results/ro_ri_du_lieu/table_near_duplicates.md` | [đo] |
| Không dùng bản Augmented; chia trên ảnh gốc trước | Tăng cường rồi chia | `results/ro_ri_du_lieu/table.md`: Hist HSV thổi phồng +0.021 (KNN), +0.009 (LogReg) | [đo] |
| macro-F1 là chỉ số chính | Accuracy | `results/lech_lop/table.md`: luôn đoán lớp đông nhất có accuracy 0.402, macro-F1 0.143 | [đo] |
| Chọn trên CV (truyền thống) / val (CNN), không chọn trên test | Chọn trên test | Chọn trên test thì điểm test không còn là đánh giá trên dữ liệu chưa thấy | [lập luận] |
| Đặc trưng màu bền độ sáng: Hist H-S (bỏ V) | Hist HSV đủ 3 kênh | `results/mau_do_sang/table.md` | [đo] |
| KNN: k chọn bằng CV (k=1), Manhattan trên z-score, brute | k = số lớp + 1; Euclidean; K-D Tree, Ball Tree | `results/knn_chon_k/table.md`, `results/luoi_chinh/table_factors.md`, `results/knn_tim_lang_gieng/table.md` | [đo] |
| HOG theo bài giảng (64×128, cell 8, 9 bin, chuẩn hóa block L2) | 11 biến thể khác | `results/hog_tham_so/table.md`, `results/luoi_hog/table_rule.md` | [đo] |
| Ghép màu với HOG, chuẩn hóa từng phần, LogReg | Ghép với vector cạnh; z-score chung; KNN | `results/luoi_chinh/table_fusion.md`, `results/luoi_chinh/table_fusion_best.md`, `results/luoi_chinh/table_top_features.md` | [đo] |
| `trad_fusion` = Hist H-S + HOG + LogReg C=100 | Các cấu hình khác của lưới chính; các lưới bổ sung của phần 2, lưới vùng ảnh, lưới embedding VGG16, lưới màu chủ đạo và CCV | `results/luoi_chinh/table_top.md` (hạng 1/1925); `results/luoi_c_mo_rong/table_rule.md`, `results/luoi_ghep_ba/table_rule.md`, `results/luoi_vung_anh/table_rule.md`, `results/luoi_embedding/table_rule.md`, `results/luoi_ccv/table_rule.md`: giữ | [đo] |
| `trad_color` = CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | Hist HSV + LogReg C=0.1 (chọn ở lưới chính) | `results/luoi_ccv/table_rule.md`: +0.0054 > ĐLC 0.0051, sát ngưỡng | [đo] |
| `trad_edge` = Roberts + KNN k=1, Manhattan | Prewitt, Sobel, Laplacian | `results/luoi_chinh/table_single.md`: chênh nhỏ hơn ĐLC, Roberts CV cao nhất | [đo] |
| Mask cho mô hình nhìn quả hay nhìn nền, lưới vùng ảnh: Otsu trên khoảng cách màu tới nền + hậu xử lý | Ngưỡng toàn cục, Otsu xám, ngưỡng thích nghi, k-means | `results/tach_nen/table.md` | [đo] |
| Biến thể CNN: `a_lenet_s128_sgd1e-3_b16`, `a_vgg16_lr1e-3_adam1e-3_b16` | Các ô khác của các lưới CNN 3 seed | `results/luoi_lenet_toi_uu/table_a_lenet.md`, `results/luoi_vgg16_toi_uu/table_a_vgg16.md`; quy tắc đặt sau khi xem lưới | [đo] (quy tắc: [lập luận]) |
| Demo dùng `a_lenet` và `trad_fusion` | `a_vgg16`; `trad_color` | File `a_vgg16` vượt 50 MB (`src/experiments/chung/export_demo.py`); `trad_color` chỉ hơn `trad_fusion` 0.0003 CV, trong ĐLC | [lập luận] |
| Ghi thiên lệch nền là hạn chế chính | - | `results/thien_lech_nen/table.md`, `results/thien_lech_nen/table_corners.md` | [đo] |

## 8. Hạn chế ghi nhận

- Mô hình dựa nhiều vào nền và bối cảnh chụp (thí nghiệm mô hình nhìn quả hay nhìn nền). Muốn đánh giá đúng khả năng nhận diện giống cần ảnh chụp ở bối cảnh khác. **[đo]** `results/thien_lech_nen/table_corners.md`.
- Val và test chỉ có 371 ảnh; các cấu hình tốt nhất cách nhau vài ảnh. **[đo]** `results/final/table.md`.
- Quy tắc chọn CNN đặt sau khi xem kết quả lưới; lưới bộ tối ưu và lô của LeNet, lưới bộ tối ưu và lô của VGG16 đặt sau thử nghiệm sơ bộ (mục 1). **[lập luận]**
- Quyết định lưới màu chủ đạo và CCV sát ngưỡng; số của vector cạnh + LogReg lệch giữa WSL và Windows tới chữ số thập phân thứ ba (mục 1).
- Số ảnh gần trùng theo pHash không đo được mức trùng theo quả; dữ liệu không có nhãn mask nên chưa đo được IoU thật của phân đoạn. **[lập luận]**
