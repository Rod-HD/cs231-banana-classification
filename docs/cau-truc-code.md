# Cấu trúc code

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


## Phần chung (cả ba người dùng)

### `src/config.py`

Hằng số dùng chung: đường dẫn, tên lớp, seed.

### `src/params.py`

Mọi tham số của đồ án ở một chỗ. Khi bị hỏi "tham số này đặt ở đâu", mở file này.

### `src/run.py`

Chạy thí nghiệm theo người phụ trách hoặc theo mã.

| Hàm / lớp | Làm gì |
|---|---|
| `steps_of` | Trả danh sách bước của một người hoặc phần chung (new=True: các mã bổ sung). |
| `command` | (argv sau `python`, tên file log) của một bước: mã thí nghiệm, ("train", run, tham số) hoặc ("python", module, tham số). dry với mã mới: thêm --dry-run (module chỉ in cấu hình/ô sẽ chạy). |
| `run_step` | Chạy một bước trong tiến trình riêng và nối log vào logs/; dry thì chỉ in lệnh. |
| `write_owners` | results/OWNERS.md: mỗi mã thí nghiệm một chủ, kèm các mẫu đường dẫn nó ghi; file nằm dưới nhiều mẫu thuộc về mẫu cụ thể nhất. |
| `main` | Đọc tham số dòng lệnh rồi liệt kê hoặc chạy các thí nghiệm. |

### `src/core/cv.py`

Khung đánh giá cho nhóm truyền thống: 5-fold stratified cross-validation trên train+val, có đo thời gian và hỗ trợ đánh giá trên ảnh đã biến đổi. Bộ phân lớp (make_clf, BlockScaler) ở src/models/traditional.py.

| Hàm / lớp | Làm gì |
|---|---|
| `folds` | Trả danh sách 5-fold stratified (chỉ số train, chỉ số chấm); có groups thì giữ ảnh cùng nhóm trong một fold. |
| `cv_eval` | 5-fold CV. `variants`: {tên: X_biến_đổi} cùng thứ tự mẫu với X; mô hình học trên X sạch, được chấm trên fold giữ lại của X và của từng biến thể. `fit_transform(Xtr, ytr, tr_idx) -> (Xtr2, ytr2)`: lấy mẫu lại chỉ trên phần huấn luyện. Trả về macro-F1/accuracy trung bình ± độ lệch chuẩn, thời gian, và dự đoán out-of-fold. |
| `strip` | Bỏ mảng dự đoán trước khi ghi JSON. |
| `fmt` | Định dạng một số, kèm "± độ lệch chuẩn" nếu có. |

### `src/core/data.py`

Đọc danh sách ảnh, đọc ảnh và cache ảnh đã resize vào data/cache/.

| Hàm / lớp | Làm gì |
|---|---|
| `list_images` | Danh sách toàn bộ ảnh gốc, sắp theo lớp rồi theo tên file (thứ tự cố định). Nhận cả đuôi .jpg và .JPG. |
| `read_rgb` | Đọc ảnh thành mảng RGB uint8; resize về size×size nếu cần (2 ảnh không phải 256×256). |
| `load_all_images` | Mảng (N, size, size, 3) uint8 theo thứ tự của list_images(); cache ra .npy. |
| `load_split` | Đọc danh sách ảnh của một tập (train, val hoặc test) từ file CSV. |
| `dev_and_test` | dev = train+val (dùng cho cross-validation của nhóm truyền thống), test riêng. |

### `src/core/experiment.py`

Hàm dùng chung cho các thí nghiệm: lớp Experiment + registry (mã thí nghiệm → chủ, hàm, thư mục kết quả) và các hàm của nhóm truyền thống.

| Hàm / lớp | Làm gì |
|---|---|
| lớp `Experiment` | Một mã thí nghiệm. `owner` suy từ package src.experiments.<người>; ngoài đó là "chung". `outputs`: các mẫu đường dẫn (tính từ gốc repo) mà thí nghiệm ghi ra; mẫu cụ thể nhất quyết định chủ của một file. `new`: mã lưới bổ sung (các lưới bổ sung), chỉ chạy khi gọi tên hoặc `--who <người> --new`; module của nó nhận `--dry-run`. |
| `Experiment.argv` | Tham số sau `python -m <module>` để chạy riêng mã này. |
| `_module_name` | Tên thật của module, kể cả khi nó đang chạy bằng `python -m` (lúc đó __name__ là "__main__"). |
| `experiment` | Đăng ký hàm làm thí nghiệm `code`. `cli`: tên trong `--only` của module (mặc định = code). |
| `exps` | {tên trong --only: hàm} của một module, dựng từ registry theo thứ tự định nghĩa (hoặc theo `order`). Một hàm đăng ký nhiều mã (`thoi_gian_phan_lop`, `logreg_so_knn`) chỉ xuất hiện một lần, dưới mã đăng ký đầu. |
| `extra_outputs` | OUTPUTS khai báo trong src/experiments/<người>/__main__.py: những gì mỗi người ghi ngoài thư mục của các mã thí nghiệm. |
| `_match` | Mẫu kết thúc bằng "/" khớp mọi file nằm dưới thư mục khớp mẫu; mẫu khác so cả đường dẫn (fnmatch). |
| `owners_of` | Chủ của một file (đường dẫn tính từ gốc repo, dấu /) theo mẫu khớp cụ thể nhất (nhiều ký tự cố định nhất). Trả về (tập chủ ở mức cụ thể nhất, các nguồn khai báo mẫu đó); tập rỗng nếu không mẫu nào khớp. |
| `load_all` | Nạp mọi module trong src/experiments/ (mỗi module đăng ký thí nghiệm của nó bằng @experiment). |
| `dev_set` | (ids, y) của tập phát triển train+val, theo thứ tự idx tăng dần. |
| `dev_features` | Đặc trưng `name` của tập phát triển, tính trên ảnh sạch hoặc ảnh đã qua phép biến đổi `variant`. |
| `all_features` | Đặc trưng của toàn bộ ảnh 256×256, có thể đã qua phép biến đổi (đọc cache nếu có). |
| `extract_ms` | Thời gian rút đặc trưng một ảnh (ms), đo đơn luồng trên n ảnh đầu của tập phát triển. |
| `run` | Chạy 5-fold CV cho (đặc trưng, bộ phân lớp); `variants` là tên các phép biến đổi áp lên fold giữ lại. |
| `summary_row` | Tạo một dòng kết quả chuẩn (macro-F1, accuracy, số chiều, thời gian) cho summary_rows.json. |
| `register` | Lưu các dòng tổng hợp của thí nghiệm để src.experiments.chung.summarize gom vào results/summary.csv. |

### `src/core/metrics.py`

Tính và lưu độ đo: Accuracy, Precision/Recall/F1 từng lớp, macro-F1, Confusion Matrix.

| Hàm / lớp | Làm gì |
|---|---|
| `compute_metrics` | Tính accuracy, precision, recall, F1 từng lớp, macro-F1 và ma trận nhầm lẫn từ nhãn thật và nhãn đoán. |
| `plot_confusion` | Vẽ ma trận nhầm lẫn (số lượng và chuẩn hóa theo hàng) và lưu thành file ảnh. |
| `save_result` | Lưu metrics.json, classification_report.txt và hình confusion matrix vào exp_dir. |
| `write_json` | Ghi đối tượng ra file JSON, tự tạo thư mục cha. |

### `src/core/report_utils.py`

Tiện ích ghi bảng kết quả (markdown, json) và thiết lập hình vẽ.

| Hàm / lớp | Làm gì |
|---|---|
| `md_table` | Đổi danh sách các dòng (dict) thành bảng markdown. |
| `exp_dir` | Trả thư mục results/<tên>/, tạo nếu chưa có. |
| `save_json` | Ghi đối tượng ra file JSON. |
| `save_table` | Ghi results/<exp>/<name>.md và trả về chuỗi markdown. |
| `posix` | Đường dẫn viết bằng dấu / trên mọi hệ điều hành, để bảng kết quả không đổi theo máy chạy. |
| `pm` | Định dạng "trung bình ± độ lệch chuẩn". |
| `bar_groups` | Biểu đồ cột theo nhóm; nhãn giá trị đặt phía trên thanh sai số, chú giải nằm ngoài vùng vẽ. |

### `src/core/stress.py`

Bộ kiểm tra khó: 5 phiên bản biến đổi của tập chấm, áp lên ảnh thô 256×256.

| Hàm / lớp | Làm gì |
|---|---|
| `stress_sets` | {tên phép: mảng ảnh uint8} cho tập val hoặc test; cache vào data/cache/. |
| `fig_examples` | Hình minh họa bộ kiểm tra khó: mỗi lớp một ảnh test, ảnh gốc và 5 phiên bản biến đổi. |

### `src/core/transforms.py`

Các phép biến đổi ảnh dùng để kiểm chứng giả thuyết (xáo trộn ô ảnh, đổi độ sáng, ảnh xám (bỏ màu), toán tử cạnh và nhiễu, che 25% ảnh, độ bền khi ảnh bị biến đổi (val)). Mọi hàm nhận ảnh RGB uint8 và trả về ảnh RGB uint8 cùng kích thước. Phép nào có yếu tố ngẫu nhiên thì nhận `rng` để kết quả lặp lại được.

| Hàm / lớp | Làm gì |
|---|---|
| `shuffle_grid` | Cắt ảnh thành lưới n×n rồi xáo trộn vị trí các ô. |
| `scale_v` | Nhân kênh V (HSV) với `factor`, cắt ngưỡng ở 255. |
| `to_gray` | Chuyển ảnh sang xám, vẫn giữ 3 kênh. |
| `gauss_noise` | Cộng nhiễu Gauss độ lệch chuẩn sigma vào ảnh. |
| `occlude` | Che một hình vuông chiếm `frac` diện tích ảnh (tô đen) ở vị trí ngẫu nhiên. |
| `rotate` | Xoay ảnh quanh tâm một góc (độ), phần trống lấp bằng điểm ảnh ở biên. |
| `hflip` | Lật ảnh theo chiều ngang. |
| `vflip` | Lật ảnh theo chiều dọc. |
| `region` | Lưới vùng ảnh: vùng ảnh đưa vào rút đặc trưng, theo mask của so các cách tách nền (segmentation.banana_mask: Otsu trên khoảng cách màu tới nền). bg: nền phẳng (preprocess.flatten_background); crop: cắt theo khung bao của mask, lề VUNG_ANH_CROP_MARGIN, giữ nền (preprocess.crop_to_object); bg+crop: nền phẳng rồi cắt. |
| `apply_transform` | Áp dụng phép biến đổi `name` cho cả mảng ảnh. Mỗi ảnh dùng bộ sinh số ngẫu nhiên riêng, khởi tạo từ (SEED, tên phép, chỉ số ảnh) nên kết quả không phụ thuộc thứ tự gọi. |
| `transformed_images` | Toàn bộ ảnh (theo thứ tự list_images) sau phép biến đổi; cache vào data/cache/. |

### `src/features/__init__.py`

Đặc trưng thủ công: lớp Feature, FEATURES, compute(), extract() ở base.py; công thức từng đặc trưng ở color.py, edge.py, hog.py.

### `src/features/base.py`

Rút đặc trưng thủ công. Hàm extract() chạy song song và cache kết quả vào data/cache/.

| Hàm / lớp | Làm gì |
|---|---|
| lớp `Feature` | Một đặc trưng thủ công: tên (dùng trong cfg và tên file cache), nhãn hiển thị, hàm tính, tham số mặc định. Lớp mỏng bọc compute()/extract(); `params` là tham số truyền vào lời gọi (để trống = mặc định của hàm, lấy từ src/params.py), nên khóa cache không đổi. |
| `Feature.one` | Rút đặc trưng của một ảnh. |
| `Feature.batch` | Rút đặc trưng của nhiều ảnh. |
| `Feature.cached` | Rút đặc trưng có đọc và ghi cache theo nhãn tag. |
| `Feature.dim` | Số chiều của vector đặc trưng. |
| `Feature.part` | Dạng [tên, tham số] dùng trong cfg["parts"]. |
| `_chunk` | Rút đặc trưng cho một nhóm ảnh và xếp thành ma trận float32. |
| `compute` | Rút đặc trưng `name` cho mảng ảnh (N, H, W, 3) uint8, không cache. |
| `extract` | Như compute() nhưng cache theo (tên đặc trưng, tham số, tag của bộ ảnh). `tag` mô tả bộ ảnh đầu vào, ví dụ 'all256' hoặc 'all256_shuffle4'. |

### `src/models/traditional.py`

Mô hình truyền thống: bộ phân lớp (make_clf, BlockScaler) và cấu hình (đặc trưng + cách ghép + bộ phân lớp).

