# Hướng dẫn đưa phần code của mình lên repo

Nhánh `main` có sẵn phần chung. Mỗi người đưa phần của mình lên bằng tài khoản GitHub của mình, trên một nhánh riêng, rồi mở pull request để gộp vào `main`. Ba phần không có file nào trùng nhau nên ai lên trước cũng được.

| Người | Nhánh | File zip | Nội dung |
|---|---|---|---|
| Nguyễn Thái Duy | `phan-thaiduy` | `thaiduy.zip` | màu, toán tử cạnh, KNN, phân đoạn: `src/features/color.py`, `src/features/edge.py`, `src/core/segmentation.py`, `src/core/preprocess.py`, `src/experiments/thaiduy/`, slide, notebook và kết quả của phần 1 |
| Hoàng Quốc Duy | `phan-quocduy` | `quocduy.zip` | HOG, Logistic Regression, ghép đặc trưng, chọn mô hình: `src/features/hog.py`, `src/experiments/quocduy/`, slide, notebook và kết quả của phần 2 |
| Nguyễn Anh Khoa | `phan-khoa` | `khoa.zip` | LeNet, VGG16, huấn luyện CNN: `src/models/cnn/`, `src/experiments/khoa/`, slide, notebook và kết quả của phần 3 |

## Các bước

Ví dụ dưới đây dùng `thaiduy`. Người khác thay bằng `quocduy` hoặc `khoa`.

**1. Nhận lời mời.** Mở email GitHub gửi, hoặc vào trang repo khi đã đăng nhập, rồi bấm **Accept invitation**. Chưa nhận thì bước 5 sẽ báo lỗi 403.

**2. Khai báo tên và email cho Git** (chỉ làm một lần trên máy). Email phải là email của tài khoản GitHub thì commit mới hiện đúng tên mình.

```bash
git config --global user.name "Tên của bạn"
git config --global user.email "email-tai-khoan-github"
```

**3. Tải repo và tạo nhánh.**

```bash
git clone https://github.com/Rod-HD/cs231-banana-classification.git
cd cs231-banana-classification
git switch -c phan-thaiduy
```

**4. Giải nén file zip của mình vào thư mục `cs231-banana-classification`.** Giải nén thẳng vào thư mục này, không tạo thêm thư mục con: sau khi giải nén phải có `src/experiments/thaiduy/`. Xem lại code của mình, rồi kiểm tra danh sách file:

```bash
git add .
git status --short
```

Mọi dòng phải bắt đầu bằng `A` (file mới). Nếu có dòng `M` hoặc `D` là bạn đang sửa hoặc xóa file chung, hãy dừng lại hỏi nhóm.

**5. Commit và đẩy lên.** Lần đầu, Git mở trình duyệt để đăng nhập GitHub.

```bash
git commit -m "Phần 1: màu, toán tử cạnh, KNN, phân đoạn"
git push -u origin phan-thaiduy
```

**6. Mở pull request.** Vào trang repo, bấm **Compare & pull request**, rồi **Create pull request**. Xem lại xong thì bấm **Merge pull request**.

## Sau khi cả ba phần đã gộp

Code các phần gọi lẫn nhau, nên chỉ chạy được khi đủ cả ba. Khi đó tải bản mới, cài đặt theo README, rồi kiểm tra:

```bash
git switch main
git pull
python -m tests.test_registry
python -m tests.test_smoke
```
