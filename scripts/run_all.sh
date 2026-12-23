#!/usr/bin/env bash
# Chạy lại toàn bộ thí nghiệm của đồ án theo người phụ trách. Mỗi phần là một danh sách bước có thứ tự
# (STEPS trong src/experiments/<người>/__main__.py); mỗi bước chạy trong một tiến trình riêng, log vào logs/.
#
#   bash scripts/run_all.sh                    # thứ tự chuẩn (xem phần "Thứ tự chuẩn" cuối file và README)
#   bash scripts/run_all.sh khoa chung-sau     # chỉ vài phần
#   python -m src.run --who khoa --dry-run     # xem trước các bước của một phần, không chạy
#   python -m src.run --list                   # mọi mã thí nghiệm, chủ, module
# Các phần: chung-truoc (môi trường, chia dữ liệu, rò rỉ dữ liệu khi tăng cường trước khi chia) | thaiduy (phần 1) | quocduy (phần 2) | khoa (phần 3, CNN) |
# chung-sau (gộp lưới chính, đánh giá cuối, bộ kiểm tra khó, báo cáo, slide). Mỗi người chỉ ghi vào thư mục kết quả của mình
# (results/OWNERS.md), nhưng có đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong OWNERS.md, ví dụ chọn theo CV hay theo test của
# quocduy đọc results/luoi_chinh/records/mau.json của thaiduy):
# chạy song song trên ba máy chỉ đúng khi các kết quả đó đã có sẵn (đã commit); chạy lại toàn bộ thì giữ thứ tự mặc định.
#   FRESH=1 bash scripts/run_all.sh    # xóa data/cache/ trước (rút lại toàn bộ đặc trưng)
#   RETRAIN=1 bash scripts/run_all.sh  # xóa checkpoints/ trước (huấn luyện lại mọi CNN từ đầu)
#   SKIP_DONE=1 bash scripts/run_all.sh chung-sau   # bộ kiểm tra khó: bỏ qua cấu hình đã có kết quả (chạy tiếp sau khi bị ngắt)
#
# Trọng số CNN đã huấn luyện có sẵn trong checkpoints/<run>/best.keras (các run LeNet cơ sở và các ô được chọn ở các lưới CNN 3 seed, cả 3 seed; VGG16 chỉ run được chọn seed 42,
# vì mỗi file ~99 MiB), nên mặc định các bước huấn luyện không chạy lại: mỗi lệnh train (luôn kèm --resume) nạp
# trọng số đã lưu rồi chấm lại; run VGG16 thiếu best.keras sẽ được huấn luyện lại.
#
# Yêu cầu: đã cài thư viện (bash scripts/setup_env.sh) và có ảnh trong data/raw/
# (có sẵn trong repo; tải lại từ nguồn bằng bash scripts/download_data.sh).
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONHASHSEED=42 TF_CPP_MIN_LOG_LEVEL=2 PYTHONUTF8=1
mkdir -p logs
[ "${FRESH:-0}" = "1" ] && rm -rf data/cache
[ "${RETRAIN:-0}" = "1" ] && rm -rf checkpoints

if [ $# -gt 0 ]; then                  # chỉ vài phần, theo thứ tự đã nêu
  for w in "$@"; do
    python -m src.run --who "$w"
  done
  exit 0
fi

# Thứ tự chuẩn khi chạy lại toàn bộ. Không gọi --who quocduy/thaiduy/chung-sau lần lượt được: select_traditional chạy
# lại sau lưới màu chủ đạo và CCV sẽ ghi đè selected.json (trad_color = CCV do lưới màu chủ đạo và CCV chốt) về Hist HSV, và các lưới --new bị bỏ sót.
ph() { python -m src.run "$@"; }
[ "${RETRAIN:-0}" = "1" ] && ph --who khoa      # huấn luyện các run CNN cơ sở trước (mặc định đã có checkpoints/)
ph --who chung-truoc                              # môi trường, chia dữ liệu, rò rỉ dữ liệu
ph select_traditional
ph luoi_c_mo_rong luoi_ghep_ba luoi_hog
ph luoi_vung_anh luoi_so_bin
ph luoi_ccv                                            # luoi_ccv thay trad_color trong selected.json
python -m src.experiments.quocduy.select --tables   # dựng lại table_selected.md theo selected.json sau luoi_ccv
ph mau_xao_tron mau_do_sang mau_so_bin mau_so_sanh mau_ccv mau_anh_xam knn_chon_k knn_khoang_cach knn_binh_chon knn_tim_lang_gieng tach_nen thien_lech_nen luoi_chinh_mau luoi_chinh_canh canh_nhieu hog_do_sang hog_tham_so hog_che_khuat ghep_mau_hog thoi_gian_phan_lop luoi_chinh_hog_ghep
ph luoi_embedding
ph luoi_lenet_anh_lr luoi_vgg16_lr luoi_lenet_toi_uu luoi_vgg16_toi_uu                                # lưới CNN; ô chọn ở hai lưới bộ tối ưu và lô là biến thể chốt (final_run)
ph cnn luoi_chinh
ph lech_lop cnn_so_tham_so cnn_luong_du_lieu so_embedding do_ben_val thien_lech_nen_cnn
ph final
python -m src.experiments.chung.error_analysis
python -m src.experiments.chung.error_figs
ph kiem_tra_kho phien_ban_du_lieu
python -m src.experiments.chung.summarize
python -m src.experiments.chung.export_demo
python -m src.experiments.chung.hand_calc
ph --owners