| Hàm / lớp | Làm gì |
|---|---|
| `_sqrt_l1` | Căn bậc hai của histogram đã chuẩn hóa L1: Euclidean trên kết quả = Hellinger (sai khác hằng số). |
| `make_scaler` | Trả bước chuẩn hóa đặc trưng theo tên (standard, unit, hellinger, none). |
| lớp `BlockScaler` | Chuẩn hóa từng phần trước khi ghép: z-score từng chiều, rồi chia mỗi phần cho căn bậc hai số chiều của phần đó, để mỗi phần (màu, HOG) đóng góp ngang nhau vào khoảng cách. |
| `BlockScaler.fit` | Học z-score trên train và tính trọng số 1/√d cho từng phần đặc trưng. |
| `BlockScaler.transform` | Chuẩn hóa z-score rồi nhân trọng số của từng phần. |
| `make_clf` | kind: knn / logreg. scale: standard / unit / hellinger / none. |
| `_params` | Đổi size, bins đọc từ JSON (list) về tuple trước khi rút đặc trưng. |
| `features_all` | Đặc trưng của toàn bộ 2471 ảnh (theo thứ tự list_images) cho cấu hình cfg. |
| `features_of_images` | Đặc trưng của một mảng ảnh bất kỳ (N, 256, 256, 3) uint8, không cache. |
| `build_clf` | Tạo bộ phân lớp theo cấu hình; khi ghép nhiều đặc trưng kiểu "balanced" thì chuẩn hóa từng phần. |
| lớp `TraditionalModel` | Một cấu hình truyền thống (đặc trưng + cách ghép + bộ phân lớp) dạng lớp mỏng bọc features_all, features_of_images, build_clf và cv_eval. Nhận đúng dạng cfg đã lưu trong results/select_traditional/selected.json và models/trad_best.joblib. |
| `TraditionalModel.features` | Đặc trưng (có cache) của toàn bộ 2471 ảnh, theo thứ tự list_images. |
| `TraditionalModel.features_of` | Rút đặc trưng của ảnh theo cấu hình. |
| `TraditionalModel.build` | Tạo bộ phân lớp chưa huấn luyện theo cấu hình. |
| `TraditionalModel.fit` | Tạo và huấn luyện bộ phân lớp, trả chính mô hình. |
| `TraditionalModel.predict` | Dự đoán nhãn từ ma trận đặc trưng. |
| `TraditionalModel.predict_proba` | Trả xác suất từng lớp từ ma trận đặc trưng. |
| `TraditionalModel.cross_validate` | 5-fold CV (src.core.cv.cv_eval) với bộ phân lớp của cấu hình này. |
| `fusion_clf` | Bộ phân lớp cho đặc trưng ghép: chuẩn hóa từng phần (BlockScaler) hoặc z-score chung; dùng ở thí nghiệm mô hình nhìn quả hay nhìn nền (thaiduy), đặc trưng thủ công so với embedding (khoa) và các bước ghép đặc trưng của quocduy. |

### `src/experiments/chung/__main__.py`

Các bước chung, một người chạy: python -m src.run --who chung-truoc (trước ba người) và --who chung-sau (sau khi đã gộp code và kết quả của ba người). Chỉ bước chung ghi các file tổng hợp (summary, final, luoi_chinh/metrics.json, report, slide).

### `src/experiments/chung/data_leakage.py`

Thí nghiệm rò rỉ dữ liệu khi tăng cường trước khi chia: rò rỉ dữ liệu khi tăng cường ảnh trước lúc chia tập.

| Hàm / lớp | Làm gì |
|---|---|
| `augmented_sets` | Hai bản tăng cường cho mỗi ảnh: lật ngang, xoay góc ngẫu nhiên trong ±[10°, 30°]. |
| **`main`** (thí nghiệm `ro_ri_du_lieu`) | Tăng cường ảnh trước khi chia tập có gây rò rỉ, thổi phồng điểm không; ghi vào results/ro_ri_du_lieu/. |

### `src/experiments/chung/data_versions.py`

Thí nghiệm Version 1 hay Version 2: dùng Version 1 hay Version 2 của bộ BananaImageBD.

| Hàm / lớp | Làm gì |
|---|---|
| `v1_files` | {(lớp, tên file): bytes} của ảnh gốc Version 1; tải một lần vào data/cache/ và kiểm tra mã băm. |
| **`main`** (thí nghiệm `phien_ban_du_lieu`) | Thêm ảnh chỉ có ở Version 1 vào phần huấn luyện thì kết quả đổi ra sao; ghi vào results/phien_ban_du_lieu/. |

### `src/experiments/chung/env_info.py`

Ghi phiên bản Python, thư viện và cấu hình máy vào results/environment.txt (bước chung-truoc), hoặc vào results/environment_<người>.txt khi một thành viên chạy phần của mình trên máy riêng (`python -m src.run --who <người>` tự gọi bước này).

| Hàm / lớp | Làm gì |
|---|---|
| `gpu_name` | Tên GPU mà TensorFlow dùng được, hoặc ghi rõ là chỉ dùng CPU. |
| `main` | Ghi phiên bản Python, thư viện và cấu hình máy vào results/environment*.txt. |

### `src/experiments/chung/error_analysis.py`

Phân tích lỗi trên tập test từ dự đoán đã lưu ở results/final/test_predictions.npz (không chạy lại mô hình).

| Hàm / lớp | Làm gì |
|---|---|
| `main` | Phân tích lỗi test từ dự đoán đã lưu: cặp lớp hay nhầm, diện tích quả của ảnh sai và hình các ảnh sai. |

### `src/experiments/chung/error_figs.py`

Hình phân tích lỗi cho các mô hình đã chốt (results/final/summary.json): results/figures/errors_<mô hình>.png.

| Hàm / lớp | Làm gì |
|---|---|
| `short` | Rút gọn tên giống (bỏ chữ " Kola"). |
| `thumb` | Ảnh gốc, thu nhỏ giữ tỉ lệ (cạnh dài = side) để hình nhẹ mà vẫn rõ khi chiếu. |
| `pick` | k ảnh đại diện cho các cặp nhầm (thật, đoán): lấy xoay vòng theo cặp, cặp nhiều ảnh trước, trong cặp theo prob_pred giảm dần (items đã xếp theo prob_pred giảm dần). Nhờ vậy mỗi cặp có ít nhất 1 ảnh khi số cặp ≤ k (trad_edge: xác suất đều 1.0). |
| `by_pair` | Mọi ảnh, gom theo cặp nhầm (cặp nhiều ảnh trước), trong cặp theo prob_pred giảm dần: hình phụ lục. |
| `draw` | Vẽ items (dict path, true, pred, prob_pred, prob_true; đã chọn và xếp) vào results/figures/<name>.png; trả về số ảnh đã vẽ. Nhãn 2 dòng ngắn "Bangla → Sagor" / "(0.92)"; cách đọc ghi một lần ở tiêu đề hình. prob: cột xác suất in ở dòng 2 (None: không in). Cỡ chữ: hình đặt cao 58 mm trên slide 160×90 mm thì chữ ≥ 7 pt (FS × 58 / chiều cao hình tính bằng mm). |
| `fusion_oof` | 5-fold CV của cấu hình trad_fusion đã chốt: (ảnh sai out-of-fold kèm xác suất, tổng số ảnh sai). Tự kiểm ma trận nhầm lẫn. |
| `draw_least_sure` | Mô hình không sai ảnh test nào: vẽ MAX_IMGS ảnh test có xác suất lớp đúng thấp nhất (P: xác suất trên test, None thì hình là chỗ trống). |
| `main` | Vẽ hình phân tích lỗi của từng mô hình đã chốt (mô hình không sai ảnh test nào thì vẽ ảnh thay thế) vào results/figures/. |

### `src/experiments/chung/export_demo.py`

Xuất mô hình dùng cho demo vào models/ (mỗi file dưới 50 MB) và ghi models/models.json.

| Hàm / lớp | Làm gì |
|---|---|
| `test_metrics` | Kết quả trên test của đúng mô hình được xuất (results/final, không có thì bộ kiểm tra khó); None nếu run khác `run`. |
| `main` | Xuất mô hình LeNet và mô hình truyền thống tốt nhất vào models/ cho demo, ghi models.json. |

### `src/experiments/chung/final_eval.py`

Đánh giá cuối trên tập test cho 6 mô hình đã chốt, và phân tích lỗi.

| Hàm / lớp | Làm gì |
|---|---|
| `dev_score` | Điểm lúc chọn, 4 chữ số: CV ± ĐLC (results/select_traditional/selected.json) hoặc trung bình 3 seed val (hai lưới bộ tối ưu và lô) của CNN. |
| `table_row` | Một dòng của results/final/table.md từ metrics.json của mô hình. |
| `near_dup_table` | results/final/table_near_duplicates.md: accuracy trên ảnh test có / không có ảnh gần trùng (pHash) trong train+val. |
| `tables` | --tables: dựng lại results/final/table.md và hình final_test_macro_f1.png từ results/final/<mô hình>/metrics.json (thứ tự của summary.json), table_near_duplicates.md từ test_predictions.npz (mô hình tốt nhất mỗi nhóm theo summary.json), không chấm lại. |
| `fig_macro_f1` | results/figures/final_test_macro_f1.png: macro-F1 test từ results/final/<mô hình>/metrics.json. |
| **`main`** (thí nghiệm `final`) | Sáu mô hình đã chốt đạt bao nhiêu trên tập test và sai ở đâu; ghi vào results/final/. |

### `src/experiments/chung/grid.py`

Lưới đầy đủ (full factorial): mọi lựa chọn được so với mọi phương án thay thế trong cùng một bảng. File này giữ phần dùng chung của lưới và các bước tổng hợp; phần chạy lưới của từng người nằm trong thư mục của người đó.

