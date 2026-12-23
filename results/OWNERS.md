# Chủ của từng mã thí nghiệm

File này do `python -m src.run --owners` sinh từ registry (`@experiment` trong `src/experiments/<người>/`). Một file nằm dưới nhiều mẫu thì thuộc về mẫu cụ thể nhất (ví dụ `results/luoi_chinh/records/mau.json` thuộc lưới chính, họ màu dù nằm trong `results/luoi_chinh/` của bước chung). Kiểm tra: `python -m tests.test_registry`.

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

Ghi thêm ngoài các mã thí nghiệm (khai báo `OUTPUTS` trong `src/experiments/<người>/__main__.py`):

| Chủ | Ghi vào |
|---|---|
| thaiduy | `results/environment_thaiduy.txt` |
| quocduy | `results/environment_quocduy.txt` |
| khoa | `results/environment_khoa.txt`, `results/cnn/a_lenet*/`, `results/cnn/a_vgg16*/`, `checkpoints/a_lenet*/`, `checkpoints/a_vgg16*/` |
| chung | `results/environment.txt`, `results/data/`, `results/figures/data_*`, `results/figures/near_duplicates_*`, `results/final/`, `results/summary.*`, `results/hand_calc/`, `results/figures/kiem_tra_kho_examples.png`, `results/figures/problem_io.png`, `results/figures/method_overview.png`, `results/figures/demo_*`, `results/figures/errors_*`, `results/figures/idea_*`, `results/cnn/table_checkpoints.md`, `results/OWNERS.md`, `data/splits/`, `models/`, `report/`, `slides/`, `docs/kich-ban-thuyet-trinh.md` |

## Ai đọc kết quả của ai

Các mã dưới đây đọc file do người khác ghi (bảng `READS` trong `src/run.py`). Chạy riêng phần của một người được vì các file này đã commit; khi chạy lại toàn bộ, người ghi phải chạy trước (hoặc pull) rồi mới chạy mã đọc.

| Mã đọc | Chủ mã | Đọc file (chủ file) |
|---|---|---|
| luoi_c_mo_rong | quocduy | `results/luoi_chinh/records/mau.json` (thaiduy), `results/luoi_chinh/records/canh.json` (thaiduy) |
| lech_lop | quocduy | `results/cnn/a_lenet*/` (khoa), `results/cnn/a_vgg16*/` (khoa), `results/luoi_lenet_anh_lr/metrics.json` (khoa), `results/luoi_vgg16_lr/metrics.json` (khoa), `results/luoi_lenet_toi_uu/metrics.json` (khoa), `results/luoi_vgg16_toi_uu/metrics.json` (khoa) |
| luoi_vung_anh | thaiduy | `results/luoi_chinh/records/hog.json` (quocduy), `results/luoi_chinh/records/ghep.json` (quocduy), `results/select_traditional/selected.json` (quocduy) |
| luoi_so_bin | thaiduy | `results/select_traditional/selected.json` (quocduy), `results/luoi_chinh/records/mau.json` (thaiduy) |
| luoi_ccv | thaiduy | `results/select_traditional/selected.json` (quocduy), `results/luoi_chinh/records/mau.json` (thaiduy) |
| so_embedding | khoa | `results/select_traditional/selected.json` (quocduy) |
| do_ben_val | khoa | `results/select_traditional/selected.json` (quocduy) |
| luoi_embedding | khoa | `results/select_traditional/selected.json` (quocduy) |
| phien_ban_du_lieu | chung | `results/select_traditional/selected.json` (quocduy) |