| Hàm / lớp | Làm gì |
|---|---|
| `feature_sets` | Liệt kê các bộ đặc trưng của lưới chính: màu đơn, hình dạng đơn và mọi cặp màu + hình dạng. |
| `clf_grid` | Lưới bộ phân lớp của lưới chính trên một bộ đặc trưng. Lưới C mở rộng, lưới ghép ba phần truyền lưới C mở rộng và knn=False. |
| `describe` | Mô tả ngắn một cấu hình KNN hoặc Logistic Regression bằng chữ. |
| `eval_set` | Mọi cấu hình bộ phân lớp trên một bộ đặc trưng: 5-fold CV trên train+val, rồi học trên train+val và chấm test. Mặc định (lưới chính): lưới clf_grid(parts) trên ảnh sạch. cfgs: lưới khác (lưới bổ sung của phần 2); variant: bộ ảnh của core.transforms (lưới vùng ảnh); X: (đặc trưng của toàn bộ 2471 ảnh, số chiều từng phần) tính sẵn (lưới embedding VGG16); groups: khối của từng ảnh train+val (nếu có). |
| `best` | Trả bản ghi có điểm cao nhất; hòa thì lấy bản đứng trước. |
| `paired` | So hai mức a, b của một yếu tố trên mọi cặp cấu hình giống hệt nhau ở các yếu tố còn lại. |
| `fusion_tables` | Cách ghép đặc trưng, tách theo siêu tham số. Lưới C dùng chung cho hai cách ghép, nhưng chuẩn hóa từng phần chia mỗi phần cho căn số chiều nên cùng một C ứng với mức điều chuẩn mạnh hơn nhiều; so từng cặp cùng C (bảng table_factors) vì vậy thiệt cho cách này. Hai bảng ở đây so theo từng mức C, và so cấu hình tốt nhất của mỗi cách ghép trên từng cặp đặc trưng. |
| `luoi_chinh` | Lưới chính trên các họ đặc trưng `families`; mỗi họ ghi một file results/luoi_chinh/records/<họ>.json. |
| `luoi_chinh_records` | Nối results/luoi_chinh/records/<họ>.json theo thứ tự FAMILY_FILE (cho đúng nội dung của metrics.json). |
| `merge_luoi_chinh` | Nối results/luoi_chinh/records/*.json thành results/luoi_chinh/metrics.json (bước chung, sau khi mọi họ đã chạy). |
| **`luoi_chinh_merge`** (thí nghiệm `luoi_chinh`) | Cấu hình nào tốt nhất trên toàn lưới chính: gộp bản ghi các họ (hoặc đọc bản đã gộp) và dựng bảng vào results/luoi_chinh/. |
| `load_luoi_chinh` | Bản ghi lưới chính: đủ 4 file records/ thì nối chúng (chọn theo CV hay theo test không phải đợi bước gộp chung), thiếu thì đọc metrics.json. |
| `luoi_chinh_tables` | Dựng các bảng, hình ma trận ghép và summary.json của lưới chính từ danh sách bản ghi. |
| **`runs`** (thí nghiệm `cnn`) | Bảng tổng hợp mọi lần huấn luyện CNN trong results/cnn/. |
| `test_metrics` | Chấm test một run CNN (chỉ cho ô đã được chọn, không dùng để chọn). |
| `keep_or_replace` | Truyền thống (lưới bổ sung của phần 2, lưới vùng ảnh, lưới số bin, lưới embedding VGG16, lưới màu chủ đạo và CCV): True = thay cấu hình đã chốt, chỉ khi cấu hình mới hơn nó QUÁ một độ lệch chuẩn CV của cấu hình đã chốt (0.0031 với cấu hình ghép). False = "chưa đủ cơ sở phân biệt", giữ cấu hình đã chốt. |
| `pick_cell` | CNN, chọn sau khi đủ 3 seed. stats: {ô: (macro-F1 val từng seed, loss val từng seed)}. Trả về ô có trung bình macro-F1 val 3 seed cao nhất; bằng nhau thì lấy ô đứng trước. |
| `ten` | Tên hiển thị: phần trước dấu ":" của tiêu đề đăng ký. |
| `rule_table` | keep_or_replace cho từng cặp (cấu hình đã chốt: khóa của results/select_traditional/selected.json, bản ghi tốt nhất mới). Ghi results/<code>/table_rule.md. |
| `adopt` | Áp quyết định "thay" của rule_table: ghi cấu hình mới vào results/select_traditional/selected.json (giữ khóa cũ). Trả về các khóa đã thay. Chạy lại sau khi đã thay thì so với chính nó nên không đổi gì. |
| `best_by_clf` | Cột của bảng: cấu hình tốt nhất mỗi bộ phân lớp (macro-F1 ± ĐLC 5-fold CV, cấu hình) và macro-F1 tốt nhất chung. |
| `grid_desc` | Tóm tắt một lưới bộ phân lớp cho --dry-run: số cấu hình KNN, các mức C, cách ghép. |
| `_cfg_key` | Đổi cấu hình thành chuỗi JSON ổn định để làm khóa so sánh. |
| `set_task` | Một bộ đặc trưng của run_sets; khóa mặc định = tên. |
| `_eval_task` | Chạy mọi cấu hình của một bộ đặc trưng và gắn khóa nhiệm vụ vào từng bản ghi. |
| `run_sets` | Chạy eval_set cho từng bộ đặc trưng. task = dict(key, name, family, parts, cfgs, variant="clean", X=None, extra={}); X: (đặc trưng 2471 ảnh, số chiều từng phần) hoặc hàm trả về nó (chỉ gọi khi bộ đó còn phải chạy). Mỗi bộ xong thì nối bản ghi vào results/<code>/records.jsonl; chạy lại thì bỏ qua bộ đã đủ bản ghi (chạy tiếp từ chỗ dở). Xong hết: ghi results/<code>/metrics.json theo thứ tự tasks và trả về các bản ghi. dry: chỉ in số cấu hình, không đọc ảnh. |
| `picked` | Ô được chọn của `model` trong results/<code>/metrics.json. |
| `opt_cells` | Lưới bộ tối ưu và lô của LeNet, lưới bộ tối ưu và lô của VGG16: bộ tối ưu × lô quanh ô đang chốt (run, args); ô Adam, lô 32 chính là ô đó. |
| `lr_s` | 1e-2 -> "1e-2": cách viết lr trong tên run và tham số. |
| `cells_of` | Lưới cơ sở của `model` dạng {nhãn ô: (run, args)}. |
| `variant` | Ô suy từ ô (run, args của src.models.cnn.train): thêm `suffix` vào --tag (tên run = run + "_" + suffix) và tham số `extra`. |
| `seeded` | (run, args) của ô (run, args) với seed khác: tên run thêm _seed<seed>, tham số thêm --seed. Seed 42 là chính ô đó. |
| `_train` | Huấn luyện một run CNN trong tiến trình riêng (có --resume). |
| `_cnn_row` | Tạo một dòng bảng CNN từ kết quả đã lưu của một run. |
| `cnn_grid` | Lưới CNN, mỗi ô chạy đủ 3 seed (CNN_SEEDS). grids: {mô hình: {nhãn ô: (run seed 42, args của src.models.cnn.train, không gồm --model)}}. train: huấn luyện run còn thiếu (run đã có trong results/cnn/ thì dùng lại, nên chạy lại là chạy tiếp); train=False mà còn thiếu run thì dừng. Chọn ô bằng pick_cell, chấm test 3 seed của ô được chọn (chỉ báo cáo). Ghi results/<code>/table_<mô hình>.md, metrics.json. dry: chỉ in các ô và lệnh, không huấn luyện, không đọc ảnh. |
| `main` | Chạy từ dòng lệnh: dựng bảng lưới chính và bảng các run CNN. |

### `src/experiments/chung/hand_calc.py`

Sinh số liệu cho các ví dụ tính tay trong báo cáo (mục 9 của kế hoạch): (1) khoảng cách giữa hai vector moment màu, (2) Precision/Recall một lớp từ Confusion Matrix trên test, (3) số tham số một lớp CNN (lấy từ results/cnn_so_tham_so). Kết quả: results/hand_calc/.

| Hàm / lớp | Làm gì |
|---|---|
| `main` | Sinh số liệu cho các ví dụ tính tay (khoảng cách vector, Precision/Recall, số tham số) vào results/hand_calc/. |

### `src/experiments/chung/pipeline.py`

Bộ kiểm tra khó: chấm 6 mô hình đã chốt của pipeline gốc trên test và bộ kiểm tra khó (core.stress), ghi results/kiem_tra_kho/.

| Hàm / lớp | Làm gì |
|---|---|
| lớp `ArmData` | Gói dữ liệu một lần chấm: train, val, test, ảnh test đã biến đổi và run CNN đã chốt. |
| `_feats` | Rút và ghép đặc trưng của một cấu hình, dùng file cache nếu được chỉ định; trả ma trận và số chiều từng phần. |
| `_scores` | Tính macro-F1 và accuracy. |
| `run_trad` | Chấm một mô hình truyền thống: dự đoán val (học trên train), rồi học trên train+val và dự đoán test cùng bộ kiểm tra khó. |
| `run_cnn` | Nạp CNN đã chốt (arm.pretrained) và dự đoán trên val, test và bộ kiểm tra khó. |
| `run_arm` | Chạy các cấu hình trên nhánh `arm`; ghi results/<nhánh>/<mô hình>/ và results/<nhánh>/table.md. Mặc định tính lại mọi cấu hình. Đặt biến môi trường SKIP_DONE=1 để bỏ qua cấu hình đã có results/<nhánh>/<mô hình>/metrics.json, dùng khi chạy tiếp một lần chạy bị ngắt. |
| `arm_row` | Một dòng của results/<nhánh>/table.md từ metrics.json của cấu hình. |
| `write_arm_table` | Ghi table.md của bộ kiểm tra khó. |
| `arm_tables` | Dựng lại <out>/table.md từ <out>/summary.json và <out>/<cấu hình>/metrics.json đã lưu, không chấm lại. |
| `base_split` | Ảnh và nhãn train/val/test của pipeline gốc. |
| `arm_kiem_tra_kho` | Bộ kiểm tra khó: pipeline gốc; CNN lấy từ các run đã chốt (final_run). |
| **`main`** (thí nghiệm `kiem_tra_kho`) | Sáu mô hình đã chốt còn bao nhiêu điểm trên bộ kiểm tra khó; ghi vào results/kiem_tra_kho/. |

### `src/experiments/chung/split_data.py`

Chia dữ liệu stratified 70/15/15 (seed 42), kiểm tra ảnh gần trùng bằng perceptual hash và thống kê dữ liệu.

| Hàm / lớp | Làm gì |
|---|---|
| `make_splits` | Chia stratified 70/15/15 thành train, val, test và ghi file CSV. |
| `phash_all` | Tính perceptual hash 64 bit cho mọi ảnh. |
| `pairwise_hamming` | Tính ma trận khoảng cách Hamming giữa mọi cặp hash. |
| `phash_dist` | Ma trận khoảng cách pHash của mọi ảnh, có cache: data/cache/phash_dist.npy. |
| `near_duplicates` | Thống kê các cặp ảnh gần trùng theo ngưỡng Hamming và theo tập; trả báo cáo và ma trận khoảng cách. |
| `near_dup_groups` | Nhóm ảnh gần trùng = thành phần liên thông của đồ thị nối các cặp có Hamming <= th. |
| `fig_pairs_by_distance` | Vẽ các cặp ảnh ví dụ ở từng mức khoảng cách Hamming. |
| `fig_closest_pairs` | Vẽ 8 cặp ảnh có hash gần nhau nhất. |
| `data_stats` | Đếm ảnh theo lớp và tập, tính màu trung bình, vẽ biểu đồ phân bố và lưới ảnh mẫu. |
| `main` | Chia dữ liệu, thống kê và kiểm tra ảnh gần trùng, ghi vào results/data/. |

### `src/experiments/chung/summarize.py`

Gom kết quả của mọi thí nghiệm thành results/summary.csv và results/summary.md.

| Hàm / lớp | Làm gì |
|---|---|
| `tables_of` | Liệt kê tên các file bảng trong thư mục kết quả của một thí nghiệm. |
| `main` | Gom kết quả mọi thí nghiệm thành results/summary.csv và results/summary.md. |

### `app/app.py`

Demo nhận diện giống chuối (Gradio, 7 tab).

| Hàm / lớp | Làm gì |
|---|---|
| `key_of` | Đổi tên mô hình hiển thị trên giao diện thành khóa mô hình trong REGISTRY. |
| `fmt` | Hiện các cột số với cùng số chữ số thập phân (để 1.0000 không thành 1). |
| `ui_predict` | Tab 1: dự đoán giống chuối cho một ảnh, trả xác suất 4 lớp và đoạn mô tả kết quả. |
| `ui_compare` | Tab 2: chạy một ảnh qua mọi mô hình, trả bảng kết quả, biểu đồ xác suất và nhận xét các mô hình có thống nhất không. |
| `compare_figure` | Vẽ biểu đồ cột xác suất 4 lớp của từng mô hình. |
| `ui_gradcam` | Tab 3: tạo bản đồ Grad-CAM của một mô hình CNN, trả ảnh mô hình nhìn thấy, ảnh phủ nhiệt, xác suất và ghi chú. |
| `ui_preset` | Đặt 6 thanh điều khiển của tab 4 theo mẫu biến đổi được chọn; "Tự chỉnh" thì giữ nguyên. |
| `ui_stress` | Tab 4: biến đổi ảnh theo các thanh điều khiển rồi so dự đoán trước và sau biến đổi. |
| `ui_batch` | Tab 5: dự đoán nhiều ảnh cùng lúc, trả bảng kết quả, đoạn tóm tắt và file CSV để tải. |
| `ui_metrics` | Tab 6: đánh giá một mô hình trên val hoặc test, trả các độ đo, ma trận nhầm lẫn và ảnh đoán sai. |
| `ui_metrics_all` | Tab 6: lập bảng so sánh độ đo của mọi mô hình trên cùng một tập và phiên bản ảnh. |
| `ui_table` | Tab 7: trả nội dung markdown của bảng kết quả được chọn. |
| `ui_figure` | Tab 7: mở hình kết quả được chọn. |
| `build_ui` | Dựng giao diện Gradio 7 tab và gắn các nút với hàm xử lý. |
| `main` | Đọc tham số dòng lệnh: dự đoán một ảnh (--image) hoặc mở giao diện web. |

### `app/core.py`

Phần xử lý của demo (không phụ thuộc giao diện): nạp mô hình, dự đoán, Grad-CAM, biến đổi ảnh, tính các metric cơ bản (accuracy, precision, recall, F1, ma trận nhầm lẫn) trên tập val/test.

| Hàm / lớp | Làm gì |
|---|---|
| lớp `Model` | Một mô hình trong models/: nhận lô ảnh RGB uint8 256×256, trả về xác suất 4 lớp. |
| `Model.prepare` | Ảnh 256×256 -> đầu vào của mạng (resize về kích thước của mô hình, giống lúc huấn luyện). |
| `Model.predict` | Dự đoán một lô ảnh, trả ma trận xác suất 4 lớp (mô hình không có predict_proba thì trả one-hot). |
| `Model.gradcam` | Grad-CAM trên lớp tích chập cuối: trọng số mỗi kênh = trung bình gradient của điểm lớp (trước softmax) theo bản đồ đặc trưng; bản đồ nhiệt = ReLU(tổng có trọng số các kênh). Trả về (bản đồ HxW trong [0,1], xác suất, lớp). |
| `get_model` | Trả mô hình theo khóa, nạp lần đầu rồi giữ lại trong bộ nhớ. |
| `to_rgb256` | Ảnh PIL / numpy / đường dẫn -> RGB uint8 256×256 (cùng kích thước với ảnh của bộ dữ liệu). |
| `predict_one` | (xác suất 4 lớp, thời gian dự đoán tính bằng ms). |
| `probs_dict` | Đổi vector xác suất thành từ điển tên giống -> xác suất. |
| `overlay` | Phủ bản đồ nhiệt Grad-CAM lên ảnh với độ đậm alpha. |
| `info_md` | Soạn đoạn markdown giới thiệu một giống chuối từ variety_info.json. |
| `label_from_name` | Đoán nhãn thật từ tên file (ảnh của bộ dữ liệu có dạng Bangla_Kola_102.jpg); không đoán được thì None. |
| `transform` | Áp lần lượt các phép của bộ kiểm tra khó (cùng hàm trong src/core/transforms.py, src/core/stress.py) lên một ảnh 256×256. |
| `split_data` | (bảng chia của tập, mảng ảnh 256×256) đọc thẳng từ data/raw theo data/splits/<split>.csv. |
| `eval_images` | Ảnh của tập `split` sau phép thử `stress` ("clean" = ảnh gốc). Cùng cách sinh với stress_sets của src/core/stress.py (cùng seed), nên kết quả trên test trùng với bộ kiểm tra khó đã dùng trong thí nghiệm. |
| `evaluate` | Dự đoán cả tập val hoặc test (ảnh gốc hoặc đã biến đổi), trả nhãn thật, nhãn đoán, xác suất, đường dẫn và thời gian. |
| `metric_tables` | Các metric cơ bản từ nhãn thật và nhãn dự đoán: bảng theo lớp, bảng tổng hợp, ma trận nhầm lẫn. |
| `confusion_figure` | Vẽ ma trận nhầm lẫn theo số ảnh và theo tỉ lệ hàng. |
| `recorded_score` | Kết quả đã ghi trong repo cho đúng mô hình và tập này (để đối chiếu), nếu có. |
| `result_tables` | {nhãn hiển thị: đường dẫn} cho mọi bảng results/**/table*.md; nhãn = đường dẫn + dòng tiêu đề. |
| `result_figures` | Trả từ điển đường dẫn tương đối -> file của các hình kết quả trong results/. |

### `src/reporting/beamer_builder.py`

Dựng slide Beamer (LaTeX) theo style UIT từ cùng danh sách slide với bản pptx (src.reporting.slides.build).

| Hàm / lớp | Làm gì |
|---|---|
| `esc` | Thoát ký tự đặc biệt của LaTeX; **đậm** -> \textbf. |
| `_bullets` | Đổi danh sách gạch đầu dòng (có cấp) thành các môi trường itemize lồng nhau của LaTeX. |
| `_rows` | Đọc bảng của slide thành danh sách hàng, chỉ giữ các cột được chọn nếu có. |
| `_table` | Sinh mã LaTeX cho bảng của slide, tự thu nhỏ cho vừa khung. |
| `_image` | Sinh mã LaTeX chèn một hình canh giữa, giữ tỉ lệ. |
| `_notes` | Trang ghi chú: lời nói, lý giải "vì sao" (trường why, không in lên slide), câu chuyển sang người sau. |
| `_links` | Tài liệu tham khảo của slide ở góc dưới bên phải, bấm được trong PDF (url None: tài liệu không có bản trực tuyến). |
| `frame` | Sinh mã LaTeX (một frame Beamer) cho một slide; slide bìa trả chuỗi rỗng. |
| `build_tex` | Ghép phần đầu, trang bìa và mọi frame thành file .tex hoàn chỉnh rồi ghi ra đĩa. |
| `compile_pdf` | Biên dịch bản slide và bản kèm ghi chú. Trả về danh sách PDF đã sinh (rỗng nếu máy không có pdflatex). |

### `src/reporting/build_latex.py`

Dựng report/report.pdf theo template LaTeX của UIT từ report/report.md.

| Hàm / lớp | Làm gì |
|---|---|
| `tool` | Tìm đường dẫn chương trình ngoài (pandoc, LaTeX); không có thì dừng và hướng dẫn cài. |
| `warn` | In một dòng cảnh báo. |
| `kind` | Loại dòng Markdown, phân biệt giống src.reporting.md2docx. |
| `esc` | Dấu \ ngoài `code` và $công thức$ là ký tự thường (pandoc coi là ký tự thoát). |
| `table` | Viết lại một bảng: bề rộng từng cột theo nội dung (số gạch ở dòng phân cách), kèm lệnh chọn cỡ chữ và xoay ngang trang nếu bảng quá nhiều cột. `max_size`: cỡ chữ lớn nhất được thử (dòng chú thích `<!-- table-size: footnotesize -->` ngay trước bảng trong report.md), dùng khi bảng ngang tràn vài hàng sang trang sau. `caption`: tên bảng (dòng "Bảng: ..." ngay sau bảng trong report.md); pandoc đặt thành \caption nên bảng có số. |
| `heading` | Tiêu đề đánh số tay ("### 5.13 Tên mục"): bỏ số tay và đặt bộ đếm của LaTeX đúng bằng số đó, để số mục trong bài và trong mục lục khớp với các chỗ nhắc "mục 5.13" mà không bị lặp số. |
| `prepare` | Markdown đưa cho pandoc: bỏ bìa và mục lục viết tay, tách các khối bằng dòng trống, viết lại bảng và tiêu đề. Trả về (markdown, số bảng, số hình). |
| `postprocess` | Sửa mã LaTeX do pandoc sinh: in đậm hàng tiêu đề bảng, cho ngắt dòng trong đường dẫn dài. |
| `check` | Tự kiểm tra: pandoc phải nhận đủ số bảng và số hình, mọi ký tự ngoài tiếng Việt phải được khai báo trong report.tex. |
| `build` | Chạy pdflatex tới khi không còn yêu cầu chạy lại (mục lục, bề rộng bảng), in cảnh báo, trả về số trang. |
| `main` | Dựng report/report.pdf từ report/report.md qua pandoc và LaTeX. |

### `src/reporting/build_report.py`

Dựng báo cáo từ file mẫu: thay mỗi chỗ {{T:đường_dẫn_bảng.md}} bằng bảng tương ứng trong results/ (giữ dấu chấm thập phân) kèm dòng tên bảng "Bảng: <tiêu đề ### trong file> (nguồn: `đường_dẫn`)" (`{{T:bảng.md/tên}}`: tự đặt tên), {{T?:...}} như vậy nhưng thiếu file thì in "(chưa chạy)", {{V:file.json:khóa}} bằng một số trong JSON (4 chữ số thập phân; `{{V:...!.1f}}`: định dạng khác), {{N:file.csv}} bằng số dòng dữ liệu của CSV (không tính dòng tiêu đề), {{C:bảng.md/regex}} bằng số dòng của bảng có ô đầu khớp regex, {{IF?:file1,file2/chữ}} bằng "chữ" khi còn thiếu ít nhất một file (ghi chú tự mất khi đã có kết quả); ghi report/report.md, chuyển sang report/report.docx. Dòng "Bảng: ..." ngay sau bảng là tên bảng (đánh số trong PDF và docx). Không xuất PDF ở đây: report/report.pdf dựng bằng `python -m src.reporting.build_latex` (template LaTeX của UIT). Đồng thời cập nhật các bảng trong README.md (giữa <!-- T:... --> và <!-- /T -->).

| Hàm / lớp | Làm gì |
|---|---|
| `table` | Mọi dòng bảng của file; `đường_dẫn#k`: chỉ bảng thứ k (file có nhiều bảng, ví dụ results/OWNERS.md). |
| `value` | {{V:file.json:khóa.khóa}}: một số trong JSON, 4 chữ số thập phân (chỉ số danh sách viết bằng số, ví dụ test_macro_f1_seeds.0). |
| `captioned` | {{T:bảng.md}}: bảng và dòng tên bảng. Tên mặc định là dòng tiêu đề (#...) gần nhất phía trên bảng trong file nguồn. |
| `render` | {{T:bảng.md}} (thiếu file là lỗi), {{T?:bảng.md}} (thiếu file thì in PENDING), {{V:file.json:khóa}}, {{N:file.csv}}, {{C:bảng.md/regex}}, {{IF?:file1,file2/chữ}}. |
| `refresh_readme` | Cập nhật các bảng trong README nằm giữa cặp chú thích <!-- T:đường_dẫn --> ... <!-- /T --> bằng bảng mới nhất trong results/. |
| `main` | Dựng report.md và report.docx từ file mẫu, rồi cập nhật bảng trong README.md. |

### `src/reporting/fig_ideas.py`

9 hình "ý tưởng" cho phần phương pháp của slide: results/figures/idea_<phương pháp>.png.

| Hàm / lớp | Làm gì |
|---|---|
| `_save` | Lưu hình thành results/figures/idea_<tên>.png rồi đóng hình. |
| `_train` | (chỉ số ảnh, nhãn) của tập train. |
| `_sample` | Ảnh train vàng điển hình của lớp `label` (mặc định Sagor Kola), 256×256 RGB, dùng chung cho mọi hình: ảnh có tỉ lệ điểm vàng (H 18–34, S > 110, V > 120) trừ 3 lần tỉ lệ điểm tối (V < 70: vết đen, quả quá chín) lớn nhất. |
| `_box` | Vẽ một ô bo góc có chữ ở giữa. |
| `_arrow` | Vẽ mũi tên từ điểm p đến điểm q. |
| `_canvas` | Tạo khung vẽ sơ đồ không trục, tọa độ từ 0 đến 1. |
| `_image` | Vẽ ảnh vuông vào khoảng [x0, x1] của canvas w_in × h_in inch, giữ tỉ lệ, tâm theo chiều dọc ở yc. |
| `idea_color` | Vẽ hình ý tưởng đặc trưng màu: ảnh xáo trộn, histogram H, S và 3 màu chủ đạo. |
| `_moments_train` | Trả trung bình H và S (đã chuẩn hóa) cùng nhãn của các ảnh train. |
| `_axes_hs` | Đặt tên hai trục trung bình H và trung bình S. |
| `idea_knn` | Vẽ hình ý tưởng KNN trên ảnh train thật với k và độ đo đã chốt. |
| `idea_lenet` | Vẽ sơ đồ các khối của LeNet. |
| `idea_edge` | Vẽ đáp ứng của 4 toán tử cạnh trên một ảnh. |
| `idea_hog` | Vẽ các bước HOG: ảnh xám, độ lớn gradient và hướng cạnh từng ô. |
| `idea_linear` | Vẽ biên quyết định và xác suất của Logistic Regression giữa hai lớp trên 2 đặc trưng màu. |
| `idea_transfer` | Vẽ sơ đồ transfer learning: thân VGG16 đóng băng và phần đầu mới. |
| `idea_segment` | Ngưỡng toàn cục và Otsu (bài giảng) trên ảnh xám của ảnh mẫu, rồi mask nhóm dùng (Otsu trên khoảng cách màu Lab tới màu nền + hậu xử lý). Mask lấy thẳng từ src/core/segmentation.py; ngưỡng Otsu tính như otsu_gray (ảnh xám làm mờ Gauss 5×5). |
| `idea_fusion` | Ghép đặc trưng như trad_fusion (src/models/traditional.py: BlockScaler): z-score từng chiều, mỗi phần nhân 1/√d rồi nối. Cột phải: phần đóng góp kỳ vọng của mỗi phần vào bình phương khoảng cách (sau z-score mỗi chiều có phương sai 1, nên một phần d chiều góp khoảng d; chia √d thì mỗi phần góp khoảng 1). Số chiều tính từ params (HS_BINS, HOG), không đọc kết quả thí nghiệm. |
| `main` | Vẽ các hình ý tưởng (tất cả, hoặc theo --only). |

### `src/reporting/fig_overview.py`

Hình dùng trong báo cáo và slide:

| Hàm / lớp | Làm gì |
|---|---|
| `problem_io` | Vẽ hình phát biểu bài toán: ảnh vào, mô hình, xác suất 4 lớp và nhãn ra. |
| `_box` | Vẽ một ô bo góc có chữ ở giữa. |
| `_arrow` | Vẽ mũi tên từ điểm p đến điểm q. |
| `method_overview` | Vẽ sơ đồ hai hướng giải quyết: truyền thống và học sâu. |
| `confusion_all` | Vẽ ma trận nhầm lẫn trên test của 6 mô hình trong một hình. |
| `main` | Vẽ cả ba hình tổng quan. |

### `src/reporting/md2docx.py`

Chuyển báo cáo Markdown (report/report.md) sang Word (report/report.docx).

| Hàm / lớp | Làm gì |
|---|---|
| `add_inline` | Thêm văn bản vào đoạn Word, giữ định dạng đậm, nghiêng, code và liên kết kiểu Markdown. |
| `shade` | Tô màu nền một ô bảng Word. |
| `_section` | Mở một section mới, trang ngang hoặc trang dọc (dùng cho bảng nhiều cột). |
| `add_table` | `caption`: (số bảng, tên) in phía trên bảng, như bản PDF. |
| `page_number_footer` | Số trang canh giữa ở chân trang. |
| `add_cover` | Trang bìa: '# ' là tên đề tài, '## ' là dòng lớn, bảng là danh sách thành viên, dòng khác canh giữa. |
| `convert` | Chuyển file báo cáo Markdown thành file Word. |
| `main` | Đọc đường dẫn nguồn, đích từ dòng lệnh rồi chuyển sang Word. |

### `src/reporting/pptx_builder.py`

Dựng file .pptx từ danh sách slide mô tả bằng dict (dùng bởi src.reporting.slides.build).

| Hàm / lớp | Làm gì |
|---|---|
| `md_rows` | Trả các hàng của bảng từ file markdown hoặc từ list có sẵn, có thể giới hạn số hàng. |
| `_text` | Ghi các gạch đầu dòng (có cấp, có chữ đậm) vào khung chữ. |
| `_picture` | Hình giữ tỉ lệ, vừa khung w_max × h_max, canh giữa theo chiều ngang. |
| `_table` | Thêm bảng vào slide, chia bề rộng cột và chọn cỡ chữ theo nội dung. |
| `_links` | Tài liệu tham khảo ở góc dưới bên phải (trái số trang), bấm được; url None: không có bản trực tuyến. |
| `_blocks` | Khối bo góc như block của bản Beamer: khung nền nhạt chứa các ý, dải tiêu đề màu đậm ở trên. |
| `build` | Dựng file .pptx từ danh sách slide. |

### `src/reporting/script.py`

Kịch bản thuyết trình docs/kich-ban-thuyet-trinh.md, sinh từ cùng danh sách slide với bộ slide (gọi bởi src.reporting.slides.build; kiểm bằng python -m tests.test_script).

| Hàm / lớp | Làm gì |
|---|---|
| `n_tieng` | Số tiếng khi đọc (ước lượng): mỗi cụm chữ một tiếng, mỗi chữ số một tiếng ("0.9913" = 5); bỏ chỉ dẫn thao tác trong [ ]. |
| `spoken` | Toàn bộ lời nói của một trang (để kiểm giới hạn): lời nói + câu chuyển người. |
| `limit` | Số tiếng tối đa được nói trên một trang, tính theo số giây của trang. |
| `pages_of` | Số trang PDF của từng slide chính: mỗi phần có thêm một trang tiêu đề phần đứng trước slide đầu của phần. |
| `code_ref` | `file:dòng` (`đoạn code`) của dòng đầu tiên định nghĩa (tên ở đầu dòng) hoặc chứa đoạn code. |
| `value` | Giá trị cho {{v:...}} (results/) hoặc {{p:...}} (src/params.py). |
| `fill` | Thay các chỗ {{...}} trong văn bản bằng giá trị, vị trí trong code, số trang và số trang phụ lục. |
| `scale_table` | Lập bảng markdown về thang giá trị đầu vào của từng thành phần và nơi trong code. |
| `write_script` | Ghi kịch bản; main: slide chính (đã thay {PL:...}), extra: slide phụ lục (để thay {{PL:...}} trong phần cố định). |

### `src/reporting/slides/appendix.py`

Slide phụ lục cho bộ slide chính (src.reporting.slides.build), đứng sau các trang backup() viết tay của từng người. Mọi bảng và số đọc từ results/ (không gõ tay số); mỗi thí nghiệm một slide hình (results/figures/<mã>_*.png) và một slide cho mỗi bảng results/<mã>/table*.md, trừ các bảng đã có ở nơi khác (IN_BACKUP). Tiêu đề dùng nhãn tiếng Việt; mã thí nghiệm và đường dẫn chỉ ở ghi chú.

| Hàm / lớp | Làm gì |
|---|---|
| `_natural` | Đổi một số cụm từ trong bảng, tiêu đề sang cách viết tự nhiên theo danh sách NATURAL. |
| `_head` | Dòng tiêu đề "### ..." của một bảng markdown trong results/. |
| `_rows` | Bảng markdown trong results/ với tên tự nhiên; bỏ cột DROP_COLS và cột trống. |
| `_exp_slides` | Slide hình rồi slide bảng của một thí nghiệm; slide đầu mang khóa = mã thí nghiệm. |
| `detail_slides` | Thí nghiệm kiểm chứng của từng phần, cấu hình truyền thống đã chốt, độ bền trên test (ví dụ ảnh, bảng đủ 6 mô hình). |
| `error_all_slides` | Hình đủ mọi ảnh sai của mô hình có hơn 6 ảnh sai (results/figures/errors_<mô hình>_all.png, do error_figs sinh); thiếu file thì bỏ qua. |
| `new_exp_slides` | Slide của các lưới bổ sung: mỗi bảng results/<mã>/table*.md một slide. |
| `appendix_slides` | Ví dụ độ đo, Version 1 hay Version 2, các bảng của lưới chính, ảnh lỗi gộp. |

### `src/reporting/slides/build.py`

Dựng slide trình bày và kịch bản thuyết trình từ một danh sách slide duy nhất:

| Hàm / lớp | Làm gì |
|---|---|
| `main_slides` | Trả các slide phần chính, đã gán người nói, số giây, cỡ hình lỗi và tài liệu tham khảo. |
| `_subst` | Thay "{PL:khóa}" bằng "PL k" trong mọi chuỗi (đệ quy qua list, tuple, dict). Khóa không có thì báo lỗi. |
| `submit_slides` | Bản nộp: chỉ các trang chính, không ghi chú (notes, why, handoff). |
| `all_slides` | Trả hai danh sách: slide chính và slide phụ lục (đã đánh số PL). |
| `main` | Dựng bộ slide pptx, Beamer, bản nộp và kịch bản thuyết trình. |

### `src/reporting/slides/common.py`

Slide phần chung (người nói theo từng slide: SPEAKER; không tính vào khối lượng của ai): mở đầu, bài toán, tổng quan phương pháp, điểm khác biệt, dataset, độ đo, so sánh 6 mô hình, độ bền, demo, nhận xét, kết luận, tài liệu tham khảo; backup() là trang dự phòng cho phụ lục. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự. Số đọc từ results/ (trường src); số gõ tay chỉ là số nguyên. Lời viết theo số liệu nào thì có assert ở đó, số đổi thì dừng để sửa lời. Tài liệu ở góc slide: trường refs (khóa của refs.REFS).

| Hàm / lớp | Làm gì |
|---|---|
| `_own` | Gán phần "chung" và người nói cho từng slide. |
| `_items` | Tạo danh sách itemize LaTeX từ các chuỗi. |
| `_groups` | Từ [(tiêu đề, [ý])]: trường tex cho bản Beamer (các khối bo góc xếp dọc, hoặc hai cột có tiêu đề gạch chân) và trường blocks cho bản pptx (cols: đặt cạnh nhau). |
| `intro` | Bìa, nội dung, lý do, phát biểu, phạm vi, minh họa, tổng quan phương pháp. |
| `differences` | Điểm khác biệt giữa các phương pháp (phiếu chấm mục 3). |
| `_mean` | "0.9992 ± 0.0009" → "0.9992". |
| `_leak` | Accuracy của histogram HSV + KNN khi (a) tăng cường rồi chia, (b) chia rồi tăng cường phần train. |
| `data_metrics` | Dataset (nguồn, phiên bản, rò rỉ khi tăng cường trước khi chia; chia tập), độ đo. |
| `closing` | So sánh 6 mô hình, ma trận nhầm lẫn, độ bền, demo, nhận xét, kết luận, tài liệu, cảm ơn. |
| `backup` | Trang dự phòng (phụ lục): khác gì với bài báo dùng cùng bộ dữ liệu. |

### `src/reporting/slides/helpers.py`

Hằng số và hàm đọc kết quả dùng chung cho mọi file slide (j, dicts, table, have, f4, ...).

| Hàm / lớp | Làm gì |
|---|---|
| `j` | Đọc một file JSON trong results/. |
| `ref` | "[k]" của tài liệu đầu tiên chứa một trong `words` ở mục 7.1 của report/report_template.md. |
| `crop` | Bản cắt của results/figures/<name>.png (hoặc của file src) để hình to hơn trên slide: các vùng (trái, trên, phải, dưới) theo pixel, cùng bề rộng, ghép dọc theo thứ tự. Ghi slides/figures/<name>_cat.png (không ghi gì vào results/). |
| `have` | File kết quả đã có chưa (đường dẫn tương đối trong results/). |
| `f4` | Định dạng số với 4 chữ số thập phân. |
| `num` | Tham số (lr, C) như cách ghi trong lệnh huấn luyện: 1e-3 thay cho 0.001; số khác giữ dạng ngắn. |
| `dicts` | Các hàng của một bảng markdown trong results/, mỗi hàng là một dict theo tên cột. |
| `table` | Bảng markdown trong results/: giữ các cột `cols`, các hàng thỏa `keep`, đổi tên cột theo `rename`. |
| `rule_row` | Hàng quyết định chính của một thí nghiệm bổ sung truyền thống (table_rule.md): cấu hình ghép nếu có, CV mới cao nhất. |
| `split_rows` | Số ảnh từng lớp trong train, val, test (đọc từ data/splits/). |
| `fin` | Trả kết quả test đã lưu của một mô hình. |
| `n_test` | Số ảnh test, tính từ ma trận nhầm lẫn của một mô hình. |
| `errors` | Các dòng của results/final/errors.csv cho một mô hình (ảnh test bị đoán sai), xếp theo prob_pred giảm dần. |
| `err_pairs` | [(lớp thật → lớp đoán, số ảnh)] của một mô hình, nhiều nhất trước. |
| `err_name` | Trả tên file ảnh (không đuôi) của một dòng lỗi. |
| `selected` | Trả cấu hình truyền thống đã chốt theo khóa mô hình. |
| `cm_example` | Hàng Bangla Kola trong ma trận nhầm lẫn của VGG16 trên test, đọc theo tỉ lệ hàng (slide phụ lục). Trả về câu thường. |

### `src/reporting/slides/refs.py`

Tài liệu tham khảo in ở góc dưới bên phải mỗi slide (trường links): bảng tài liệu REFS; slide khai khóa ở trường refs (slide phụ lục tự sinh lấy khóa từ APPENDIX, xem appendix._exp_slides).

| Hàm / lớp | Làm gì |
|---|---|
| `link` | (nhãn "[k] Tác giả (năm), nội dung", link). |
| `add_refs` | Gắn trường links cho mọi slide có trường refs (các khóa của REFS cách nhau bằng dấu cách). |

### `notebooks/build_notebooks.py`

Dựng 4 notebook (chưa chạy, chưa có output) trong notebooks/. Chạy từ gốc repo: PYTHONUTF8=1 .venv/Scripts/python notebooks/build_notebooks.py Notebook chỉ hiển thị kết quả đã lưu trong results/ và chạy lại nhanh vài con số bằng hàm lõi (không ghi vào results/).

| Hàm / lớp | Làm gì |
|---|---|
| `md` | Tạo một ô markdown của notebook. |
| `code` | Tạo một ô code của notebook. |
| `head` | Tạo ô tiêu đề notebook: tên phần, người làm, chủ đề bài giảng và danh sách thí nghiệm. |
| `section` | Tạo hai ô của một thí nghiệm: câu hỏi, rồi code hiện bảng và hình đã lưu. |
| `build` | Ghép tiêu đề, ô chuẩn bị, các mục thí nghiệm và phần tái lập nhanh thành một file notebook. |

### `scripts/cau_truc_code.py`

Sinh docs/cau-truc-code.md: mỗi file code có những hàm, lớp nào và chúng làm gì (lấy từ docstring).

| Hàm / lớp | Làm gì |
|---|---|
| `exp_code` | Tên thí nghiệm nếu hàm có decorator @experiment("tên", ...), ngược lại None. |
| `rows_of` | Các dòng (tên, mô tả) của hàm và lớp cấp module, kèm phương thức public có docstring. |
| `sh_doc` | Mô tả của file .sh: các dòng chú thích liền nhau ngay sau dòng #!. |
| `main` | Đọc mọi file .py và .sh do git quản lý, nhóm theo người, ghi docs/cau-truc-code.md. |

### `scripts/download_data.sh`

Tải ảnh BananaImageBD (phần phân loại giống) từ Mendeley Data, kiểm tra SHA-256 và sắp xếp vào thư mục theo lớp với tên snake_case. bash scripts/download_data.sh             # ảnh gốc -> data/raw/<lớp>/

### `scripts/run_all.sh`

Chạy lại toàn bộ thí nghiệm của đồ án theo người phụ trách. Mỗi phần là một danh sách bước có thứ tự (STEPS trong src/experiments/<người>/__main__.py); mỗi bước chạy trong một tiến trình riêng, log vào logs/.  bash scripts/run_all.sh                    # thứ tự chuẩn (xem phần "Thứ tự chuẩn" cuối file và README) bash scripts/run_all.sh khoa chung-sau     # chỉ vài phần python -m src.run --who khoa --dry-run     # xem trước các bước của một phần, không chạy python -m src.run --list                   # mọi mã thí nghiệm, chủ, module Các phần: chung-truoc (môi trường, chia dữ liệu, rò rỉ dữ liệu khi tăng cường trước khi chia) | thaiduy (phần 1) | quocduy (phần 2) | khoa (phần 3, CNN) | chung-sau (gộp lưới chính, đánh giá cuối, bộ kiểm tra khó, báo cáo, slide). Mỗi người chỉ ghi vào thư mục kết quả của mình (results/OWNERS.md), nhưng có đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong OWNERS.md, ví dụ chọn theo CV hay theo test của quocduy đọc results/luoi_chinh/records/mau.json của thaiduy): chạy song song trên ba máy chỉ đúng khi các kết quả đó đã có sẵn (đã commit); chạy lại toàn bộ thì giữ thứ tự mặc định. FRESH=1 bash scripts/run_all.sh    # xóa data/cache/ trước (rút lại toàn bộ đặc trưng) RETRAIN=1 bash scripts/run_all.sh  # xóa checkpoints/ trước (huấn luyện lại mọi CNN từ đầu) SKIP_DONE=1 bash scripts/run_all.sh chung-sau   # bộ kiểm tra khó: bỏ qua cấu hình đã có kết quả (chạy tiếp sau khi bị ngắt)  Trọng số CNN đã huấn luyện có sẵn trong checkpoints/<run>/best.keras (các run LeNet cơ sở và các ô được chọn ở các lưới CNN 3 seed, cả 3 seed; VGG16 chỉ run được chọn seed 42, vì mỗi file ~99 MiB), nên mặc định các bước huấn luyện không chạy lại: mỗi lệnh train (luôn kèm --resume) nạp trọng số đã lưu rồi chấm lại; run VGG16 thiếu best.keras sẽ được huấn luyện lại.  Yêu cầu: đã cài thư viện (bash scripts/setup_env.sh) và có ảnh trong data/raw/ (có sẵn trong repo; tải lại từ nguồn bằng bash scripts/download_data.sh).

### `scripts/setup_env.sh`

Cài các thư viện cần cho đồ án (máy chỉ có CPU).

### `tests/test_equivalence.py`

Kiểm tra tương đương: code hiện tại phải cho đúng kết quả đã lưu. Không huấn luyện: chỉ tính đặc trưng và chạy demo trên mô hình truyền thống đã lưu; không ghi gì vào results/.

| Hàm / lớp | Làm gì |
|---|---|
| `eight_images` | Lấy 8 ảnh cố định (2 ảnh mỗi lớp). |
| `t1_features` | Tính mọi đặc trưng trên 8 ảnh cố định. |
| `t2_cache_names` | Tên file cache mà các bộ đặc trưng đơn của lưới chính đọc (qua đúng đường gọi của lưới); trượt cache là lỗi, không tính lại. |
| `check` | Báo AssertionError kèm thông điệp nếu điều kiện sai. |
| lớp `Skip` | Bài không chạy được trên máy này (thiếu bản đối chứng) hoặc bị bỏ qua có lý do: in "bỏ qua", không tính là lỗi. |
| `T1` | Kiểm tra đặc trưng tính lại trùng từng bit với bản golden. |
| `T2` | Kiểm tra tên file cache của lưới chính không đổi và có trong data/cache/. |
| `T10` | Kiểm tra demo cho đúng điểm test đã ghi của mô hình truyền thống. |
| `_savez_fixed` | Như np.savez nhưng ngày giờ trong zip cố định, để sinh lại golden cho file giống hệt từng byte. |
| `make_golden` | Sinh lại các file golden. |
| `main` | Chạy các bài kiểm tra được chọn, thoát mã 1 nếu có bài không qua. |

### `tests/test_exp_grid.py`

Kiểm tra nhanh src/experiments/chung/grid.py (assert thuần): python -m tests.test_exp_grid

| Hàm / lớp | Làm gì |
|---|---|
| `rec` | Tạo một bản ghi kết quả giả để thử các hàm của lưới. |

### `tests/test_new_grids.py`

Kiểm tra code lưới bổ sung không huấn luyện, không đọc kết quả thật để chọn (assert thuần): python -m tests.test_new_grids

| Hàm / lớp | Làm gì |
|---|---|
| `n` | Đếm tổng số cấu hình của danh sách việc. |
| `run_name` | Như src.models.cnn.train.run_name trên danh sách tham số. |

### `tests/test_params.py`

Kiểm tra src/params.py khớp với các giá trị còn nằm trong thân hàm (assert thuần): python -m tests.test_params

| Hàm / lớp | Làm gì |
|---|---|
| `d` | Trả giá trị mặc định của một tham số hàm. |
| `sc` | Trả các cặp (độ đo, chuẩn hóa) KNN mà lưới sinh ra. |

### `tests/test_registry.py`

T11: kiểm tra registry thí nghiệm (assert thuần): python -m tests.test_registry

### `tests/test_report.py`

Kiểm tra báo cáo (assert thuần, không chạy thí nghiệm): python -m tests.test_report

| Hàm / lớp | Làm gì |
|---|---|
| `nums_of` | Trả tập các số 4 chữ số thập phân có trong một file kết quả. |
| `pool_of` | Gom các số từ mọi file kết quả được nhắc đường dẫn trong một mục báo cáo. |

### `tests/test_script.py`

Kiểm tra kịch bản thuyết trình docs/kich-ban-thuyet-trinh.md: python -m tests.test_script

| Hàm / lớp | Làm gì |
|---|---|
| `blocks` | {số trang: đoạn markdown của trang đó} trong mục 2. |
| `main` | Kiểm tra kịch bản thuyết trình khớp bộ slide, số liệu, thời lượng và từ ngữ. |

### `tests/test_slides.py`

Kiểm tra bộ slide: python -m tests.test_slides

| Hàm / lớp | Làm gì |
|---|---|
| `lines` | Các dòng chữ hiện trên slide (không gồm notes, why, handoff: chỉ in ở trang ghi chú); mỗi hàng bảng là một dòng. |
| `visible` | Trả toàn bộ chữ người xem thấy trên một slide. |
| `n_words` | Số chữ nhìn thấy (cụm có chữ hoặc số), bỏ lệnh LaTeX. |
| `spoken_all` | Lời nói (notes, câu chuyển người) và lý giải (why). |
| `pool` | Mọi giá trị số (dạng 4 chữ số thập phân, bỏ dấu) trong các file nguồn. |
| `unsourced` | Số 4 chữ số không có trong nguồn và không phải hiệu của hai số có nguồn in cùng dòng. |
| `main` | Kiểm tra số trang, cấu trúc, số liệu và từ ngữ của bộ slide. |

### `tests/test_smoke.py`

T9: import mọi module của src/ và app/core.py, chạy `--help` cho mọi module có argparse (assert thuần): python -m tests.test_smoke

| Hàm / lớp | Làm gì |
|---|---|
| `help_` | Chạy một module với --help và trả kết quả tiến trình. |


## Phần của Nguyễn Thái Duy: đặc trưng màu, đặc trưng cạnh, phân đoạn, các thí nghiệm KNN

### `src/core/preprocess.py`

Tiền xử lý vùng ảnh cho lưới vùng ảnh (core.transforms.region). Mọi hàm nhận và trả về ảnh RGB uint8 256×256.

| Hàm / lớp | Làm gì |
|---|---|
| `flatten_background` | Giữ quả chuối (mask, viền làm mềm), phần còn lại tô màu trắng phẳng. |
| `crop_to_object` | Cắt theo khung bao của mask, thêm lề, đệm nền trắng thành hình vuông, resize về kích thước ban đầu. Nếu mask rỗng hoặc quá nhỏ (phân đoạn hỏng) thì giữ nguyên ảnh. |

### `src/core/segmentation.py`

Các phương pháp phân đoạn tách quả chuối khỏi nền (báo cáo mục 5.5.4): ngưỡng toàn cục, Otsu, ngưỡng thích nghi, k-means. Mọi hàm nhận ảnh RGB uint8 và trả về mask uint8 (255 = chuối). all_masks(): mask của mô hình nhìn quả hay nhìn nền, lưới vùng ảnh và phân tích lỗi (banana_mask), cache trong data/cache/.

| Hàm / lớp | Làm gì |
|---|---|
| `_fg_is_minority_on_border` | Quy ước chọn phía 'vật': nền là phía chiếm đa số trên viền ảnh (quả chuối nằm giữa ảnh). |
| `global_threshold` | Ngưỡng toàn cục cố định trên ảnh xám. |
| `otsu_gray` | Otsu trên ảnh xám (tự chọn ngưỡng tối đa hóa phương sai giữa hai lớp). |
| `adaptive` | Ngưỡng thích nghi: ngưỡng của mỗi điểm = trung bình Gauss vùng lân cận block×block trừ c. |
| `kmeans_color` | Gom cụm k-means (k=2) trên màu Lab của từng điểm ảnh; cụm chiếm đa số trên viền là nền. |
| `otsu_color_distance` | Otsu trên khoảng cách màu tới nền: lấy màu Lab trung vị của viền ảnh làm màu nền, tính khoảng cách Euclidean của từng điểm ảnh tới màu đó rồi tách ngưỡng bằng Otsu. |
| `clean` | Hậu xử lý: đóng/mở hình thái, giữ thành phần liên thông lớn nhất, lấp lỗ. |
| `banana_mask` | Mask dùng cho mô hình nhìn quả hay nhìn nền: Otsu trên khoảng cách màu tới nền + hậu xử lý (phương pháp được chọn ở thí nghiệm so các cách tách nền). |
| `_mask_chunk` | Tạo mask cho một nhóm ảnh bằng hàm phân đoạn fn (dùng khi chạy song song). |
| `all_masks` | Mask banana_mask của toàn bộ ảnh 256×256, cache data/cache/masks_256.npy. |

### `src/features/color.py`

Đặc trưng màu: histogram RGB, histogram HSV, histogram H-S, moment màu, màu chủ đạo (k-means) và Color Coherence Vector.

| Hàm / lớp | Làm gì |
|---|---|
| `rgb_hist` | Histogram từng kênh R, G, B (mỗi kênh `bins` bin), mỗi kênh chuẩn hóa tổng = 1. |
| `hsv_hist` | Histogram 3 chiều trên HSV (OpenCV: H∈[0,180), S,V∈[0,256)), chuẩn hóa tổng = 1. |
| `hs_hist` | Histogram 2 chiều chỉ dùng H và S (bỏ kênh độ sáng V). |
| `color_moments` | Moment màu trên HSV: mean, std, skewness của từng kênh (9 chiều). |
| `dominant_colors` | Màu chủ đạo: k-means (k=3) trên điểm ảnh RGB của ảnh thu nhỏ; mỗi cụm cho (tỉ lệ, R, G, B), sắp theo tỉ lệ giảm dần -> 4k chiều. |
| `_quantize` | Làm mờ (nếu chọn) rồi lượng tử hóa mỗi kênh, trả ảnh chỉ số màu. |
| `quant_hist` | Histogram trên cùng mức lượng tử hóa với CCV (n_levels^3 màu) để so sánh công bằng. |
| `ccv` | Color Coherence Vector: với mỗi màu lượng tử, đếm số điểm ảnh 'liên kết' (thuộc vùng liên thông 8 hướng có diện tích >= tau) và 'không liên kết'. Vector 2·n_levels^3 chiều. |

### `src/features/edge.py`

Đặc trưng cạnh: gradient bằng Roberts, Prewitt, Sobel, Laplacian; vector đặc trưng là tổng độ lớn gradient theo từng hàng và từng cột của ảnh 256×256 (512 chiều).

| Hàm / lớp | Làm gì |
|---|---|
| `gradient_magnitude` | Độ lớn gradient của ảnh xám (float32). Laplacian: lấy trị tuyệt đối đạo hàm bậc hai. |
| `edge_vector` | Đặc trưng cạnh 512 chiều: tổng độ lớn gradient theo từng hàng và từng cột của ảnh xám 256×256. |

### `src/experiments/thaiduy/__main__.py`

Các bước của Nguyễn Thái Duy (phần 1: màu, toán tử cạnh, KNN, phân đoạn), theo thứ tự chạy: python -m src.run --who thaiduy (hoặc python -m src.experiments.thaiduy).

### `src/experiments/thaiduy/color.py`

Thí nghiệm đặc trưng các thí nghiệm đặc trưng màu (mục 6.2 của kế hoạch). 5-fold CV trên train+val; phép biến đổi chỉ áp lên fold giữ lại.

| Hàm / lớp | Làm gì |
|---|---|
| **`mau_xao_tron`** | Xáo trộn ảnh theo lưới 4×4 làm các đặc trưng sụt bao nhiêu; ghi vào results/mau_xao_tron/. |
| **`mau_do_sang`** | Đổi độ sáng (kênh V) ảnh hưởng đến các histogram màu thế nào; ghi vào results/mau_do_sang/. |
| **`mau_so_bin`** | Số bin của histogram ảnh hưởng thế nào; ghi vào results/mau_so_bin/. |
| **`mau_so_sanh`** | Đặc trưng màu nào tốt nhất về macro-F1, số chiều và thời gian; ghi vào results/mau_so_sanh/. |
| **`mau_ccv`** | CCV có hơn histogram cùng 64 màu không; ghi vào results/mau_ccv/. |
| **`mau_anh_xam`** | Bỏ thông tin màu (ảnh xám) thì điểm sụt bao nhiêu; ghi vào results/mau_anh_xam/. |
| `main` | Chạy các thí nghiệm màu được chọn từ dòng lệnh. |

### `src/experiments/thaiduy/color_grid.py`

Lưới chính trên họ màu: mọi đặc trưng màu × mọi cấu hình KNN và LogReg (5-fold CV). Ghi results/luoi_chinh/records/mau.json.

| Hàm / lớp | Làm gì |
|---|---|
| **`luoi_chinh_mau`** | Mọi cấu hình KNN, Logistic Regression trên đặc trưng màu đạt macro-F1 bao nhiêu; ghi vào results/luoi_chinh/records/mau.json. |
| `main` | Chạy lưới chính họ màu từ dòng lệnh. |

### `src/experiments/thaiduy/edge.py`

Thí nghiệm toán tử cạnh và nhiễu (mục 6.3 của kế hoạch). 5-fold CV trên train+val; phép biến đổi chỉ áp lên fold giữ lại.

| Hàm / lớp | Làm gì |
|---|---|
| **`canh_nhieu`** | Toán tử cạnh nào chịu nhiễu Gauss tốt nhất; ghi vào results/canh_nhieu/. |
| `main` | Chạy thí nghiệm cạnh và nhiễu từ dòng lệnh. |

### `src/experiments/thaiduy/edge_grid.py`

Lưới chính trên họ cạnh: 4 toán tử cạnh × mọi cấu hình KNN và LogReg (5-fold CV). Ghi results/luoi_chinh/records/canh.json.

| Hàm / lớp | Làm gì |
|---|---|
| **`luoi_chinh_canh`** | Mọi cấu hình KNN, Logistic Regression trên 4 toán tử cạnh đạt macro-F1 bao nhiêu; ghi vào results/luoi_chinh/records/canh.json. |
| `main` | Chạy lưới chính họ cạnh từ dòng lệnh. |

### `src/experiments/thaiduy/grid.py`

Lưới bổ sung của Nguyễn Thái Duy (phần 1: màu, toán tử cạnh, KNN, phân đoạn). Chỉ chạy khi gọi tên hoặc `python -m src.run --who thaiduy --new`.

| Hàm / lớp | Làm gì |
|---|---|
| `f4` | Định dạng macro-F1 ± độ lệch chuẩn của một bản ghi với 4 chữ số thập phân. |
| `luoi_vung_anh_sets` | 11 đặc trưng đơn + 6 cặp màu + HOG của lưới chính. |
| `luoi_vung_anh_tasks` | Tạo danh sách việc: mỗi bộ đặc trưng trên từng kiểu vùng ảnh. |
| **`luoi_vung_anh`** | Tách nền hoặc cắt theo quả có giúp hơn dùng toàn ảnh không; ghi vào results/luoi_vung_anh/. |
| `bins_name` | Tạo tên hiển thị của một histogram kèm số bin. |
| `luoi_so_bin_tasks` | Biến thể mới truyền bins tường minh (khóa cache mới); mức mặc định (= lưới chính, tham số rỗng) không chạy lại. |
| **`luoi_so_bin`** | Số bin histogram nào tốt nhất với từng bộ phân lớp; ghi vào results/luoi_so_bin/. |
| `luoi_ccv_variants` | [(tên, tham số, có sẵn ở lưới chính)]; biến thể mặc định (= lưới chính) không chạy lại. |
| `luoi_ccv_tasks` | Tạo danh sách việc cho các biến thể màu chủ đạo và CCV mới, riêng và ghép HOG. |
| **`luoi_ccv`** | Tham số màu chủ đạo và CCV nào tốt nhất; ghi vào results/luoi_ccv/, thay cấu hình đã chốt nếu đạt quy tắc. |
| `main` | Chạy các lưới bổ sung được chọn từ dòng lệnh. |

### `src/experiments/thaiduy/knn.py`

Thí nghiệm các thí nghiệm KNN (mục 6.4 của kế hoạch). 5-fold CV trên train+val. Thời gian phân lớp và Logistic Regression so với KNN ở src.experiments.quocduy.linear.

| Hàm / lớp | Làm gì |
|---|---|
| **`knn_chon_k`** | KNN chọn k bằng bao nhiêu thì tốt, so với k = số lớp + 1; ghi vào results/knn_chon_k/. |
| `neighbor_rank_agreement` | Sau khi chuẩn hóa về vector đơn vị: tỉ lệ điểm truy vấn mà danh sách k láng giềng theo Euclidean trùng (đúng thứ tự) với danh sách theo cosine. |
| **`knn_khoang_cach`** | Độ đo khoảng cách và cách chuẩn hóa ảnh hưởng đến KNN thế nào; ghi vào results/knn_khoang_cach/. |
| **`knn_binh_chon`** | Bình chọn đa số hay ưu tiên điểm gần tốt hơn, nhất là với lớp ít ảnh; ghi vào results/knn_binh_chon/. |
| **`knn_tim_lang_gieng`** | Brute Force, K-D Tree, Ball Tree nhanh chậm ra sao và có cùng kết quả không; ghi vào results/knn_tim_lang_gieng/. |
| `main` | Chạy các thí nghiệm KNN được chọn từ dòng lệnh. |

### `src/experiments/thaiduy/segment.py`

Thí nghiệm phân đoạn tách nền tách nền và thiên lệch nền.

| Hàm / lớp | Làm gì |
|---|---|
| **`tach_nen`** | Phương pháp phân đoạn nào tách quả chuối khỏi nền tốt; ghi vào results/tach_nen/. |
| **`thien_lech_nen`** | Mô hình dùng đặc trưng thủ công dựa vào quả chuối hay vào nền; ghi vào results/thien_lech_nen/. |
| `main` | Chạy các thí nghiệm phân đoạn được chọn từ dòng lệnh. |

### `src/reporting/slides/thaiduy.py`

Slide phần riêng của Nguyễn Thái Duy (phần 1): đặc trưng màu, toán tử cạnh, KNN, phân đoạn (tách nền); mô hình cuối trad_color, trad_edge. methods(), experiments(): trang chính, build.PARTS ghép theo thứ tự; backup(): trang dự phòng khi thầy hỏi (phụ lục). Cấu hình trên slide đọc từ src/params.py, số từ results/. Mỗi assert giữ cho câu chữ viết tay khớp kết quả: chạy lại thí nghiệm mà lệch thì báo ở đây.

| Hàm / lớp | Làm gì |
|---|---|
| `_pct` | Tỉ lệ 0-1 của bảng nguồn (3 chữ số thập phân) thành phần trăm, để slide không có số 3 chữ số thập phân. |
| `_m` | Ô "0.9848 ± 0.0064 (k=1, ...)" của bảng lưới: chỉ giữ "trung bình ± độ lệch chuẩn". |
| `_f` | Số đầu của một ô bảng dạng "0.9550 ± 0.0147". |
| `_by` | Bảng markdown trong results/ thành {giá trị cột `col`: hàng}. |
| `_test` | Dòng kết quả test của một mô hình, đặt ở đầu trang "đánh giá trên test và phân tích lỗi". |
| `methods` | Đặc trưng màu, toán tử cạnh, KNN, phân đoạn: ý tưởng và cách nhóm áp dụng. |
| `experiments` | Màu và cạnh (chọn trên dev, test, lỗi), phân đoạn (so các cách tách nền, mô hình nhìn quả hay nhìn nền). KNN: số nằm ở trang áp dụng KNN và backup(). |
| `backup` | Trang dự phòng (phụ lục): bảng đầy đủ của các lựa chọn đã rút gọn ở trang chính, theo thứ tự màu, KNN, phân đoạn. |


## Phần của Hoàng Quốc Duy: HOG, các thí nghiệm Logistic Regression, ghép đặc trưng, chọn mô hình

### `src/features/hog.py`

HOG tự cài đặt theo các bước trong bài giảng: resize -> gradient -> histogram hướng theo cell -> chuẩn hóa theo block -> ghép vector. Xử lý theo lô bằng numpy.

| Hàm / lớp | Làm gì |
|---|---|
| `_resize_batch` | Đưa lô ảnh về cùng kích thước, giữ màu hoặc chuyển xám, dạng float32. |
| `hog_cells` | x: (N, H, W, C) float32. Trả về histogram hướng của từng cell: (N, H/cell, W/cell, bins). |
| `hog_from_cells` | Chuẩn hóa histogram của các cell theo block rồi ghép thành vector HOG. |
| `hog_batch` | size = (rộng, cao). Trả về (N, D) float32. |
| `hog_dim` | Tính số chiều vector HOG từ kích thước ảnh, cell, số bin và block. |

### `src/experiments/quocduy/__main__.py`

Các bước của Hoàng Quốc Duy (phần 2: HOG, Logistic Regression, ghép, độ đo), theo thứ tự chạy: python -m src.run --who quocduy (hoặc python -m src.experiments.quocduy).

### `src/experiments/quocduy/grid.py`

Lưới chính trên họ HOG và ghép (ghi results/luoi_chinh/records/{hog,ghep}.json; họ cạnh ở src.experiments.thaiduy.edge_grid).

| Hàm / lớp | Làm gì |
|---|---|
| **`luoi_chinh_hog_ghep`** | Mọi cấu hình KNN, Logistic Regression trên họ HOG và ghép đạt macro-F1 bao nhiêu; ghi vào results/luoi_chinh/records/. |
| `main` | Chạy lưới chính họ HOG và ghép từ dòng lệnh. |

### `src/experiments/quocduy/grid_extra.py`

Lưới bổ sung của Hoàng Quốc Duy (phần 2: HOG, Logistic Regression, ghép đặc trưng, đánh giá và chọn mô hình). Chỉ chạy khi gọi tên hoặc `python -m src.run --who quocduy --new`.

| Hàm / lớp | Làm gì |
|---|---|
| `f4` | Định dạng macro-F1 ± độ lệch chuẩn của một bản ghi với 4 chữ số thập phân. |
| `luoi_c_mo_rong_tasks` | Tạo danh sách việc: Logistic Regression với các giá trị C mở rộng trên mọi bộ đặc trưng lưới chính. |
| **`luoi_c_mo_rong`** | Tăng C vượt biên của lưới chính thì Logistic Regression có tốt hơn không; ghi vào results/luoi_c_mo_rong/. |
| `luoi_ghep_ba_sets` | Liệt kê các bộ ghép màu + cạnh + HOG và cạnh + HOG. |
| `luoi_ghep_ba_tasks` | Tạo danh sách việc của lưới ghép ba phần. |
| **`luoi_ghep_ba`** | Ghép thêm đặc trưng cạnh vào có giúp không; ghi vào results/luoi_ghep_ba/. |
| `hog_part` | Tạo mô tả đặc trưng HOG với kích thước ảnh, cell và số bin cho trước. |
| `hog_name` | Tạo tên hiển thị của một biến thể HOG. |
| `luoi_hog_tasks` | Tạo danh sách việc cho các biến thể HOG chưa có trong lưới chính. |
| **`luoi_hog`** | Tham số HOG nào tốt nhất với từng bộ phân lớp; ghi vào results/luoi_hog/. |
| `main` | Chạy các lưới bổ sung được chọn từ dòng lệnh. |

### `src/experiments/quocduy/imbalance.py`

Accuracy so với macro-F1 và recall từng lớp trên dữ liệu lệch lớp (độ đo của T4). Mô hình truyền thống chấm out-of-fold 5-fold CV trên train+val; CNN (a_lenet, a_vgg16) đọc kết quả val trong results/cnn/.

| Hàm / lớp | Làm gì |
|---|---|
| **`lech_lop`** | Accuracy có che khuất lớp bị nhận kém so với macro-F1 và recall từng lớp không; ghi vào results/lech_lop/. |
| `main` | Chạy thí nghiệm lech_lop từ dòng lệnh. |

### `src/experiments/quocduy/linear.py`

Bộ phân lớp tuyến tính (Logistic Regression): thời gian huấn luyện và dự đoán (thời gian huấn luyện/dự đoán) và Logistic Regression so với KNN (tuyến tính so với KNN).

| Hàm / lớp | Làm gì |
|---|---|
| **`thoi_gian_va_logreg_so_knn`** (thí nghiệm `logreg_so_knn`) | Logistic Regression và KNN: huấn luyện, dự đoán mất bao lâu và ai chính xác hơn; ghi vào results/thoi_gian_phan_lop/ và results/logreg_so_knn/. |
| `main` | Chạy thí nghiệm thời gian và so sánh Logistic Regression với KNN từ dòng lệnh. |

### `src/experiments/quocduy/select.py`

Chốt cấu hình cho nhóm truyền thống: quét siêu tham số của KNN và Logistic Regression trên các đặc trưng ứng viên bằng 5-fold CV (train+val), rồi chọn cấu hình tốt nhất cho từng họ đặc trưng (màu, cạnh, HOG, ghép). Kết quả: results/select_traditional/. trad_color sau đó được lưới màu chủ đạo và CCV thay (chung.grid.adopt).

| Hàm / lớp | Làm gì |
|---|---|
| `grid` | Liệt kê các cấu hình KNN và Logistic Regression cần thử cho một bộ đặc trưng. |
| `describe` | Mô tả ngắn một cấu hình bằng chữ. |
| `selected_table` | results/select_traditional/table_selected.md từ nội dung selected.json. |
| **`main`** (thí nghiệm `select_traditional`) | Cấu hình truyền thống nào tốt nhất cho mỗi họ màu, cạnh, HOG, ghép; ghi vào results/select_traditional/. |

### `src/experiments/quocduy/shape.py`

Thí nghiệm các thí nghiệm HOG và ghép (mục 6.3 của kế hoạch; toán tử cạnh và nhiễu, toán tử cạnh, ở src.experiments.thaiduy.edge). 5-fold CV trên train+val; phép biến đổi chỉ áp lên fold giữ lại.

| Hàm / lớp | Làm gì |
|---|---|
| **`hog_do_sang`** | HOG có bền khi đổi độ sáng không, chuẩn hóa block giúp được gì; ghi vào results/hog_do_sang/. |
| **`hog_tham_so`** | Kích thước ảnh, cell và số bin của HOG ảnh hưởng thế nào; ghi vào results/hog_tham_so/. |
| **`hog_che_khuat`** | Che 25% diện tích ảnh làm các đặc trưng sụt bao nhiêu; ghi vào results/hog_che_khuat/. |
| `fused` | parts: danh sách (tên đặc trưng, tham số). Trả về (X ghép, danh sách số chiều). |
| **`ghep_mau_hog`** | Ghép màu + HOG có hơn từng phần riêng không, nên ghép theo cách nào; ghi vào results/ghep_mau_hog/. |
| `main` | Chạy các thí nghiệm HOG được chọn từ dòng lệnh. |

### `src/reporting/slides/quocduy.py`

Slide phần riêng của Hoàng Quốc Duy (phần 2): HOG, Logistic Regression, ghép đặc trưng, đánh giá và chọn mô hình. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép methods và experiments vào phần chính, backup là phụ lục dự phòng. Trường refs: khóa tài liệu của refs.REFS in ở góc slide. Vị trí code nằm trong why (chỉ in ở trang ghi chú và kịch bản).

| Hàm / lớp | Làm gì |
|---|---|
| `_m` | Số đầu của một ô bảng dạng "0.9550 ± 0.0147" hoặc "+0.0090". |
| `_n_dev` | Số ảnh dev (train + val). |
| `_done` | Gán tên người làm vào từng slide rồi trả lại danh sách. |
| `methods` | HOG, Logistic Regression, ghép đặc trưng (ý tưởng và cách nhóm áp dụng), đánh giá và chọn mô hình. |
| `_test_line` | Tạo dòng kết quả test (số ảnh đúng và macro-F1) của một mô hình. |
| `experiments` | HOG và ghép: chọn cấu hình trên dev; accuracy hay macro-F1; đánh giá trên test và phân tích lỗi. |
| `backup` | Phụ lục dự phòng: quy tắc một độ lệch chuẩn và các lưới bổ sung; Grad-CAM trong demo. |


## Phần của Nguyễn Anh Khoa: LeNet, VGG16, huấn luyện CNN

### `src/models/cnn/checkpoints.py`

Kiểm tra các bộ trọng số CNN đã huấn luyện trong checkpoints/ (có sẵn trong repo, không cần huấn luyện lại).

| Hàm / lớp | Làm gì |
|---|---|
| `weight_arrays` | Đọc mọi mảng trong file trọng số (.weights.h5 hoặc .keras). Trả về (mảng của các lớp, số phần tử của bộ tối ưu). |
| `n_diff` | Số mảng khác nhau giữa hai file (so từng bit; thiếu mảng cũng tính là khác). |
| `slim` | Lưu lại best.keras không kèm trạng thái Adam, kiểm tra trọng số không đổi bit nào, rồi mới xóa file cũ. |
| `verify` | Nạp best.keras của từng run, dự đoán lại trên val và so với kết quả đã ghi trong results/cnn/<run>/. |
| `main` | Kiểm tra lại các checkpoint CNN trên val, hoặc thu gọn file checkpoint (--slim). |

### `src/models/cnn/models.py`

Kiến trúc CNN của đồ án (theo bài giảng): a_lenet (học từ đầu) và a_vgg16 (transfer learning, đóng băng phần tích chập).

| Hàm / lớp | Làm gì |
|---|---|
| `a_lenet` | Kiểu LeNet-5: Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4). Giữ nguyên thứ tự và tên lớp để nạp được best.keras đã lưu. |
| `vgg16_features` | Phần tích chập VGG16 ImageNet đóng băng: ảnh RGB 0-255 → bản đồ đặc trưng 7×7×512. Trừ trung bình ImageNet bằng lớp Normalization và đảo trục kênh của kernel tích chập đầu tiên (trọng số gốc học trên ảnh BGR): tương đương preprocess_input kiểu 'caffe'. |
| `a_vgg16_head` | Phần đầu của a_vgg16 đúng ví dụ bài giảng: Flatten → Dense(1024) → Dense(256) → Softmax(4). |
| `count_params` | Đếm tham số của mô hình Keras: tổng, huấn luyện được và đóng băng. |

### `src/models/cnn/predict.py`

Nạp mô hình CNN đã huấn luyện và dự đoán trên ảnh RGB uint8 bất kỳ (tự resize về kích thước của mô hình).

| Hàm / lớp | Làm gì |
|---|---|
| `run_meta` | Đọc metrics.json của một run CNN. |
| `full_model` | Mô hình đầy đủ ảnh → xác suất 4 lớp (a_vgg16: ghép thân VGG16 đóng băng với phần đầu đã học). |
| `embedding_model` | Mô hình ảnh → embedding ở lớp áp chót Dense(256) của a_vgg16. |
| `prepare` | Ảnh RGB uint8 → đầu vào của run: resize về kích thước của run, float32. |
| lớp `CNNModel` | Một run CNN đã huấn luyện: gọi trên ảnh RGB uint8 (N, H, W, 3) → xác suất 4 lớp (tự resize về kích thước của mô hình). |
| `CNNModel.embedding` | Vector ở lớp áp chót (xem embedding_model). |

### `src/models/cnn/runs.py`

Đọc kết quả các lần huấn luyện CNN trong results/cnn/ và chọn run: dùng chung cho thí nghiệm của cả nhóm.

| Hàm / lớp | Làm gì |
|---|---|
| `meta` | Đọc metrics.json của một run CNN, trả None nếu chưa có. |
| `hist` | Đọc lịch sử huấn luyện từng epoch của một run. |
| `srow` | Tạo một dòng kết quả chuẩn (chấm trên val) cho một run CNN. |
| `best_run` | Run có macro-F1 trên val cao nhất trong danh sách (hòa thì lấy run đứng trước). |
| `final_run` | Biến thể được chốt của `model`: ô chọn theo trung bình 3 seed ở hai lưới bộ tối ưu và lô, chưa có thì hai lưới learning rate. |

### `src/models/cnn/train.py`

Huấn luyện CNN (a_lenet, a_vgg16). Adam hoặc SGD (momentum 0.9) + cross-entropy, dừng sớm theo macro-F1 trên val, lưu checkpoint mỗi epoch vào checkpoints/<run>/ và hỗ trợ --resume. Khi xong, mỗi run để lại checkpoints/<run>/best.keras (kiến trúc + trọng số tốt nhất) và state.json; run đã xong thì --resume không huấn luyện lại.

| Hàm / lớp | Làm gì |
|---|---|
| `setup` | Đặt seed và bật chế độ tất định của TensorFlow nếu được. |
| `images_at` | Toàn bộ ảnh resize về size×size (từ bản 256×256 đã cache), cache ra data/cache/. |
| `resize_batch` | Đổi kích thước lô ảnh về size×size. |
| `backbone_features` | Đầu ra của thân VGG16 đóng băng (bản đồ 7×7×512) cho toàn bộ ảnh (tính một lần, cache). |
| `train_indices` | Trả chỉ số ảnh và nhãn của tập train, có thể chỉ lấy một tỉ lệ (stratified). |
| lớp `F1Checkpoint` | Sau mỗi epoch: tính loss, accuracy, macro-F1 trên val; lưu trọng số tốt nhất theo macro-F1; lưu checkpoint đầy đủ để --resume; dừng sớm khi macro-F1 không tăng sau `patience` epoch. |
| `F1Checkpoint.on_epoch_begin` | Ghi mốc thời gian đầu epoch. |
| `F1Checkpoint.on_epoch_end` | Cuối epoch: chấm val, lưu trọng số tốt nhất theo macro-F1, lưu checkpoint và dừng sớm khi hết kiên nhẫn. |
| `save_inference` | Lưu mô hình ở dạng chỉ gồm kiến trúc và trọng số, không kèm trạng thái của bộ tối ưu Adam (hai mảng moment cho mỗi trọng số huấn luyện được, chỉ cần khi huấn luyện tiếp và làm file lớn gấp ba). Đây là file dùng để dự đoán và là file được đo dung lượng. |
| `sgd` | Tạo bộ tối ưu SGD momentum 0.9. |
| `fit_loop` | Huấn luyện mô hình với dừng sớm và checkpoint (chạy tiếp được), trả mô hình trọng số tốt nhất và trạng thái. |
| `plot_curves` | Vẽ đường loss, accuracy, macro-F1 theo epoch và lưu thành ảnh. |
| `run_name` | Đặt tên run từ tên mô hình, tỉ lệ train và hậu tố. |
| `main` | Huấn luyện một mô hình CNN theo tham số dòng lệnh, chấm trên val và ghi results/cnn/<run>/. |

### `src/experiments/khoa/__main__.py`

Các bước của Nguyễn Anh Khoa (phần 3: CNN), theo thứ tự chạy: python -m src.run --who khoa (hoặc python -m src.experiments.khoa).

### `src/experiments/khoa/cnn.py`

Thí nghiệm CNN của Nguyễn Anh Khoa (phần 3): số tham số của CNN (số tham số), lượng dữ liệu huấn luyện (lượng dữ liệu), đặc trưng thủ công so với embedding (embedding), độ bền khi ảnh bị biến đổi (val) (độ bền). Đọc kết quả các lần huấn luyện trong results/cnn/ (tạo bởi src.models.cnn.train) và chạy các phép đo bổ sung. Hai CNN: a_lenet (kiểu LeNet-5, học từ đầu) và a_vgg16 (VGG16 ImageNet đóng băng + phần đầu).

| Hàm / lớp | Làm gì |
|---|---|
| **`cnn_so_tham_so`** | Số tham số của LeNet tính tay có khớp Keras không, và VGG16 có bao nhiêu tham số; ghi vào results/cnn_so_tham_so/. |
| **`cnn_luong_du_lieu`** | CNN cần bao nhiêu dữ liệu huấn luyện (25%, 50%, 100% train); ghi vào results/cnn_luong_du_lieu/. |
| **`so_embedding`** | Embedding VGG16 so với đặc trưng thủ công khi dùng cùng bộ phân lớp; ghi vào results/so_embedding/. |
| **`do_ben_val`** | CNN và mô hình truyền thống bền đến đâu khi ảnh val bị biến đổi; ghi vào results/do_ben_val/. |
| `main` | Chạy các thí nghiệm CNN được chọn từ dòng lệnh. |

### `src/experiments/khoa/grid_cnn.py`

Lưới bổ sung của Nguyễn Anh Khoa (phần 3: CNN). Chỉ chạy khi gọi tên hoặc `python -m src.run --who khoa --new`.

| Hàm / lớp | Làm gì |
|---|---|
| `luoi_embedding_X` | Embedding VGG16 của toàn bộ 2471 ảnh (cache data/cache/cnnfeat_a_vgg16.npy dùng chung với a_vgg16). |
| `luoi_embedding_tasks` | Tạo danh sách việc của lưới embedding VGG16: mỗi embedding × mọi cấu hình bộ phân lớp. |
| **`luoi_embedding`** | Embedding VGG16 ImageNet cộng bộ phân lớp nào cho kết quả tốt nhất; ghi vào results/luoi_embedding/. |
| `lr_cells` | Lưới cơ sở của `model` × các lr; ô ở lr mặc định (CNN_TRAIN) giữ tên run không hậu tố, ô khác thêm hậu tố _lr<lr>. |
| `luoi_lenet_anh_lr_grids` | a_lenet: ảnh vào 32/64/128 × lr của SCRATCH_LRS (9 ô). |
| `luoi_vgg16_lr_grids` | a_vgg16 đóng băng: 4 mức lr (lưới cơ sở đã gồm lr). |
| **`luoi_lenet_anh_lr`** | LeNet nên dùng ảnh vào cỡ nào và learning rate bao nhiêu (3 seed); ghi vào results/luoi_lenet_anh_lr/. |
| **`luoi_vgg16_lr`** | VGG16 đóng băng nên dùng learning rate bao nhiêu (3 seed); ghi vào results/luoi_vgg16_lr/. |
| `opt_grids` | Bộ tối ưu × lô quanh ô được chọn ở `code` (lưới ảnh vào và learning rate của LeNet hoặc lưới learning rate của VGG16) của từng mô hình. Ô chọn không thuộc lưới hiện tại (results/<code> cũ): dừng; dry thì chỉ báo và bỏ qua mô hình đó. |
| **`luoi_lenet_toi_uu`** | LeNet nên dùng bộ tối ưu và kích thước lô nào; ghi vào results/luoi_lenet_toi_uu/. |
| **`luoi_vgg16_toi_uu`** | VGG16 nên dùng bộ tối ưu và kích thước lô nào; ghi vào results/luoi_vgg16_toi_uu/. |
| `main` | Chạy các lưới CNN được chọn từ dòng lệnh. |

### `src/experiments/khoa/segment_cnn.py`

Mô hình nhìn quả hay nhìn nền với CNN: mô hình học trên ảnh đầy đủ, chấm trên ảnh chỉ còn quả (mask mô hình nhìn quả hay nhìn nền: core.segmentation.all_masks).

| Hàm / lớp | Làm gì |
|---|---|
| **`thien_lech_nen_cnn`** | Mô hình nhìn quả hay nhìn nền với CNN: mô hình đã huấn luyện trên ảnh đầy đủ (train), dự đoán trên ảnh val chỉ còn quả chuối (nền tô màu trung vị). |
| `main` | Chạy thí nghiệm thiên lệch nền của CNN từ dòng lệnh. |

### `src/reporting/slides/khoa.py`

Slide phần riêng của Nguyễn Anh Khoa (phần 3, CNN): LeNet học từ đầu, transfer learning với VGG16 đóng băng, huấn luyện CNN; thực nghiệm: chọn cấu hình trên val (3 seed), lượng dữ liệu huấn luyện, test, phân tích lỗi. backup(): các trang dự phòng ở phụ lục. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự. Số đọc từ results/ (trường src), cấu hình từ src/params.py.

| Hàm / lớp | Làm gì |
|---|---|
| `cells` | Bảng lưới CNN 3 seed: {giá trị các yếu tố theo thứ tự trong cột "Cấu hình": hàng}. |
| `mean_of` | Lấy phần trung bình từ ô "trung bình ± độ lệch chuẩn". |
| `std_of` | Lấy phần độ lệch chuẩn từ ô "trung bình ± độ lệch chuẩn". |
| `chosen` | Trả dòng của lưới được ghi "ĐƯỢC CHỌN". |
| `matrix` | Bảng hàng × cột từ {(nhãn hàng, giá trị cột): hàng của bảng lưới}; ô: trung bình 3 seed, ô được chọn in đậm, ô không chạy là "–". |
| `spaced` | 1628216 → "1 628 216". |
| `cfg` | metrics.json của biến thể chốt: ảnh vào, lr, lô, bộ tối ưu, số tham số. |
| `methods` | LeNet (ý tưởng, cách nhóm áp dụng), transfer learning với VGG16 (ý tưởng, cách nhóm áp dụng), huấn luyện CNN. |
| `experiments` | LeNet: ảnh vào và lr, rồi bộ tối ưu và lô → VGG16: lr, bộ tối ưu và lô → lượng dữ liệu huấn luyện → test → phân tích lỗi từng mạng. |
| `backup` | Trang dự phòng ở phụ lục: số tham số, đặc trưng thủ công so với embedding, độ bền trên val, CNN nhìn quả hay nhìn nền. |
