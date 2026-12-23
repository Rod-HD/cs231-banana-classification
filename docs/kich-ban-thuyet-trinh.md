# Kịch bản thuyết trình đồ án CS231.R12: Nhận diện giống chuối từ ảnh

File này do `python -m src.reporting.slides.build` sinh ra, cùng danh sách slide với `slides/bao-cao-do-an.pdf` (không sửa tay). Lời nói ở trường `notes`, lý giải ở `why`, câu chuyển người ở `handoff` trong `src/reporting/slides/`; demo, cắt giờ, hỏi đáp ở `docs/kich-ban-phan-co-dinh.md`. Mọi số trong lời nói đọc từ `results/` và `src/params.py` lúc dựng.

Phần chính có 61 trang, tổng 1020 giây (khoảng 17.0 phút). Lời nói mỗi trang khoảng 3.5 tiếng mỗi giây, không quá số giây × 3.5 × 1.15 tiếng. Lời nói đi theo thứ tự trên slide; chữ trong ngoặc vuông [ ] là chỉ dẫn (chỉ vào đâu, bấm gì), không đọc. Trên các trang "cách nhóm áp dụng", chữ in đậm là chỗ nhóm làm khác bài giảng: khi nói tới thì chỉ vào chỗ in đậm; slide không ghi chữ "khác bài giảng".

## 1. Phân công và thời lượng

| Phần | Người nói | Trang | Số trang | Giây | Phút |
|---|---|---|---|---|---|
| Phần chung | Hoàng Quốc Duy, Nguyễn Thái Duy, Nguyễn Anh Khoa | 1, 2, 4, 6, 7, 8, 10, 31, 33, 34, 35, 53, 54, 55, 56, 58, 59, 60, 61 | 19 | 329 | 5.5 |
| Phần riêng | Nguyễn Thái Duy | 11, 12, 13, 14, 15, 16, 17, 18, 36, 37, 38, 39, 40 | 13 | 231 | 3.9 |
| Phần riêng | Hoàng Quốc Duy | 19, 20, 21, 22, 23, 24, 25, 41, 42, 43, 44, 45 | 12 | 220 | 3.7 |
| Phần riêng | Nguyễn Anh Khoa | 26, 27, 28, 29, 30, 46, 47, 48, 49, 50, 51, 52 | 12 | 240 | 4.0 |

Lệch giữa ba phần riêng: 8.7% theo giây, 8.1% theo số tiếng (807, 774, 839 tiếng; giới hạn 10%).
Tổng thời gian mỗi người nói: Hoàng Quốc Duy 315 s; Nguyễn Thái Duy 321 s; Nguyễn Anh Khoa 384 s.

## Mục lục theo người (mỗi người đọc riêng phần của mình)

- **Hoàng Quốc Duy:** [1](#trang-1), [2](#trang-2), [3](#trang-3), [4](#trang-4), [5](#trang-5), [6](#trang-6), [7](#trang-7), [8](#trang-8), [19](#trang-19), [20](#trang-20), [21](#trang-21), [22](#trang-22), [23](#trang-23), [24](#trang-24), [25](#trang-25), [31](#trang-31), [41](#trang-41), [42](#trang-42), [43](#trang-43), [44](#trang-44), [45](#trang-45)
- **Nguyễn Thái Duy:** [9](#trang-9), [10](#trang-10), [11](#trang-11), [12](#trang-12), [13](#trang-13), [14](#trang-14), [15](#trang-15), [16](#trang-16), [17](#trang-17), [18](#trang-18), [32](#trang-32), [33](#trang-33), [34](#trang-34), [35](#trang-35), [36](#trang-36), [37](#trang-37), [38](#trang-38), [39](#trang-39), [40](#trang-40), [59](#trang-59), [60](#trang-60), [61](#trang-61)
- **Nguyễn Anh Khoa:** [26](#trang-26), [27](#trang-27), [28](#trang-28), [29](#trang-29), [30](#trang-30), [46](#trang-46), [47](#trang-47), [48](#trang-48), [49](#trang-49), [50](#trang-50), [51](#trang-51), [52](#trang-52), [53](#trang-53), [54](#trang-54), [55](#trang-55), [56](#trang-56), [57](#trang-57), [58](#trang-58)

## 2. Lời thuyết trình theo từng trang

<a id="trang-1"></a>
### Trang 1. Nhận diện giống chuối từ ảnh

*Người nói: Hoàng Quốc Duy (phần chung). 11 giây; lời nói 37 tiếng (giới hạn 44).*

Kính chào thầy và các bạn. Em là Hoàng Quốc Duy, cùng nhóm với hai bạn Nguyễn Thái Duy và Nguyễn Anh Khoa. Hôm nay nhóm em báo cáo đồ án nhận diện giống chuối từ ảnh.

<a id="trang-2"></a>
### Trang 2. Nội dung báo cáo

*Người nói: Hoàng Quốc Duy (phần chung). 7 giây; lời nói 24 tiếng (giới hạn 28).*

Bài có năm phần. Phần nào thầy đã dạy thì nhóm em nói nhanh, để dành thời gian cho chỗ nhóm em làm khác.

<a id="trang-3"></a>
### Trang 3. Tiêu đề phần: Lý do, cơ sở thực hiện đề tài

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-4"></a>
### Trang 4. Lý do chọn đề tài

*Người nói: Hoàng Quốc Duy (phần chung). 17 giây; lời nói 61 tiếng (giới hạn 68).*

Mỗi giống chuối có thành phần dinh dưỡng khác nhau, nên muốn chọn chuối đúng nhu cầu ăn uống hay chế biến thì trước hết phải xác định được giống. Bài toán này cũng hợp với môn học: bốn giống khác nhau cả màu lẫn hình dạng, nên nhóm em so được đặc trưng màu, đặc trưng hình dạng và CNN.

<a id="trang-5"></a>
### Trang 5. Tiêu đề phần: Phát biểu và minh họa bài toán

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-6"></a>
### Trang 6. Phát biểu bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 13 giây; lời nói 44 tiếng (giới hạn 52).*

Đây là bài toán phân loại ảnh. Từ tập ảnh đã ghi sẵn tên giống, nhóm em học ra mô hình f. Đưa vào ảnh một quả chuối, mô hình trả về bốn xác suất, giống nào cao nhất thì lấy làm kết quả.

<a id="trang-7"></a>
### Trang 7. Phạm vi và giả định

*Người nói: Hoàng Quốc Duy (phần chung). 13 giây; lời nói 46 tiếng (giới hạn 52).*

Nhóm em chỉ làm với bốn giống có trong bộ dữ liệu, mỗi ảnh một quả trên nền trơn. Mô hình luôn trả lời một trong bốn giống, nên nếu đưa vào giống khác hoặc ảnh không phải chuối thì kết quả không có ý nghĩa.

<a id="trang-8"></a>
### Trang 8. Minh họa bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 13 giây; lời nói 47 tiếng (giới hạn 52).*

Đây là hai ảnh thật chạy qua LeNet. [Chỉ hàng trên] Ảnh này đoán đúng là Bangla, gần như chắc chắn. [Chỉ hàng dưới] Ảnh này đoán đúng là Champa, nhưng vẫn chia một ít xác suất cho Sabri.

**Chuyển người:** Bạn Nguyễn Thái Duy trình bày tổng quan và nhóm phương pháp đầu tiên.

<a id="trang-9"></a>
### Trang 9. Tiêu đề phần: Phương pháp giải quyết

*Người nói: Nguyễn Thái Duy. Lướt qua, 0 giây.*

<a id="trang-10"></a>
### Trang 10. Tổng quan phương pháp

*Người nói: Nguyễn Thái Duy (phần chung). 14 giây; lời nói 49 tiếng (giới hạn 56).*

Nhóm em làm theo hai hướng. [Chỉ hàng trên] Hướng truyền thống rút đặc trưng màu và hình dạng rồi đưa vào bộ phân lớp. [Chỉ hàng dưới] Hướng học sâu để CNN tự học đặc trưng. Hai hướng dùng chung cách chia dữ liệu và độ đo. Em bắt đầu với đặc trưng màu.

<a id="trang-11"></a>
### Trang 11. Đặc trưng màu: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 18 giây; lời nói 62 tiếng (giới hạn 72).*

Phần của em gồm màu, cạnh, KNN và phân đoạn. Đầu tiên là màu. Histogram thầy đã dạy nên em chỉ nhắc một điểm ở hình thứ hai: xáo trộn các ô của ảnh thì histogram không đổi, tức là nó mất vị trí. CCV giữ lại được một phần, vì nó tách màu nằm thành mảng lớn với màu lốm đốm.

<a id="trang-12"></a>
### Trang 12. Đặc trưng màu: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 21 giây; lời nói 74 tiếng (giới hạn 84).*

Sơ đồ là các bước tính CCV, đặc trưng màu nhóm em chọn; các đặc trưng bên dưới nhóm em cũng đã thử. Mức chia màu thì nhóm em không lấy sẵn trong bài giảng mà dò lại trên dev. Chia mịn hơn, thành 512 màu, thì kết quả tốt hơn. Nhóm em cũng thêm histogram chỉ có H và S, vì kênh V đổi nhiều khi ảnh sáng tối khác nhau.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao HSV dùng 8 × 8 × 8 bin?* Trả lời: Đó là số bin của bài giảng. Nhóm dò thêm 4 và 16 bin: 16 bin chỉ hơn 0.0013, chưa tới một độ lệch chuẩn, mà số chiều gấp 8 lần, nên giữ mức 8. Bảng: PL 2.
- *Nếu thầy hỏi: Vì sao bỏ kênh V?* Trả lời: Nhân kênh V với 0.6 rồi chấm lại, Logistic Regression: histogram HSV từ 0.9913 còn 0.3181, histogram H-S từ 0.9854 còn 0.9587. Bảng: PL 36.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/features/color.py, các hàm rgb_hist, hsv_hist, hs_hist, color_moments, dominant_colors, ccv. Tham số: src/params.py (RGB_BINS, HSV_BINS, HS_BINS, DOMINANT_K, CCV_GRID).

<a id="trang-13"></a>
### Trang 13. Đặc trưng cạnh: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 14 giây; lời nói 49 tiếng (giới hạn 56).*

Đặc trưng màu không biết quả dài hay tròn, nên nhóm em làm thêm đặc trưng cạnh. Trên hình, chỗ sáng là chỗ mức xám đổi mạnh, gồm đường biên quả và các vết thâm. Vì vậy vector cạnh cho biết hình dáng quả, còn màu thì không có.

<a id="trang-14"></a>
### Trang 14. Đặc trưng cạnh: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 16 giây; lời nói 55 tiếng (giới hạn 64).*

Cách tạo vector giống bài giảng: cộng độ lớn gradient theo từng hàng và từng cột, được 512 chiều. Chỗ khác là bài giảng làm ví dụ với Sobel, còn nhóm em thử cả bốn toán tử trên dev rồi mới chọn. Điểm yếu là xoay quả đi thì vector cũng thay đổi.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn Roberts dù toán tử này nhạy với nhiễu?* Trả lời: Roberts có macro-F1 dev cao nhất, nhưng chênh với Prewitt và Sobel nhỏ hơn độ lệch chuẩn. Khi cộng nhiễu Gauss vào ảnh thì Roberts giảm nhiều hơn hai toán tử kia; ảnh của bộ dữ liệu ít nhiễu nên nhóm vẫn chọn theo điểm dev. Bảng: PL 46.
- *Nếu thầy hỏi: 512 là kích thước ảnh hay số chiều?* Trả lời: Ảnh có kích thước 256 × 256. Số chiều 512 là của feature vector: 256 tổng theo hàng nối với 256 tổng theo cột.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/features/edge.py, hàm gradient_magnitude và edge_vector. Tham số: src/params.py (EDGE_OPS).

<a id="trang-15"></a>
### Trang 15. KNN: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 17 giây; lời nói 58 tiếng (giới hạn 68).*

KNN thầy đã dạy kỹ nên em nói nhanh. Mỗi chấm là một ảnh train, ngôi sao là ảnh cần đoán. Phóng to ra thì ảnh gần nó nhất là một quả Sabri, nên nó được đoán là Sabri. KNN không học tham số nào, nên kết quả phụ thuộc vào đặc trưng và cách đo khoảng cách.

<a id="trang-16"></a>
### Trang 16. KNN: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 20 giây; lời nói 70 tiếng (giới hạn 80).*

Bài giảng gợi ý k bằng số lớp cộng một. Nhóm em thử trên dev thì k bằng 1 tốt hơn, đúng như thầy từng nói là thực tế hay gặp. Chỗ khác thứ hai là chuẩn hóa. Đưa về vector đơn vị thì các chiều vẫn lệch thang nhau. z-score đưa từng chiều về cùng thang, nên với đa số đặc trưng của nhóm em nó tốt hơn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao z-score mà không đưa về vector đơn vị?* Trả lời: z-score đưa các chiều về cùng thang; vector đơn vị chỉ chia cả vector cho độ dài của nó nên chiều có giá trị lớn vẫn lấn át. So từng cặp cấu hình KNN chỉ khác cách chuẩn hóa, z-score tốt hơn ở 85.5% số cặp. Không phải lúc nào cũng vậy: HOG đã chuẩn hóa sẵn theo block, với Euclidean thì vector đơn vị tốt hơn (0.9542 so với 0.9462). Bảng: PL 6.
- *Nếu thầy hỏi: Vì sao k = 1, và khi đó ưu tiên điểm gần có tác dụng gì?* Trả lời: k = 1 cao nhất ở cả ba đặc trưng đã thử, tăng k thì điểm giảm dần. Khi k = 1 thì hai cách bình chọn cho cùng kết quả. Lưu ý: một quả có thể có nhiều ảnh, nên láng giềng gần nhất có khi là ảnh khác của chính quả đó. Bảng: PL 5.
- *Nếu thầy hỏi: Sao không dùng K-D Tree? Code ở đâu?* Trả lời: Kết quả giống hệt nhưng chậm hơn khi nhiều chiều: với HOG, đoán 420 ảnh mất 2318 ms so với 76 ms. Code: src/models/traditional.py, hàm make_clf. Tham số: src/params.py (KNN_K, KNN_SCALINGS, KNN_WEIGHTS). Bảng: PL 7.

<a id="trang-17"></a>
### Trang 17. Phân đoạn: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 17 giây; lời nói 59 tiếng (giới hạn 68).*

Mảng cuối của em là tách quả khỏi nền, nhóm em dùng để kiểm tra mô hình nhìn quả hay nhìn nền. Trên hình, ngưỡng cố định và Otsu trên ảnh xám đều cắt mất một phần quả, vì vỏ chuối vàng sáng gần bằng nền. Cột cuối là cách của nhóm em, mask giữ được gần đủ quả.

<a id="trang-18"></a>
### Trang 18. Phân đoạn: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 20 giây; lời nói 70 tiếng (giới hạn 80).*

Quả thường nằm giữa ảnh, nên nhóm em lấy màu ở viền ảnh làm màu nền. Sau đó tính khoảng cách màu từ từng điểm ảnh tới màu nền, rồi mới chạy Otsu trên khoảng cách này. Mask lúc này còn vài lỗ nhỏ, nên nhóm em thêm phép đóng và phép mở để nó liền một khối.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao cần phép đóng và phép mở?* Trả lời: Sau Otsu, mask còn mảnh vụn và lỗ nhỏ do vết thâm, vết bóng trên vỏ. Phép đóng lấp khe nhỏ, phép mở bỏ chấm vụn; phần tử cấu trúc ellipse 5 × 5 đủ nhỏ để không làm đổi dáng quả. Bảng: PL 8.
- *Nếu thầy hỏi: Vì sao dùng Lab?* Trả lời: Khoảng cách Euclidean trong Lab gần với cảm nhận khác màu của mắt hơn trong RGB, nên hợp để đo một điểm ảnh khác màu nền bao nhiêu.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/core/segmentation.py, hàm otsu_color_distance (ngưỡng), clean (hậu xử lý), banana_mask (gộp hai bước). Tham số: src/params.py (SEGMENT).

**Chuyển người:** Tiếp theo, bạn Hoàng Quốc Duy trình bày HOG và Logistic Regression.

<a id="trang-19"></a>
### Trang 19. HOG: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 17 giây; lời nói 59 tiếng (giới hạn 68).*

Phần của em gồm HOG, Logistic Regression, ghép đặc trưng và cách chọn mô hình. HOG thầy đã dạy nên em chỉ nhắc ý chính: nó ghi lại hướng của đường viền theo từng vùng ảnh, nên giữ được hình dáng quả chuối. [Chỉ hình bên phải] Các ô nằm trên viền quả có hướng rất rõ, còn ô nền gần như trống.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Chuẩn hóa block giúp tới đâu?* Trả lời: Khi làm ảnh tối đi, HOG có chuẩn hóa giảm 0.0041 macro-F1, bỏ chuẩn hóa giảm 0.0793. Khi tăng sáng mạnh thì chuẩn hóa không cứu được (giảm 0.2155), vì nhiều điểm ảnh bị cháy sáng nên mất cạnh. Bảng: PL 49.
- *Nếu thầy hỏi: Quả bị che một phần thì sao?* Trả lời: Che 25% ảnh, HOG giảm 0.1917, vector cạnh Sobel giảm 0.6169. HOG chia theo ô nên chủ yếu các ô bị che thay đổi. Bảng: PL 56.

<a id="trang-20"></a>
### Trang 20. HOG: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 19 giây; lời nói 65 tiếng (giới hạn 76).*

Nhóm em giữ bộ tham số trong bài giảng nên số chiều giống ví dụ thầy đã tính. Chỗ khác là nhóm em tự cài HOG, để tắt được bước chuẩn hóa khi thử nghiệm. Nhóm em có đổi thử kích thước ảnh, kích thước cell và số hướng, nhưng không bộ nào tốt hơn rõ rệt nên vẫn dùng tham số của bài giảng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao giữ 64 × 128, cell 8, 9 hướng?* Trả lời: Nhóm đã dò kích thước ảnh, cell và số bin. Cell 16 kém hẳn (0.9594 so với 0.9853). Bộ tốt nhất chỉ hơn bộ của bài giảng 0.0009, chưa tới một độ lệch chuẩn, mà vector dài hơn nhiều nên nhóm giữ tham số bài giảng. Bảng: PL 84.
- *Nếu thầy hỏi: Ảnh vuông ép về 64 × 128 có làm méo quả không?* Trả lời: Có, nhưng mọi ảnh bị ép giống nhau. Thử ảnh 128 × 128 thì macro-F1 là 0.9861, so với 0.9853, tức gần như không đổi. Bảng: PL 53.
- *Nếu thầy hỏi: Code ở đâu, có đúng với thư viện không?* Trả lời: Code: src/features/hog.py, hàm hog_batch; tham số ở src/params.py, biến HOG. Khi mỗi điểm ảnh chỉ bỏ phiếu vào một bin, kết quả trùng với hàm hog của scikit-image. Bản nhóm dùng chia phiếu cho hai bin gần nhất như bài giảng, chỉ khác là tâm bin ở 10, 30, 50 độ thay vì 0, 20, 40 độ.

<a id="trang-21"></a>
### Trang 21. Logistic Regression: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 14 giây; lời nói 50 tiếng (giới hạn 56).*

Logistic Regression thầy cũng đã dạy. [Chỉ đường đen] Hình vẽ biên giữa Bangla và Champa trên hai đặc trưng màu. Nhóm em dùng thêm nó bên cạnh KNN, vì đặc trưng ít chiều như moment màu thì KNN tốt hơn, còn đặc trưng nhiều chiều như HOG thì Logistic Regression tốt hơn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Logistic Regression hay KNN tốt hơn?* Trả lời: Tùy số chiều. Moment màu (9 chiều): KNN 0.9716, Logistic Regression 0.9079. HOG (3780 chiều): KNN 0.9462, Logistic Regression 0.9853. Đo với KNN k = 5 và C = 1. Bảng: PL 65.

<a id="trang-22"></a>
### Trang 22. Logistic Regression: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 15 giây; lời nói 54 tiếng (giới hạn 60).*

Bài giảng minh họa với hai lớp và hàm sigmoid, còn nhóm em có bốn giống chuối nên dùng softmax. Mỗi chiều được đưa về cùng thang bằng z-score. Trung bình và độ lệch chuẩn chỉ lấy từ phần train của từng fold, để không lộ thông tin của ảnh dùng để chấm.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: C là gì?* Trả lời: C là nghịch đảo của mức phạt trọng số: C nhỏ thì phạt mạnh, trọng số bị ép nhỏ và mô hình đơn giản hơn; C lớn thì mô hình bám dữ liệu train hơn. Bảng: PL 80.
- *Nếu thầy hỏi: Vì sao z-score chỉ tính trên phần train của fold?* Trả lời: Nếu tính trên cả fold dùng để chấm thì mô hình đã biết trước một phần thông tin của ảnh cần đoán, điểm sẽ cao hơn thực tế.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/models/traditional.py, hàm make_clf; các mức C ở src/params.py, biến LOGREG_C.

<a id="trang-23"></a>
### Trang 23. Ghép đặc trưng: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 15 giây; lời nói 54 tiếng (giới hạn 60).*

Đặc trưng màu không biết quả cong hay thẳng, HOG không biết quả màu gì, nên nhóm em nối hai vector lại. Nhưng HOG có quá nhiều chiều. [Chỉ cột bên trái của biểu đồ] Nếu nối thẳng, màu chỉ góp khoảng 2 phần trăm vào khoảng cách giữa hai ảnh. Vì vậy phải cân lại hai phần trước khi nối.

<a id="trang-24"></a>
### Trang 24. Ghép đặc trưng: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 21 giây; lời nói 72 tiếng (giới hạn 84).*

Nhóm em chuẩn hóa từng phần riêng, chia cho căn bậc hai số chiều của phần đó, rồi mới nối. Nói đơn giản, phần nào dài thì mỗi chiều được tính nhẹ đi, nên màu và HOG góp ngang nhau. Để kiểm tra, nhóm em ghép mọi đặc trưng màu với mọi đặc trưng hình dạng bằng cả hai cách. Tính cả đặc trưng đơn là 1925 cấu hình.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chia cho √d?* Trả lời: Sau z-score mỗi chiều có phương sai 1, nên phần có d chiều góp khoảng d vào bình phương khoảng cách. Chia cho √d thì phần nào cũng góp 1.
- *Nếu thầy hỏi: Có số liệu nào cho thấy cách này tốt hơn không?* Trả lời: Có. Mỗi cách dùng tham số tốt nhất của nó thì chuẩn hóa từng phần hơn ở 26/30 cặp với Logistic Regression và 26/30 cặp với KNN. Bảng: PL 19.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/models/traditional.py, lớp BlockScaler; lưới ở src/experiments/quocduy/grid.py.

<a id="trang-25"></a>
### Trang 25. Đánh giá và chọn mô hình

*Người nói: Hoàng Quốc Duy (phần riêng). 24 giây; lời nói 84 tiếng (giới hạn 96).*

Với mô hình truyền thống, nhóm em gộp train và val thành dev, chia năm fold và giữ đúng tỉ lệ các giống chuối. Cấu hình có macro-F1 trung bình cao nhất được chọn. Khi thử thêm, cấu hình mới phải hơn quá một độ lệch chuẩn thì nhóm em mới đổi, vì chênh ít hơn có thể chỉ do cách chia fold. Tập test chỉ để báo cáo.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao cần ngưỡng một độ lệch chuẩn?* Trả lời: Điểm của 5 fold vốn đã lệch nhau. Chênh lệch nhỏ hơn mức đó có thể chỉ do cách chia fold. Quy tắc này nhóm đặt trước khi chạy các lưới bổ sung. Bảng: PL 9.
- *Nếu thầy hỏi: Sao không chọn theo test cho điểm cao hơn?* Trả lời: Khi đã dùng test để chọn thì điểm test không còn cho biết mô hình làm tốt tới đâu trên ảnh mới. Mô hình chốt được học lại trên train và val rồi mới chấm test.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/core/cv.py, hàm cv_eval; quy tắc ở src/experiments/chung/grid.py, hàm keep_or_replace.

**Chuyển người:** Tiếp theo, bạn Nguyễn Anh Khoa trình bày LeNet và VGG16.

<a id="trang-26"></a>
### Trang 26. LeNet: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 18 giây; lời nói 63 tiếng (giới hạn 72).*

Em trình bày hai mạng CNN. LeNet thầy đã dạy nên em chỉ nhắc một ý: ở phần màu và HOG, nhóm em tự chọn cách tính đặc trưng, còn ở đây mạng tự học bộ lọc từ ảnh train. [Chỉ hình] Hình là LeNet gốc cho ảnh chữ số. Nhóm em huấn luyện LeNet từ đầu, để làm mốc so với VGG16.

<a id="trang-27"></a>
### Trang 27. LeNet: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 19 giây; lời nói 68 tiếng (giới hạn 76).*

Các lớp Conv và Dense nhóm em giữ như bài giảng. Ảnh vào là ảnh màu, vì bốn giống chuối khác nhau nhiều ở màu vỏ, còn cỡ ảnh thì chọn bằng thực nghiệm. Lớp Conv đầu không đệm, vì sát mép ảnh hầu như chỉ có nền. Do ảnh lớn nên mạng có khoảng 1.6 triệu tham số, gần hết nằm ở lớp Dense đầu tiên.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Conv đầu không đệm? Có thử chưa?* Trả lời: Không đệm thì mỗi cạnh mất 2 điểm ảnh sát mép, hầu như chỉ là nền. Nhóm chưa chạy so sánh có đệm và không đệm.
- *Nếu thầy hỏi: 1.6 triệu tham số ở đâu ra?* Trả lời: Sau hai lần Conv và pooling còn 29 × 29 × 16 = 13456 giá trị. Lớp Dense 120 có (13456 + 1) × 120 = 1614840 tham số. Nhóm tính tay từng lớp, khớp với Keras. Code: src/models/cnn/models.py, hàm a_lenet. Bảng: PL 11.
- *Nếu thầy hỏi: Bài giảng cũng có LeNet cho ảnh màu?* Trả lời: Có, trang cuối bài CNN có bản nhận ảnh 32 × 32 × 3. Bảng này so với ví dụ chính, ảnh chữ số 28 × 28. Ảnh của nhóm vào ở thang 0-255, lớp Rescaling chia 255.

<a id="trang-28"></a>
### Trang 28. Transfer learning với VGG16: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 17 giây; lời nói 58 tiếng (giới hạn 68).*

Mạng thứ hai là VGG16, dùng theo transfer learning như thầy đã dạy. Phần tích chập đã học trên ImageNet được giữ nguyên, nhóm em chỉ thay và huấn luyện phần phân lớp. Nhóm em chọn cách này vì tập train chỉ khoảng 1700 ảnh, quá ít để học cả mạng từ đầu.

<a id="trang-29"></a>
### Trang 29. VGG16: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 18 giây; lời nói 63 tiếng (giới hạn 72).*

Phần phân lớp nhóm em lấy đúng ví dụ trong bài giảng. Ảnh vào phải xử lý giống lúc VGG16 học trên ImageNet, nên nhóm em trừ trung bình từng kênh và không chia 255. Chỗ khác bài giảng là nhóm em tính đặc trưng của phần đóng băng một lần rồi lưu lại, vì phần này không đổi.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao trừ trung bình mà không chia 255?* Trả lời: VGG16 được huấn luyện trên ImageNet với ảnh đã trừ trung bình từng kênh, thứ tự kênh BGR. Đưa ảnh khác thang vào thì đặc trưng rút ra không còn đúng.
- *Nếu thầy hỏi: Tính đặc trưng một lần có làm sai kết quả không?* Trả lời: Không. Phần tích chập đóng băng và ảnh train không bị biến đổi giữa các epoch, nên đặc trưng của mỗi ảnh luôn như nhau.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/models/cnn/models.py, hàm vgg16_features và a_vgg16_head; lưu đặc trưng: src/models/cnn/train.py, hàm backbone_features.

<a id="trang-30"></a>
### Trang 30. Huấn luyện CNN: cấu hình khảo sát và cấu hình chọn

*Người nói: Nguyễn Anh Khoa (phần riêng). 23 giây; lời nói 80 tiếng (giới hạn 92).*

Cột giữa là các giá trị nhóm em đã thử, hai cột bên phải là giá trị được chọn, em trình bày ở phần sau. Dừng sớm thầy đã dạy với loss trên val, nhóm em đổi sang macro-F1 cho thống nhất với cách chọn mô hình. Nhóm em không tăng cường dữ liệu. SGD dùng momentum 0.9, nhóm em không dò.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao lr, lô, bộ tối ưu là các giá trị này?* Trả lời: Chọn bằng thực nghiệm trên val, trung bình 3 seed: ba trang chọn cấu hình của LeNet và VGG16; bảng đầy đủ ở phụ lục. Bảng: PL 91.
- *Nếu thầy hỏi: Momentum của SGD chọn thế nào?* Trả lời: Dùng giá trị thường gặp là 0.9, không dò.
- *Nếu thầy hỏi: Dừng sớm cụ thể thế nào? Code ở đâu?* Trả lời: Dừng khi macro-F1 trên val không tăng sau 10 epoch (LeNet) hoặc 8 epoch (VGG16), giữ trọng số của epoch có macro-F1 trên val cao nhất. Code: src/models/cnn/train.py, lớp F1Checkpoint; tham số: src/params.py, CNN_TRAIN và CNN_FINAL.

**Chuyển người:** Tiếp theo, bạn Hoàng Quốc Duy tóm tắt điểm khác nhau giữa các phương pháp.

<a id="trang-31"></a>
### Trang 31. Điểm khác biệt giữa các phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 21 giây; lời nói 74 tiếng (giới hạn 84).*

Các phương pháp khác nhau nhất ở chỗ đặc trưng từ đâu ra. Màu, cạnh và HOG do người thiết kế, chỉ có bộ phân lớp phải học. LeNet phải học cả mạng nên cần nhiều ảnh nhất. [Chỉ cột Giữ vị trí] Màu bỏ hết vị trí, HOG giữ vị trí nhưng không biết màu, nên nhóm em ghép hai thứ lại.

**Chuyển người:** Bạn Nguyễn Thái Duy trình bày dữ liệu, độ đo và phần thực nghiệm đầu tiên.

<a id="trang-32"></a>
### Trang 32. Tiêu đề phần: Thực nghiệm

*Người nói: Nguyễn Thái Duy. Lướt qua, 0 giây.*

<a id="trang-33"></a>
### Trang 33. Bộ dữ liệu: nguồn ảnh

*Người nói: Nguyễn Thái Duy (phần chung). 17 giây; lời nói 58 tiếng (giới hạn 68).*

Nhóm em dùng bộ BananaImageBD, bản hai, mỗi ảnh là một quả chuối đặt trên giấy trắng. Tác giả có kèm một bản đã tăng cường, nhưng nếu lấy bản đó rồi mới chia thì bản biến đổi của ảnh test lọt vào train, điểm cao nhưng là điểm ảo. Vì vậy nhóm em chỉ dùng ảnh gốc.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao dùng Version 2 mà không Version 1?* Trả lời: Nhóm thêm 41 ảnh chỉ có ở Version 1 (đều là Champa) vào phần huấn luyện của 4 cấu hình truyền thống đã chốt. Macro-F1 5-fold không tăng ở cấu hình nào, mức giảm nhỏ hơn độ lệch chuẩn giữa các fold. Version 2 là bản tác giả cập nhật sau. Bảng: PL 17.
- *Nếu thầy hỏi: Vì sao không tăng cường dữ liệu?* Trả lời: Bản tăng cường sẵn của tác giả trộn ảnh gốc với bản biến đổi của nó; chia sau khi tăng cường thì bản biến đổi của ảnh test lọt vào train. Nhóm cũng không tự tăng cường khi huấn luyện, để mọi mô hình học trên cùng một tập ảnh và giữ đúng cách huấn luyện trong bài giảng.
- *Nếu thầy hỏi: Đo rò rỉ dữ liệu như thế nào?* Trả lời: Cùng histogram HSV + KNN, chia 80/20 năm lần. Tăng cường rồi mới chia: accuracy 0.9992; chia rồi mới tăng cường train: 0.9776. Với HOG thì hai cách gần như bằng nhau. Code: src/experiments/chung/data_leakage.py. Bảng: PL 31.

<a id="trang-34"></a>
### Trang 34. Bộ dữ liệu: chia train / val / test

*Người nói: Nguyễn Thái Duy (phần chung). 12 giây; lời nói 43 tiếng (giới hạn 48).*

Nhóm em chia một lần rồi giữ cố định. Tập test chỉ để chấm, không dùng để chọn cấu hình. Mô hình truyền thống học nhanh nên chọn bằng năm fold, CNN học lâu hơn nên chọn trên một tập val cố định.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao tỉ lệ 70 / 15 / 15 và 5 fold?* Trả lời: Val và test mỗi phần 371 ảnh, lớp ít nhất vẫn có 66 ảnh. 5 fold cho thêm độ lệch chuẩn để biết chênh lệch có đáng kể không. Code: src/experiments/chung/split_data.py, hàm make_splits; tham số ở src/params.py.
- *Nếu thầy hỏi: Mỗi quả chụp nhiều mặt, có tách theo quả không?* Trả lời: Không, bộ dữ liệu không ghi ảnh nào cùng một quả nên nhóm không tách được. Bỏ các ảnh test gần trùng với ảnh khác (đo bằng pHash) thì mô hình ghép vẫn đúng hết, nhưng cách đo này bỏ sót cùng một quả chụp mặt khác, nên nhóm ghi đây là hạn chế.

<a id="trang-35"></a>
### Trang 35. Độ đo đánh giá

*Người nói: Nguyễn Thái Duy (phần chung). 16 giây; lời nói 56 tiếng (giới hạn 64).*

Độ đo thì thầy đã dạy, em chỉ nói vì sao chọn macro-F1. Champa nhiều ảnh gấp hơn hai lần Bangla, nên mô hình lúc nào cũng đoán Champa vẫn có accuracy khoảng bốn mươi phần trăm. Macro-F1 tính riêng từng giống rồi mới lấy trung bình, nên lộ ra lỗi này.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Macro-F1 tính bằng công thức nào?* Trả lời: Tính F1 từng lớp rồi lấy trung bình cộng (như scikit-learn), không phải lấy F1 của precision trung bình và recall trung bình. Bảng: PL 16.

<a id="trang-36"></a>
### Trang 36. Màu và cạnh: chọn cấu hình trên dev

*Người nói: Nguyễn Thái Duy (phần riêng). 16 giây; lời nói 56 tiếng (giới hạn 64).*

Với màu, tăng số bin của histogram HSV gần như không giúp gì. CCV với mức chia như bài giảng còn kém histogram, nhưng chia mịn hơn thì nó lên cao nhất, nên nhóm em chọn CCV. Với cạnh, Roberts cao nhất nhưng chỉ hơn Sobel rất ít, nên em không dám nói Roberts tốt hơn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn CCV mà không giữ histogram HSV?* Trả lời: Nhóm đặt quy tắc trước khi chạy: chỉ thay khi cấu hình mới hơn quá một độ lệch chuẩn. CCV hơn 0.0054, độ lệch chuẩn là 0.0051, nên thay. Chênh này chỉ vừa vượt ngưỡng. Bảng: PL 4.
- *Nếu thầy hỏi: Sao cạnh dùng KNN còn màu dùng Logistic Regression?* Trả lời: Mỗi đặc trưng đều chạy cả hai bộ phân lớp rồi lấy cái cao hơn trên dev. Cạnh Roberts: KNN 0.9550 ± 0.0147, Logistic Regression 0.9309 ± 0.0086. Bảng: PL 1.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/experiments/thaiduy/color_grid.py và edge_grid.py (lưới chính), src/experiments/thaiduy/grid.py, hàm luoi_so_bin và luoi_ccv (dò số bin, dò CCV).

<a id="trang-37"></a>
### Trang 37. Đặc trưng màu: đánh giá trên test và phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 13 giây; lời nói 47 tiếng (giới hạn 52).*

Trên test, mô hình màu chỉ sai một ảnh trong 371 ảnh. Đó là quả Sagor này, bị đoán thành Bangla. CCV chỉ dựa vào màu nên không dùng được dáng quả. Các mô hình nhìn hình dạng như HOG thì đoán đúng ảnh này.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Mô hình có chắc chắn với ảnh sai này không?* Trả lời: Xác suất của lớp Bangla là 0.88, tức là khá chắc mà vẫn sai.
- *Nếu thầy hỏi: Chỉ sai 1 ảnh, có phải mô hình quá tốt không?* Trả lời: Bộ dữ liệu này dễ: mỗi giống chụp trên nền gần giống nhau, và đặc trưng màu tính cả nền. Trang nhìn quả hay nhìn nền nói rõ hạn chế này.

<a id="trang-38"></a>
### Trang 38. Đặc trưng cạnh: đánh giá trên test và phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 17 giây; lời nói 60 tiếng (giới hạn 68).*

Mô hình cạnh sai 12 ảnh, phần lớn là quả Sagor bị đoán thành Bangla hoặc Champa. Nhìn các ảnh này, mỗi quả nằm một hướng, mà vector cạnh cộng theo hàng và cột nên phụ thuộc hướng đặt quả. Nó cũng không biết màu vỏ. Theo em, đó là hai lý do khiến nó kém mô hình màu.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao hình không ghi xác suất?* Trả lời: KNN với k = 1 chỉ lấy nhãn của một láng giềng nên xác suất luôn bằng 1, không cho biết mô hình chắc hay không.
- *Nếu thầy hỏi: Vì sao vector cạnh phụ thuộc hướng đặt quả?* Trả lời: Mỗi chiều là tổng độ lớn gradient trên một hàng hoặc một cột. Xoay quả thì các biên rơi vào hàng, cột khác, nên vector đổi dù vẫn là quả đó.

<a id="trang-39"></a>
### Trang 39. Phân đoạn: so các cách tách nền

*Người nói: Nguyễn Thái Duy (phần riêng). 19 giây; lời nói 65 tiếng (giới hạn 76).*

Bộ dữ liệu không có mask chuẩn, nên nhóm em đo gián tiếp: mask của một quả chuối nên là một mảng liền, ít lỗ. Hình dưới là một quả Sagor. Các cách trên ảnh xám và cả k-means đều khoét lỗ giữa quả, còn Otsu trên khoảng cách màu thì gần như không. Thêm hậu xử lý thì mask còn đúng một mảnh.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Ít mảnh, ít lỗ thì đã chắc là mask đúng chưa?* Trả lời: Chưa chắc. Hai chỉ số này chỉ cho biết mask có liền hay không; bộ dữ liệu không có mask chuẩn nên nhóm xem thêm bằng mắt. Mask có thể dính một phần bóng đổ cạnh quả.
- *Nếu thầy hỏi: Sao k-means cũng dùng màu mà kém hơn?* Trả lời: k-means gom điểm ảnh thành 2 cụm; phần vỏ bóng sáng gần màu nền có thể rơi vào cụm nền và tạo lỗ. Otsu trên khoảng cách so từng điểm ảnh với màu nền đo ở viền ảnh. Bảng: PL 8.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/experiments/thaiduy/segment.py, hàm tach_nen; các cách tách nền ở src/core/segmentation.py.

<a id="trang-40"></a>
### Trang 40. Mô hình nhìn quả hay nhìn nền?

*Người nói: Nguyễn Thái Duy (phần riêng). 23 giây; lời nói 82 tiếng (giới hạn 92).*

Ở đây nhóm em giữ cấu hình, chỉ đổi vùng ảnh cho mô hình học. Khi chỉ thấy bốn góc ảnh, gần như toàn nền, HOG vẫn đạt khoảng 0.97, cao hơn cả khi chỉ thấy quả. Nghĩa là mỗi giống được chụp trên nền khá riêng, và mô hình có dựa vào nền. Theo em đây là hạn chế lớn nhất của bộ dữ liệu.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Tạo ảnh chỉ vùng chuối thế nào? Bốn góc có dính quả không?* Trả lời: Dùng mask ở trang trước: histogram chỉ đếm điểm ảnh trong mask; với HOG thì phần nền được tô một màu trung vị. Bốn góc ghép lại thành ảnh 128 × 128, trung bình 2.5% điểm ảnh ở góc có thể dính quả, như góc của ảnh Sagor trong hình.
- *Nếu thầy hỏi: Vậy sao không tách nền rồi mới phân loại?* Trả lời: Nhóm có thử. Tô phẳng nền, chọn lại đặc trưng và bộ phân lớp thì tốt nhất đạt 0.9928 ± 0.0029, ảnh gốc đạt 0.9964 ± 0.0031, nên theo điểm dev nhóm giữ ảnh gốc. Điểm cao này có phần nhờ nền. Bảng: PL 85.
- *Nếu thầy hỏi: Sao dùng histogram HSV mà không dùng CCV đã chọn? Code ở đâu?* Trả lời: Thực nghiệm này chạy trước khi dò CCV. CCV cũng tính trên cả ảnh nên cũng có thể dựa vào nền. Code: src/experiments/thaiduy/segment.py, hàm thien_lech_nen.

**Chuyển người:** Mời bạn Hoàng Quốc Duy trình bày kết quả HOG và ghép đặc trưng.

<a id="trang-41"></a>
### Trang 41. HOG: chọn cấu hình trên dev

*Người nói: Hoàng Quốc Duy (phần riêng). 19 giây; lời nói 66 tiếng (giới hạn 76).*

Sang thực nghiệm của em, đầu tiên là HOG. [Chỉ dòng in đậm] Cao nhất là Logistic Regression, macro-F1 trên dev đạt 0.9861. Các mức C khác và KNN chỉ kém một chút, chưa vượt mức dao động giữa các fold, nên em không nói dòng này hơn hẳn. Còn so với các vector cạnh của bạn Thái Duy thì HOG tốt hơn rõ.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn C = 0.1 khi các mức gần như ngang nhau?* Trả lời: Vì macro-F1 trung bình cao nhất, đúng tiêu chí đã đặt ra. Nhóm không nói nó hơn hẳn các mức khác. Bảng: PL 80.
- *Nếu thầy hỏi: Có thử tham số HOG khác không?* Trả lời: Có, dò kích thước ảnh, cell và số bin. Bộ tốt nhất đạt 0.9871, hơn chưa tới một độ lệch chuẩn nên giữ. Bảng: PL 84.

<a id="trang-42"></a>
### Trang 42. Ghép đặc trưng: chọn cấu hình trên dev

*Người nói: Hoàng Quốc Duy (phần riêng). 17 giây; lời nói 60 tiếng (giới hạn 68).*

[Chỉ dòng đầu] Tốt nhất là histogram H-S ghép với HOG, macro-F1 trên dev đạt 0.9964. Đặc trưng màu nào ghép thêm HOG cũng tốt lên, còn ghép với vector cạnh thì chỉ một nửa tốt lên. Có vài cấu hình khác bám rất sát, nên em không nói đây là lựa chọn duy nhất đúng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: C = 100 là mức lớn nhất đã thử, sao không tăng nữa?* Trả lời: Nhóm đã tăng: C = 1000 đạt 0.9940, C = 10000 đạt 0.9951, đều không hơn C = 100 (0.9964). Vector đã bị chia cho √d nên cần C lớn hơn bình thường. Bảng: PL 80.
- *Nếu thầy hỏi: Cấu hình này có hơn hẳn các cấu hình khác không?* Trả lời: Không. Có 8 cấu hình khác nằm trong một độ lệch chuẩn. Mô hình màu dùng CCV sau khi dò thêm tham số cũng đạt 0.9967, coi như ngang. Bảng: PL 4.
- *Nếu thầy hỏi: Vì sao không ghép cả màu, cạnh và HOG?* Trả lời: Đã thử, bộ ba tốt nhất đạt 0.9963, không hơn cặp đã chọn. Bảng: PL 83.

<a id="trang-43"></a>
### Trang 43. Chọn theo accuracy hay macro-F1?

*Người nói: Hoàng Quốc Duy (phần riêng). 19 giây; lời nói 68 tiếng (giới hạn 76).*

Giống Champa nhiều ảnh nhất, nên em kiểm tra xem accuracy có đáng tin không. [Chỉ hàng đầu] Ở đây ảnh nào cũng đoán là Champa, mà accuracy vẫn được khoảng 40 phần trăm. [Chỉ hàng hai] Hàng này nhìn accuracy thì ổn, nhưng gần một nửa số ảnh Sagor bị đoán sai. Macro-F1 tính các giống ngang nhau nên lộ ra chuyện đó, vì vậy nhóm em chọn theo nó.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao không cân bằng lại lớp?* Trả lời: Vì chưa cần: mô hình ghép không dùng trọng số lớp mà recall thấp nhất vẫn là 0.9947. Bảng: PL 67.
- *Nếu thầy hỏi: Vì sao dòng đầu có recall 0?* Trả lời: Ba lớp còn lại không ảnh nào được đoán đúng nên recall và F1 của chúng đều bằng 0, kéo macro-F1 xuống 0.1435.
- *Nếu thầy hỏi: Code ở đâu?* Trả lời: Code: src/experiments/quocduy/imbalance.py, hàm lech_lop.

<a id="trang-44"></a>
### Trang 44. HOG: đánh giá trên test và phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 17 giây; lời nói 61 tiếng (giới hạn 68).*

Trên test, HOG chỉ sai 3 ảnh. [Chỉ ảnh bên trái] Ảnh Sabri này bị đoán thành Sagor, và hơn một nửa số mô hình cũng sai. [Chỉ hai ảnh còn lại] Hai ảnh kia lẫn giữa Sagor và Bangla. Cả ba quả đều có nhiều vết đen. HOG chỉ nhìn ảnh xám, nên em đoán mép các vết đen bị tính như cạnh và làm nhiễu hình dáng quả.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Sao biết lỗi là do vết đen?* Trả lời: Nhóm chỉ quan sát trên ba ảnh sai, chưa làm thí nghiệm riêng, nên đây là phỏng đoán. Cơ sở là HOG tính trên ảnh xám, mép vết đen cũng cho gradient lớn.
- *Nếu thầy hỏi: Vì sao Sagor và Bangla hay lẫn?* Trả lời: Cộng cả 6 mô hình, Sagor bị đoán thành Bangla là kiểu nhầm nhiều nhất trên test. Với HOG, xác suất của hai ảnh này thấp hơn ảnh Sabri, tức mô hình còn phân vân. Bảng: PL 27.

<a id="trang-45"></a>
### Trang 45. Ghép đặc trưng: đánh giá trên test và phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 23 giây; lời nói 81 tiếng (giới hạn 92).*

Mô hình ghép đúng hết ảnh test. Em không coi đây là hoàn hảo, vì tập test nhỏ và cùng bộ dữ liệu với ảnh train. [Chỉ hình] Để phân tích lỗi, em lấy 7 ảnh bị sai khi chấm trên dev, hay gặp nhất là Champa thành Sagor. Có quả gần như đen nên màu không còn giúp được, có ảnh nền trắng xóa khác hẳn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Đúng hết test thì có đáng nghi không?* Trả lời: Điểm trên dev cũng rất cao (0.9964) nên không bất thường. Nhưng test chỉ có 371 ảnh, cùng bộ dữ liệu với train, nên không kết luận được là mô hình không bao giờ sai.
- *Nếu thầy hỏi: Ảnh sai khi chấm 5-fold trên dev nghĩa là gì?* Trả lời: Mỗi ảnh dev được đoán bởi mô hình của fold không học ảnh đó, nên các lỗi này là lỗi trên ảnh mô hình chưa thấy. Bảng: PL 30.

**Chuyển người:** Tiếp theo, bạn Nguyễn Anh Khoa trình bày thực nghiệm của LeNet và VGG16.

<a id="trang-46"></a>
### Trang 46. LeNet: chọn ảnh vào và learning rate

*Người nói: Nguyễn Anh Khoa (phần riêng). 21 giây; lời nói 74 tiếng (giới hạn 84).*

Nhóm em đã thử ba cỡ ảnh và ba mức learning rate, mỗi cấu hình chạy ba seed rồi lấy trung bình trên val. Kết quả là learning rate ảnh hưởng nhiều hơn cỡ ảnh. Ở mức một phần trăm, có lần mạng đoán mọi ảnh vào cùng một lớp. Ở mức một phần nghìn, ba cỡ ảnh gần như ngang nhau, nhóm em chọn cấu hình cao nhất là ảnh 128.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Ba cỡ ảnh gần ngang nhau, sao vẫn lấy 128?* Trả lời: Nhóm theo một quy tắc chung: lấy cấu hình có trung bình 3 seed cao nhất trên val. Chênh lệch nhỏ hơn dao động giữa các seed nên không nói ảnh 128 tốt hơn hẳn. Bảng: PL 89.
- *Nếu thầy hỏi: Quy tắc chọn có đặt trước khi chạy không?* Trả lời: Không, quy tắc cho CNN đặt sau khi đã xem kết quả lưới, nên có thể lạc quan hơn một quy tắc ghi trước. Đây là hạn chế. Test không dùng để chọn.
- *Nếu thầy hỏi: Vì sao chạy 3 seed?* Trả lời: Vì một lần chạy dao động mạnh: ảnh 128, lr 1e-2, một seed đạt 0.8839, hai seed kia chỉ đoán một lớp. Code: src/experiments/khoa/grid_cnn.py.

<a id="trang-47"></a>
### Trang 47. LeNet: chọn bộ tối ưu và kích thước lô

*Người nói: Nguyễn Anh Khoa (phần riêng). 19 giây; lời nói 65 tiếng (giới hạn 76).*

Bài giảng dùng Adam. Nhóm em muốn biết SGD có tốt hơn không, nên đã thử cả hai với ba kích thước lô, riêng SGD thử thêm ba mức learning rate. Kết quả cao nhất trên val là SGD, learning rate một phần nghìn, lô 16, đạt 0.9689, hơn Adam một chút. Vì vậy nhóm em chọn cấu hình này.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Cấu hình này trên test có tốt hơn Adam không?* Trả lời: Không. Trung bình 3 seed trên test, SGD đạt 0.9583, Adam lô 32 đạt 0.9712: chọn theo val không bảo đảm test. Nhóm vẫn giữ, vì test không dùng để chọn. Bảng: PL 89.
- *Nếu thầy hỏi: Sao không thử lr lớn hơn cho SGD?* Trả lời: Ở lần chạy thử với lr 1e-1, LeNet không học được, đa số lần chạy đoán mọi ảnh vào một lớp, nên không đưa vào lưới.
- *Nếu thầy hỏi: Momentum bao nhiêu? Code ở đâu?* Trả lời: SGD dùng momentum 0.9, giá trị thường dùng, không dò. Code: src/experiments/khoa/grid_cnn.py; các mức thử: src/params.py, OPT_GRID và BATCH_GRID.

<a id="trang-48"></a>
### Trang 48. VGG16: chọn learning rate và bộ tối ưu

*Người nói: Nguyễn Anh Khoa (phần riêng). 23 giây; lời nói 80 tiếng (giới hạn 92).*

Với VGG16, nhóm em thử learning rate của Adam trước, rồi lấy mức tốt nhất để thử tiếp kích thước lô và so với SGD. Kết quả cao nhất là Adam, learning rate một phần nghìn, lô 16, nên nhóm em chọn, dù coi như ngang với lô 32. SGD ở mức một phần trăm thì không học được. Nhóm em đoán do đặc trưng VGG16 có giá trị lớn, nhưng chưa kiểm tra.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao SGD lr 1e-2 không học được?* Trả lời: Giả thuyết, chưa thí nghiệm: đặc trưng VGG16 chưa chuẩn hóa nên giá trị lớn, bước cập nhật quá mạnh. Loss trên val thành NaN chỉ ở lô 16. Bảng: PL 92.
- *Nếu thầy hỏi: Các ô “–” sao không chạy?* Trả lời: Nhóm dò learning rate trước với lô 32, rồi chỉ lấy mức tốt nhất để thử tiếp kích thước lô.
- *Nếu thầy hỏi: Có thử lr nhỏ hơn không?* Trả lời: Có, Adam lr 1e-5 đạt 0.9523 trên val, thấp hơn. Code: src/experiments/khoa/grid_cnn.py. Bảng: PL 90.

<a id="trang-49"></a>
### Trang 49. Lượng dữ liệu huấn luyện

*Người nói: Nguyễn Anh Khoa (phần riêng). 22 giây; lời nói 76 tiếng (giới hạn 88).*

Lúc nãy em nói VGG16 hợp với tập train nhỏ, trang này là để kiểm tra. Nhóm em cho hai mạng học trên một phần tư, một nửa và toàn bộ tập train. Chỉ với khoảng 400 ảnh, VGG16 đã ngang LeNet học trên toàn bộ. LeNet học từ đầu nên tăng nhiều hơn khi thêm ảnh. Phần này mới chạy một seed, nên nhóm em chỉ xem xu hướng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao không dùng cấu hình đã chọn?* Trả lời: Thực nghiệm này chạy với cấu hình ban đầu: LeNet ảnh 64, Adam lr 1e-3; VGG16 Adam lr 1e-4. Mục đích là xem xu hướng, không dùng để chọn mô hình. Bảng: PL 76.
- *Nếu thầy hỏi: Vì sao VGG16 ở 50% không hơn 25%?* Trả lời: Chênh lệch rất nhỏ, chỉ một seed nên coi như ngang. Code: src/experiments/khoa/cnn.py, hàm cnn_luong_du_lieu.

<a id="trang-50"></a>
### Trang 50. CNN: đánh giá trên test

*Người nói: Nguyễn Anh Khoa (phần riêng). 21 giây; lời nói 74 tiếng (giới hạn 84).*

Trên test, VGG16 chỉ sai 2 ảnh, ít hơn hẳn LeNet. Lần chạy này của VGG16 là seed cao nhất, nên nhóm em ghi thêm trung bình ba seed ở cột cuối. Với LeNet, cấu hình dùng Adam ở bước trước lại cao hơn trên test. Nhóm em vẫn giữ cấu hình đã chọn trên val, vì nếu xem test rồi mới chọn thì kết quả không còn khách quan.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Adam tốt hơn trên test, sao không đổi sang Adam?* Trả lời: Test không dùng để chọn. Val chỉ có 371 ảnh nên chọn theo val không bảo đảm test; nhóm báo cáo thẳng điều này. Bảng: PL 89.
- *Nếu thầy hỏi: Vì sao có cột trung bình 3 seed?* Trả lời: Với VGG16, seed 42 là seed cao nhất trong ba seed, nên chỉ nêu một seed thì hơi lạc quan. Bảng: PL 92.
- *Nếu thầy hỏi: CNN có học lại trên train + val không?* Trả lời: Không. Val dùng để dừng sớm nên phải để riêng. Mô hình truyền thống thì học lại trên train + val. Code: src/experiments/chung/final_eval.py.

<a id="trang-51"></a>
### Trang 51. LeNet: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 18 giây; lời nói 64 tiếng (giới hạn 72).*

LeNet sai nhiều nhất ở giống Sagor, bị đoán thành Champa hoặc Bangla. Nhóm em xem lại thì phần lớn ảnh sai là quả đã chín, nhiều mảng thâm đen che mất màu vỏ. Nhóm em nghĩ đây là lý do mạng nhầm, nhưng chưa kiểm tra riêng. Nhiều ảnh sai vẫn có xác suất cao, nên xác suất cao chưa chắc là đúng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Sao biết lỗi do vết thâm?* Trả lời: Đây là nhận xét khi xem đủ 14 ảnh sai, chưa có thí nghiệm riêng. Bảng: PL 29.
- *Nếu thầy hỏi: Giống nào có recall thấp nhất?* Trả lời: Sagor, recall 0.9103.
- *Nếu thầy hỏi: Hình chọn 6 ảnh thế nào?* Trả lời: Mỗi cặp nhầm lấy ít nhất một ảnh, ưu tiên ảnh mạng tự tin nhất. Code: src/experiments/chung/error_figs.py, hàm pick.

<a id="trang-52"></a>
### Trang 52. VGG16: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 21 giây; lời nói 74 tiếng (giới hạn 84).*

VGG16 chỉ sai hai ảnh, và cả hai quả đều có kích thước khác thường. Quả Sabri thường nhỏ, còn quả này to và có nhiều mảng đen, nên bị đoán thành Sagor. Ngược lại, quả Bangla này nhỏ và vàng tươi, nên bị đoán thành Sabri. LeNet cũng sai đúng như vậy. Có thể mạng dựa một phần vào kích thước quả, nhưng đây mới là nhận xét trên hai ảnh.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vậy mạng phân biệt giống bằng kích thước quả?* Trả lời: Có thể một phần. Đây mới là nhận xét trên hai ảnh, chưa có thí nghiệm riêng.
- *Nếu thầy hỏi: Diện tích quả tính thế nào?* Trả lời: Lấy từ mask tách nền của các ảnh train và val, trung bình theo từng giống. Bảng: PL 70.
- *Nếu thầy hỏi: Có mô hình nào khác sai ảnh Sabri này không?* Trả lời: Có, 4 trong 6 mô hình cuối đoán ảnh này thành Sagor.

<a id="trang-53"></a>
### Trang 53. So sánh 6 mô hình trên test

*Người nói: Nguyễn Anh Khoa (phần chung). 17 giây; lời nói 58 tiếng (giới hạn 68).*

Đây là sáu mô hình trên cùng tập test. Histogram màu ghép với HOG đúng toàn bộ. Tuy vậy màu, HOG và VGG16 cũng chỉ sai vài ảnh, nên nhóm em không nói cái nào hơn hẳn trong nhóm này. Khác biệt rõ là ở vector cạnh và LeNet, mỗi mô hình sai hơn mười ảnh.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Mô hình ghép đạt 1.0000, có phải hoàn hảo không?* Trả lời: Không. Kết quả này chỉ đúng với 371 ảnh test chụp cùng điều kiện với ảnh huấn luyện. Khi thêm nhiễu, macro-F1 của nó giảm mạnh (trang độ bền). Bảng: PL 79.
- *Nếu thầy hỏi: So như vậy có công bằng không?* Trả lời: Cùng tập test và cùng độ đo. Mô hình truyền thống học lại trên train + val; CNN chỉ học trên train vì val dùng để dừng sớm. CNN báo cáo lần chạy seed 42. Code: src/experiments/chung/final_eval.py.

<a id="trang-54"></a>
### Trang 54. Ma trận nhầm lẫn trên test

*Người nói: Nguyễn Anh Khoa (phần chung). 10 giây; lời nói 35 tiếng (giới hạn 40).*

[Chỉ hàng Sagor của vector cạnh và LeNet] Hơn một nửa số lượt sai là quả Sagor bị đoán thành Bangla hoặc Champa. Lỗi này gần như chỉ có ở vector cạnh và LeNet; bốn mô hình còn lại chỉ mắc hai lần.

<a id="trang-55"></a>
### Trang 55. Độ bền khi ảnh bị biến đổi

*Người nói: Nguyễn Anh Khoa (phần chung). 18 giây; lời nói 64 tiếng (giới hạn 72).*

Nhóm em biến đổi ảnh test rồi chấm lại, không huấn luyện lại. Mô hình ghép đúng hết ảnh gốc, nhưng khi thêm nhiễu macro-F1 chỉ còn 0.1716. Mô hình màu thì hỏng khi ảnh tối đi. VGG16 không đứng đầu trên ảnh gốc, nhưng là mô hình duy nhất không giảm sâu ở phép nào.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Cạnh và HOG thì sao?* Trả lời: Cạnh: làm tối 0.6907, làm sáng 0.9012, thêm nhiễu 0.0850, xoay 30 độ 0.7301, che 25% 0.7548. HOG: làm tối 0.9867, làm sáng 0.7755, thêm nhiễu 0.4842, xoay 30 độ 0.5051, che 25% 0.8047. Cả hai đều có phép làm macro-F1 xuống dưới 0.5. Bảng: PL 79.
- *Nếu thầy hỏi: Biến đổi ảnh như thế nào?* Trả lời: Nhân kênh V với 0.6 hoặc 1.4, cộng nhiễu Gauss σ = 10, xoay 30 độ, che 25% ảnh. Chỉ áp lên ảnh test, không huấn luyện lại. Code: src/core/transforms.py, hàm apply_transform.

<a id="trang-56"></a>
### Trang 56. Chương trình demo

*Người nói: Nguyễn Anh Khoa (phần chung). 80 giây; lời nói 51 tiếng (giới hạn 322).*

Nhóm em xin chạy thử chương trình. [Tab 1: ảnh Sabri Kola, Dự đoán] Em đưa vào một ảnh test, chương trình trả về tên giống và xác suất của bốn lớp. [Tab 2: ảnh Champa Kola, Chạy tất cả] Cùng một ảnh, em chạy LeNet và mô hình ghép để so. [Tab 6: LeNet, Tính metric] Tab này chấm lại cả tập test, số ra khớp với bảng lúc nãy.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao demo không có VGG16?* Trả lời: File mô hình VGG16 nặng, còn demo cần nạp nhanh trên CPU. LeNet và mô hình ghép đều nhỏ. Code: app/app.py, app/core.py.

<a id="trang-57"></a>
### Trang 57. Tiêu đề phần: Nhận xét và kết luận

*Người nói: Nguyễn Anh Khoa. Lướt qua, 0 giây.*

<a id="trang-58"></a>
### Trang 58. Nhận xét: ưu điểm và hạn chế

*Người nói: Nguyễn Anh Khoa (phần chung). 19 giây; lời nói 68 tiếng (giới hạn 76).*

Không mô hình nào tốt ở mọi mặt. Mô hình ghép có điểm test cao nhất nhưng yếu khi ảnh có nhiễu. LeNet chịu nhiễu tốt, đổi lại điểm trên ảnh gốc thấp nhất. Nếu ảnh chụp giống bộ dữ liệu thì nhóm em chọn mô hình ghép, còn nếu điều kiện chụp thay đổi thì chọn VGG16.

**Chuyển người:** Bạn Nguyễn Thái Duy trình bày kết luận.

<a id="trang-59"></a>
### Trang 59. Kết luận

*Người nói: Nguyễn Thái Duy (phần chung). 19 giây; lời nói 65 tiếng (giới hạn 76).*

Nhóm em đã so sáu mô hình trong cùng điều kiện. Hạn chế lớn nhất là nền ảnh: chỉ nhìn bốn góc, gần như không thấy quả, mô hình vẫn đoán đúng phần lớn. Vì vậy điểm cao ở đây chưa chắc giữ được khi chụp chỗ khác. Hướng tiếp theo là chụp thêm trên nhiều loại nền và chia dữ liệu theo từng quả.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Bốn góc ảnh là thí nghiệm gì?* Trả lời: Cắt bốn góc 64 x 64, gần như không có quả chuối, rút HOG rồi đưa vào Logistic Regression, chấm bằng 5-fold trên dev. Điểm cao cho thấy điều kiện chụp của mỗi giống khác nhau. Code: src/experiments/thaiduy/segment.py.

<a id="trang-60"></a>
### Trang 60. Tài liệu tham khảo

*Người nói: Nguyễn Thái Duy (phần chung). 8 giây; lời nói 29 tiếng (giới hạn 32).*

Đây là các tài liệu chính, danh sách đầy đủ có trong báo cáo. Nhóm em có dùng công cụ AI hỗ trợ và đã khai báo ở đây.

<a id="trang-61"></a>
### Trang 61. Cảm ơn thầy và các bạn đã lắng nghe

*Người nói: Nguyễn Thái Duy (phần chung). 4 giây; lời nói 13 tiếng (giới hạn 16).*

Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe.

## 3. Kịch bản demo (80 giây, trang 56)

Lời nói của demo nằm ở trang 56 phía trên; chữ trong ngoặc vuông là thao tác. Mục này ghi phần chuẩn bị và cách xử lý khi được yêu cầu chạy ảnh khác.

Demo có hai mô hình: LeNet (đúng cấu hình đã chốt, ảnh vào 128 × 128) và mô hình ghép. VGG16 không có trong demo vì file nặng.

Chuẩn bị trước buổi báo cáo:

- Chạy `python app/app.py`, mở trình duyệt ở http://127.0.0.1:7860. Lần dự đoán đầu của mỗi mô hình mất vài giây để nạp, nên bấm thử một lần trước khi lên trình bày.
- Ở tab 6, chọn LeNet, bấm **Tính metric** một lần cho tập test để lần bấm trên lớp ra ngay.
- Chỉ dùng các ảnh ví dụ có sẵn trong demo; nhóm đã chạy thử và biết kết quả.
- Ảnh ví dụ Sagor Kola bị LeNet đoán thành Bangla Kola (một trong các ảnh sai ở trang 51). Kịch bản không dùng ảnh này. Nếu được yêu cầu chạy thì nói trước là mô hình sai ảnh này.

| Bước | Thao tác | Ý chính khi nói |
|---|---|---|
| 1 | Tab **1. Dự đoán**: ảnh ví dụ Sabri Kola, bấm **Dự đoán** | tên giống và xác suất của bốn lớp |
| 2 | Tab **2. So sánh mô hình**: ảnh ví dụ Champa Kola, bấm **Chạy tất cả mô hình** | LeNet và mô hình ghép cùng trả về Champa Kola |
| 3 | Tab **6. Đánh giá theo metric**: chọn LeNet, bấm **Tính metric** | chấm lại cả tập test, macro-F1 0.9583, khớp bảng ở trang 53 |
| thêm | Tab **4. Thử độ bền**, mẫu "Nhiễu σ=10", mô hình LeNet (chỉ khi thầy hỏi về độ bền) | khi thêm nhiễu, LeNet còn 0.9546, mô hình ghép chỉ còn 0.1716 |
| thêm | Tab **3. Giải thích (Grad-CAM)** (chỉ khi thầy hỏi) | xem câu Q14 ở mục 5.3 |

**Khi thầy hoặc các bạn yêu cầu chạy một ảnh khác:**

1. Nói trước dự đoán của mình. Ảnh một quả chuối thuộc bốn giống, nền trơn: "Em nghĩ chương trình sẽ nhận đúng." Ảnh khác (giống khác, quả khác, cả nải, nền phức tạp): "Ảnh này nằm ngoài phạm vi bài toán. Chương trình vẫn chạy và trả về một trong bốn giống, vì đầu ra chỉ có bốn lớp."
2. Chạy ảnh. Chương trình không báo lỗi với ảnh nào.
3. Nếu bị hỏi kết quả với ảnh ngoài phạm vi là đúng hay sai: "Ảnh này không thuộc bốn giống nên không có nhãn đúng để so. Muốn chương trình trả lời 'không phải bốn giống này' thì phải thêm lớp thứ năm, phần đó nhóm em chưa làm."
4. Không nói ảnh ngoài phạm vi sẽ có xác suất thấp; xác suất vẫn có thể rất cao. Dòng nhắc "không chắc chắn" chỉ hiện khi xác suất cao nhất dưới ngưỡng `app/core.py:37` (`LOW_CONF`), đây là quy ước của demo.
5. Không tự chọn ảnh khó để chạy.

## 4. Nếu thầy cắt giờ

Bỏ qua các trang ý tưởng của phương pháp đã học (11, 13, 15, 17, 19, 21, 26, 28). Nếu vẫn thiếu giờ thì mỗi người mở trang kết quả của mình và nói đoạn dưới đây (60 đến 90 giây), rồi chuyển thẳng tới trang so sánh (53), hạn chế (58) và kết luận (59).

**Nguyễn Thái Duy** (mở trang 40):

> Phần của em là đặc trưng màu, đặc trưng cạnh, KNN và tách nền. Các phương pháp này thầy đã dạy nên em chỉ nói chỗ nhóm em làm khác. Với màu, bài giảng chia CCV thành 64 màu, nhóm em dò lại trên dev thì chia 512 màu tốt hơn, và cao hơn cả histogram HSV. Mô hình màu này chỉ sai 1 ảnh test. Với cạnh, nhóm em so cả bốn toán tử, Roberts cao nhất nhưng chỉ hơn Sobel rất ít. Với KNN, bài giảng gợi ý k bằng số lớp cộng một, nhóm em thử thì k bằng 1 tốt hơn. Mô hình cạnh sai 12 ảnh test, phần lớn là quả Sagor, vì vector cạnh không biết màu và đổi theo hướng đặt quả. Cuối cùng, em tách quả khỏi nền để xem mô hình dựa vào đâu. Bài giảng chạy Otsu trên ảnh xám, nhưng vỏ chuối vàng sáng gần bằng nền nên bị cắt mất một phần. Nhóm em chạy Otsu trên khoảng cách màu tới nền thì mask gần đủ quả. Chỉ cho xem bốn góc ảnh, gần như không có quả, HOG vẫn đạt macro-F1 0.9679. Nghĩa là mỗi giống được chụp trên nền khá riêng, và em thấy đây là hạn chế lớn nhất của bộ dữ liệu.

**Hoàng Quốc Duy** (mở trang 42):

> Phần của em là HOG, Logistic Regression, ghép đặc trưng và cách chọn mô hình. HOG thì nhóm em tự cài, có đổi thử kích thước ảnh, cell và số hướng, nhưng không bộ nào hơn rõ nên giữ tham số bài giảng. Logistic Regression trong bài giảng có hai lớp, nhóm em có bốn giống nên dùng softmax. Phần nhóm em làm thêm nhiều nhất là ghép màu với HOG. HOG có hơn ba nghìn chiều, histogram màu chỉ có 64 chiều, nối thẳng thì HOG lấn át màu. Vì vậy nhóm em chuẩn hóa từng phần, chia cho căn bậc hai số chiều rồi mới nối, để hai phần góp ngang nhau. Nhóm em ghép thử ba mươi cặp, đặc trưng màu nào ghép thêm HOG cũng tốt lên. Mọi cấu hình truyền thống được chọn bằng năm fold trên dev theo macro-F1, vì dữ liệu lệch lớp nên accuracy có thể che mất một giống bị nhận kém. Test không dùng để chọn. Kết quả là HOG một mình sai 3 ảnh test, ghép thêm màu thì không sai ảnh nào. Em không coi đó là hoàn hảo, vì tập test nhỏ và cùng bộ dữ liệu với ảnh train. Khi thêm nhiễu vào ảnh, macro-F1 của mô hình ghép chỉ còn 0.1716.

**Nguyễn Anh Khoa** (mở trang 50):

> Phần của em là hai mạng CNN. LeNet nhóm em giữ các lớp như bài giảng, nhưng nhận ảnh màu và học từ đầu. VGG16 thì giữ nguyên phần tích chập đã học trên ImageNet, chỉ huấn luyện phần phân lớp. Learning rate, bộ tối ưu và kích thước lô đều chọn bằng thực nghiệm trên val, không lấy sẵn, mỗi cấu hình chạy ba seed rồi lấy trung bình. Bài giảng dừng sớm theo loss, nhóm em dừng theo macro-F1 vì đó là độ đo dùng để chọn. Trên test, VGG16 sai 2 ảnh, LeNet sai 14 ảnh, một nửa là quả Sagor, phần lớn là quả chín có mảng thâm. LeNet kém hơn vì phải học từ đầu với ít ảnh. Nhóm em có thử cho học ít ảnh đi, thì VGG16 với một phần tư số ảnh đã ngang LeNet học trên toàn bộ. Khi làm ảnh tối đi, thêm nhiễu, xoay hay che bớt thì VGG16 cũng là mô hình bền nhất trong các mô hình của nhóm. Có một điểm em nói thẳng: LeNet dùng Adam lại cao hơn trên test so với cấu hình nhóm em chọn. Nhóm em vẫn giữ cấu hình chọn trên val, vì test không dùng để chọn.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file) và chỗ trong code dạng `file:dòng`. Thầy bảo mở code thì mở đúng dòng đó; tham số nằm ở `src/params.py`. "PL k" là số trang phụ lục của bộ slide.

Khi trả lời: nói con số trước rồi chỉ vào bảng hoặc dòng code. Câu nào chưa có thực nghiệm thì nói là chưa có, không đoán. Đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: đầu vào là ảnh một quả chuối, đầu ra là một trong bốn giống kèm xác suất. Nhóm không tìm vị trí quả. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về một nhãn. Bốn nhãn: `src/config.py:15` (`CLASS_NAMES`).

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần, xem bảng dưới (bảng gốc: `src/params.py:91` (`INPUT_SCALE`)). Trong hai CNN, chỉ LeNet chia 255, và việc chia nằm trong mô hình (`src/models/cnn/models.py:25` (`layers.Rescaling(1 / 255.0, name="rescale")(inp)`)). VGG16 nhận 0-255 rồi trừ trung bình ImageNet, không chia 255 (`src/models/cnn/models.py:47` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`)).

| Thành phần | Thang giá trị | Nơi trong code |
|---|---|---|
| Ảnh đọc vào, mọi mô hình | RGB uint8 0-255, resize 256×256 (cv2.INTER_AREA) | `src/core/data.py:33` (`cv2.COLOR_BGR2RGB`); `src/core/data.py:35` (`interpolation=cv2.INTER_AREA`) |
| Histogram RGB/HSV/H-S | đếm trên 0-255 (H của OpenCV: 0-179), chia tổng = 1; trước bộ phân lớp: z-score | `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`); `src/features/color.py:17` (`h / max(h.sum(), 1e-9)`); `src/models/traditional.py:31` (`[StandardScaler()]`) |
| Moment màu | H/179, S/255, V/255 → 0-1 | `src/features/color.py:42` (`1 / 179.0, 1 / 255.0, 1 / 255.0`) |
| Màu chủ đạo | RGB/255 → 0-1 | `src/features/color.py:54` (`astype(np.float32) / 255.0`) |
| Vector cạnh | ảnh xám 0-255, không chia; z-score trước bộ phân lớp | `src/features/edge.py:21` (`g = gray.astype(np.float32)`) |
| HOG | ảnh xám 0-255; chuẩn hóa L2 theo block nên không phụ thuộc thang | `src/features/hog.py:69` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)`) |
| a_lenet | 0-255 vào, lớp Rescaling(1/255) trong mô hình → 0-1 | `src/models/cnn/models.py:25` (`layers.Rescaling(1 / 255.0`) |
| a_vgg16 | 0-255, trừ trung bình ImageNet từng kênh, không chia 255 | `src/models/cnn/models.py:47` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`); `src/params.py:58` (`IMAGENET_MEAN_RGB`) |

**C3. Tham số đặt ở đâu? Seed bao nhiêu, vì sao 70/15/15, vì sao 5 fold?**
Tham số ở `src/params.py`. Seed 42 (`src/params.py:13` (`SEED`)), tỉ lệ (0.7, 0.15, 0.15) (`src/params.py:15` (`SPLIT`)), phân tầng theo lớp; lệnh chia ở `src/experiments/chung/split_data.py:28` (`train_test_split(df, test_size=0.30`). Train có 1729 ảnh, val và test mỗi tập 371 ảnh: val đủ để chọn cấu hình CNN mà test vẫn đủ để chấm. 5 fold (`src/params.py:17` (`N_FOLDS`)) cho thêm độ lệch chuẩn, để biết một chênh lệch có đáng kể hay không.

**C4. Cross-validation làm thế nào?**
Mô hình truyền thống: 5-fold phân tầng trên dev (train + val), xáo trộn với seed cố định (`src/core/cv.py:20` (`StratifiedKFold(n_splits, shuffle=True, random_state=seed)`)). Mỗi fold học lại cả bước z-score lẫn bộ phân lớp (`src/models/traditional.py:72` (`return make_pipeline(*steps)`)), nên trung bình và độ lệch chuẩn chỉ tính trên phần train của fold đó. CNN học lâu nên không chạy cross-validation: học trên train, chọn trên val, mỗi cấu hình chạy 3 seed (`src/params.py:82` (`CNN_SEEDS`)).

**C5. Có rò rỉ tập test không?**
Test không dùng để chọn cấu hình. Truyền thống chọn bằng 5-fold trên dev, CNN chọn theo trung bình macro-F1 val của 3 seed (`src/experiments/chung/grid.py:430` (`def pick_cell`)) và dừng sớm cũng theo val (`src/models/cnn/train.py:92` (`class F1Checkpoint`)). Bảng CNN có cột test của 3 seed, chỉ để báo cáo. Điều nhóm tự khai: mỗi quả được chụp nhiều mặt mà bộ dữ liệu không ghi ảnh nào cùng một quả, nên ảnh cùng quả có thể nằm ở cả train và test. Rò rỉ kiểu tăng cường trước khi chia thì nhóm đã đo và tránh (PL 31).

**C6. Vì sao dùng macro-F1 làm độ đo chính?**
Dữ liệu lệch lớp: Champa 994 ảnh, Bangla 444 ảnh. Luôn đoán Champa thì accuracy vẫn được 0.4024, còn macro-F1 chỉ 0.1435. Macro-F1 tính F1 từng lớp rồi lấy trung bình cộng (`src/core/metrics.py:25` (`"macro_f1": float(f1_score(y_true, y_pred, average="macro"`)), nên lớp bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: PL 16.

**C7. Đúng hết 371 ảnh test có đáng tin không? Có quá khớp không?**
Chỉ mô hình ghép đúng hết. Trên dev, chấm 5-fold thì nó đạt 0.9964, tức là vẫn có ảnh sai (trang 45). Test chỉ có 371 ảnh, chụp cùng điều kiện với ảnh train, nên không kết luận được là mô hình hoàn hảo. Khi thêm nhiễu, macro-F1 của nó còn 0.1716 (trang 55).

**C8. Phần của nhóm khác tài liệu tham khảo ở đâu?**
Bài báo dùng cùng bộ dữ liệu chia fold trên bản đã tăng cường; nhóm chia trên ảnh gốc trước, và đo được mức điểm ảo do rò rỉ. Nhóm kiểm tra thêm hai việc bài báo không làm: mô hình nhìn quả hay nhìn nền, và độ bền khi ảnh bị biến đổi. Bảng so sánh ở PL 15. Không so trực tiếp điểm số vì hai bên chia dữ liệu khác nhau.

**C9. Độ bền đo thế nào?**
Lấy ảnh test, biến đổi rồi chấm lại, không huấn luyện lại. Năm phép: nhân kênh V với 0.6 và 1.4, nhiễu Gauss σ = 10, xoay 30 độ, che 25% ảnh (`src/core/stress.py:10` (`STRESS = `)). Đủ 6 mô hình ở PL 79, ảnh ví dụ ở PL 78. Đây là biến đổi bằng máy, không thay được ảnh chụp thật ở chỗ khác.

**C10. Nhóm dùng AI vào việc gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang 60): dùng Claude Code và Codex CLI. AI đề xuất kế hoạch thí nghiệm, dàn ý slide, câu hỏi dự trù; hỗ trợ viết code, chạy thí nghiệm, soạn nháp báo cáo và slide, rà soát chéo. Nhóm xem và duyệt trước khi dùng; số liệu do code của nhóm chạy ra, lưu trong `results/`. Mỗi người phải giải thích được code phần mình khi được chỉ vào.

**C11. Dataset nhóm tự chụp hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự trên Mendeley Data, giấy phép CC BY 4.0, 2471 ảnh gốc. Nhóm chỉ chia lại thành train, val, test; danh sách ảnh ở `data/splits/`. Có thử thêm ảnh của Version 1, kết quả không tốt hơn (PL 17).

**C12. Chạy trên máy nào? Chạy lại trên máy khác có ra cùng số không?**
CNN huấn luyện trên WSL2 với GPU RTX 4060; đánh giá cuối chạy trên Windows bằng CPU, cùng phiên bản thư viện. Hai cấu hình màu quyết định việc đổi sang CCV đã tính trên cả hai máy và ra cùng số. Riêng vector cạnh với Logistic Regression lệch giữa các lần chạy ở chữ số thập phân thứ ba.

**C13. Vì sao không dùng mô hình mạnh hơn?**
Nhóm giữ trong phạm vi môn học: KNN, Logistic Regression, LeNet, VGG16 đóng băng. Lý do là phạm vi, không phải vì đã so và thấy phương pháp khác kém; nhóm không có số của phương pháp khác nên không kết luận.

### 5.2 Nguyễn Thái Duy

**T1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
8 bin là mức của bài giảng (`src/params.py:22` (`HSV_BINS`)). Nhóm dò thêm 4 và 16 bin (`src/params.py:79` (`COLOR_BINS_GRID`)). 16 bin đạt 0.9927 ± 0.0034 so với 0.9913 ± 0.0051 của 8 bin: hơn chưa tới một độ lệch chuẩn mà số chiều gấp 8 lần, nên giữ 8 (PL 2).

**T2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
Ảnh 8 bit thì H chạy 0-179 (độ chia đôi), S và V 0-255 (`src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`)). V là độ sáng nên bỏ đi thì ít phụ thuộc ánh sáng. Nhân V với 0.6, Logistic Regression trên histogram HSV còn 0.3181, trên histogram H-S vẫn 0.9587 (PL 36). Code: `src/features/color.py:28` (`def hs_hist`).

**T3. Histogram có chuẩn hóa không? Moment màu và màu chủ đạo là gì?**
Mỗi histogram chia cho tổng nên tổng bằng 1 (`src/features/color.py:17` (`h / max(h.sum(), 1e-9)`)); trước bộ phân lớp còn z-score (`src/models/traditional.py:31` (`[StandardScaler()]`)). Moment màu gồm trung bình, độ lệch chuẩn và moment bậc ba của từng kênh, 9 chiều (`src/features/color.py:35` (`def color_moments`)). Màu chủ đạo là tâm cụm k-means với k = 3 trên ảnh thu nhỏ 64 × 64, khởi tạo k-means++ (`src/features/color.py:57` (`cv2.KMEANS_PP_CENTERS`)). So các đặc trưng màu: PL 40.

**T4. CCV khác histogram ở đâu? Đổi từ histogram HSV sang CCV có đáng tin không?**
CCV tách mỗi màu thành phần nằm trong vùng liền đủ lớn và phần rời rạc (`src/features/color.py:86` (`coherent = sizes[lab] >= tau`)), nên biết màu có tụ thành mảng hay không; histogram thì không. Nhóm dò số mức màu và ngưỡng (`src/params.py:84` (`CCV_GRID`)). Cấu hình tốt nhất đạt 0.9967 ± 0.0020, histogram HSV đạt 0.9913 ± 0.0051, chênh +0.0054. Nói thẳng là chênh này chỉ vừa vượt một độ lệch chuẩn, nên quyết định sát ngưỡng (PL 4; bảng dò: PL 3).

**T5. Mặt nạ Roberts, Prewitt, Sobel khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 lấy hiệu theo đường chéo. Prewitt và Sobel 3 × 3, Sobel có trọng số 2 ở giữa nên làm trơn hơn. Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở `src/features/edge.py:10` (`KERNELS`); độ lớn gradient ở `src/features/edge.py:27` (`return np.sqrt(gx * gx + gy * gy)`).

**T6. Vector cạnh 512 chiều gồm những gì? Vì sao chọn Roberts dù nó nhạy nhiễu?**
Tổng độ lớn gradient theo 256 hàng nối với 256 cột (`src/features/edge.py:36` (`return np.concatenate([mag.sum(1), mag.sum(0)])`)). Chọn theo điểm dev với KNN: Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138, Laplacian 0.9406 ± 0.0135. Chênh giữa Roberts, Prewitt và Sobel nhỏ hơn độ lệch chuẩn. Khi thêm nhiễu thì Roberts kém bền hơn (PL 46); trên ảnh test có nhiễu σ = 10, mô hình cạnh còn 0.0850. Ảnh thật nhiều nhiễu thì nên dùng Prewitt hoặc Sobel.

**T7. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh trắng đen và thêm hai ngưỡng phải chọn. Vector của nhóm cộng độ lớn gradient theo hàng và cột nên dùng thẳng gradient (`src/features/edge.py:19` (`def gradient_magnitude`)). Nhóm chưa thử Canny.

**T8. Vì sao KNN dùng k = 1? k nhỏ có nhạy nhiễu không?**
k chọn bằng thực nghiệm trên dev trong các mức (1, 3, 5, 7, 9) (`src/params.py:37` (`KNN_K`)). k = 1 cao nhất ở cả ba đặc trưng đã thử; ví dụ HOG đạt 0.9665 ± 0.0110 so với 0.9462 ± 0.0074 khi k = 5 (PL 5). Lưu ý: mỗi quả chụp nhiều mặt, nên láng giềng gần nhất có khi là ảnh khác của chính quả đó; với quả hoàn toàn mới, k tốt nhất có thể khác.

**T9. Vì sao Manhattan? Hellinger là gì? KNN có cần chuẩn hóa không?**
Cần, vì các chiều khác thang. Lưới thử 4 cách (`src/params.py:48` (`KNN_SCALINGS`)). Với cạnh Roberts cùng z-score, Manhattan đạt 0.9550, Euclidean 0.9116. Hellinger lấy căn bậc hai của histogram đã chia tổng rồi tính Euclidean (`src/models/traditional.py:22` (`def _sqrt_l1`)); bài giảng có nhắc, chỉ dùng cho đặc trưng không âm. Với histogram HSV thì Hellinger tốt nhất trong bốn cách (PL 6).

**T10. KNN có huấn luyện không? K-D Tree, Ball Tree có cho kết quả khác không?**
Không học tham số, chỉ lưu đặc trưng ảnh train rồi tính khoảng cách lúc dự đoán. K-D Tree và Ball Tree (đã học) cho cùng láng giềng với cách so với mọi ảnh, chỉ khác tốc độ. HOG có 3780 chiều nên cây gần như không loại được nhánh nào: đoán 420 ảnh mất 2318.0 ms so với 76.2 ms (PL 7; `src/experiments/thaiduy/knn.py:179` (`KNeighborsClassifier(5, algorithm=alg, n_jobs=1).fit(X[tr], y[tr])`)).

**T11. Otsu chọn ngưỡng thế nào? Đánh giá mask bằng gì khi không có mask chuẩn?**
Otsu thử mọi ngưỡng và lấy ngưỡng làm phương sai giữa hai nhóm điểm ảnh lớn nhất. Nhóm chạy Otsu trên khoảng cách màu Lab tới màu nền, màu nền lấy ở viền ảnh rộng 8 điểm ảnh (`src/core/segmentation.py:54` (`def otsu_color_distance`)). Không có mask chuẩn nên nhóm đếm số mảnh rời và tỉ lệ lỗ. Số mảnh rời trung bình: Otsu trên ảnh xám 2.9, Otsu trên khoảng cách màu 2.5 (PL 8).

**T12. Hậu xử lý mask gồm gì? Mask có sai không?**
Phép đóng lấp khe nhỏ, phép mở bỏ chấm vụn, giữ vùng liền lớn nhất rồi lấp lỗ (`src/core/segmentation.py:66` (`def clean`)). Mask vẫn có thể dính một phần bóng đổ cạnh quả; nhóm chỉ xem bằng mắt, không có mask chuẩn để đo.

**T13. Mô hình nhìn quả hay nhìn nền, thử thế nào?**
Giữ cấu hình, đổi vùng ảnh dùng để học và dự đoán. HOG: toàn ảnh 0.9861, chỉ vùng chuối 0.8844, chỉ bốn góc ảnh 64 × 64 0.9679. Góc ảnh trung bình chỉ 2.5% điểm ảnh có thể dính quả. Vậy nền cũng cho biết giống (PL 70). Code: `src/experiments/thaiduy/segment.py:87` (`def thien_lech_nen`).

**T14. Vậy sao không tách nền trước rồi mới phân loại?**
Có thử: tô phẳng nền, cắt theo khung bao quanh quả, và cả hai (`src/params.py:77` (`VUNG_ANH_LEVELS`)), mỗi kiểu chọn lại đặc trưng và bộ phân lớp. Tốt nhất với nền phẳng là 0.9928 ± 0.0029, dùng cả ảnh là 0.9964 ± 0.0031, nên theo điểm dev nhóm giữ cả ảnh (PL 85). Điểm cao này có phần nhờ nền, nhóm ghi là hạn chế.

### 5.3 Hoàng Quốc Duy

**Q1. HOG: vì sao 64 × 128, cell 8, 9 hướng? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc (`src/params.py:34` (`HOG`)). 64 × 128 với cell 8 có 8 × 16 cell; block 2 × 2 cell trượt một cell cho 7 × 15 block; mỗi block 4 cell × 9 hướng = 36 số; 7 × 15 × 36 = 3780 (`src/features/hog.py:84` (`def hog_dim`)). Nhóm có dò cả ba tham số (`src/params.py:75` (`HOG_GRID`)): bộ tốt nhất đạt 0.9871 ± 0.0045 so với 0.9861 ± 0.0069, hơn chưa tới một độ lệch chuẩn nên giữ (PL 84).

**Q2. Hướng gradient có dấu hay không dấu? HOG tự cài có khớp thư viện không?**
Không dấu, 0 đến 180 độ (`src/features/hog.py:39` (`% 180.0`)). Mỗi điểm ảnh chia độ lớn gradient cho hai hướng gần nhất như bài giảng (`src/features/hog.py:48` (`if soft:`)). Khi tắt bước chia phiếu, bản tự cài trùng với hàm hog của scikit-image, lệch cỡ 10⁻⁷ trên 20 ảnh; chạy `python -m src.features.hog` để xem (`src/features/hog.py:94` (`from skimage.feature import hog as sk_hog`)).

**Q3. Chuẩn hóa block của HOG để làm gì?**
Để khử thay đổi độ sáng kiểu nhân đều (`src/features/hog.py:69` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True) + eps ** 2)`)). Làm ảnh tối đi (V × 0.6), có chuẩn hóa thì macro-F1 giảm 0.0041, bỏ chuẩn hóa giảm 0.0793 (PL 49). Tăng sáng mạnh thì nhiều điểm ảnh chạm 255, mất cạnh, chuẩn hóa không cứu được.

**Q4. C trong Logistic Regression là gì? Vì sao HOG dùng C = 0.1 còn ghép dùng C = 100?**
C là nghịch đảo của mức phạt trọng số: C lớn thì phạt nhẹ. Các mức thử: (0.01, 0.1, 1.0, 10.0, 100.0) (`src/params.py:39` (`LOGREG_C`)), mỗi bộ đặc trưng chọn C riêng. Mô hình ghép cần C lớn vì mỗi phần đã bị chia cho √d, giá trị nhỏ đi nên phải bớt phạt (PL 20). Code: `src/models/traditional.py:59` (`def make_clf`).

**Q5. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nhóm đã thử thêm (1000.0, 10000.0) (`src/params.py:73` (`LOGREG_C_EXT`)). C = 100 đạt 0.9964 ± 0.0031, C = 1000 đạt 0.9940 ± 0.0045, C = 10000 đạt 0.9951 ± 0.0028, nên giữ C = 100 (PL 80).

**Q6. Chuẩn hóa từng phần là gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó (`src/models/traditional.py:51` (`np.full(d, 1.0 / np.sqrt(d))`), lớp `src/models/traditional.py:41` (`class BlockScaler`)). Sau z-score mỗi chiều có phương sai 1, nên phần d chiều góp khoảng d vào bình phương khoảng cách; chia √d thì phần nào cũng góp khoảng 1. Mỗi cách dùng tham số tốt nhất của nó, Logistic Regression trung bình đạt 0.9776 so với 0.9713 khi nối thẳng (PL 19).

**Q7. Vì sao ghép màu với HOG mà không ghép với vector cạnh? Ghép cả ba thì sao?**
Đặc trưng màu nào ghép thêm HOG cũng tốt lên, còn ghép vector cạnh thì chỉ một nửa tốt lên. Histogram H-S một mình đạt 0.9854, ghép HOG lên 0.9964 (PL 21). Ghép cả ba tốt nhất đạt 0.9963 ± 0.0023, không hơn nên không thêm (PL 83).

**Q8. Vì sao ghép histogram H-S mà không ghép CCV, khi mô hình màu dùng CCV?**
Đã thử: CCV ghép HOG đạt 0.9938 ± 0.0028, histogram H-S ghép HOG đạt 0.9964 ± 0.0031, nên giữ H-S (PL 4). H-S cũng ít chiều hơn và bỏ kênh V nên ít phụ thuộc độ sáng. Bước chốt cấu hình: `src/experiments/quocduy/select.py:76` (`def main`).

**Q9. Vì sao accuracy chưa đủ? Có số liệu không?**
HOG với KNN k = 31 có accuracy 0.8843 nhưng recall của Sagor chỉ 0.5516: gần một nửa số ảnh Sagor bị đoán sai mà accuracy không cho thấy (PL 67; `src/experiments/quocduy/imbalance.py:27` (`def lech_lop`)). Với sáu mô hình cuối thì accuracy và macro-F1 chênh rất ít.

**Q10. Sao không lấy cấu hình có điểm test cao nhất?**
Đã dùng test để chọn thì điểm test không còn cho biết mô hình làm tốt tới đâu trên ảnh mới, vì mình đã chọn đúng cấu hình may mắn trên tập đó. Nhóm chọn bằng 5-fold trên dev (`src/core/cv.py:25` (`def cv_eval`)), rồi học lại trên train + val và chấm test (`src/experiments/chung/final_eval.py:118` (`def main`)).

**Q11. Quy tắc "hơn quá một độ lệch chuẩn" đặt lúc nào?**
Trước khi chạy các lưới bổ sung của mô hình truyền thống (`docs/ke-hoach-thuc-nghiem.md` mục 14): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn giữa các fold (`src/experiments/chung/grid.py:423` (`def keep_or_replace`)). Quy tắc chỉ dẫn tới một lần đổi, ở mô hình màu (PL 9). Đây là ngưỡng nhóm tự đặt, không phải kiểm định thống kê.

**Q12. Mô hình ghép không sai ảnh test nào, vậy ảnh trên trang phân tích lỗi lấy ở đâu?**
Trang 45 dùng ảnh sai khi chấm 5-fold trên dev: mỗi ảnh được đoán bởi mô hình của fold không học ảnh đó (`src/experiments/chung/error_figs.py:110` (`def fusion_oof`)). Đủ mọi ảnh sai: PL 30.

**Q13. Khi nào Logistic Regression thua KNN?**
Khi đặc trưng ít chiều. Moment màu 9 chiều: KNN 0.9716, Logistic Regression 0.9079. HOG 3780 chiều: KNN 0.9462, Logistic Regression 0.9853 (k = 5, C = 1; PL 65). Với vector cạnh 512 chiều thì KNN lại hợp hơn.

**Q14. Dự phòng: Grad-CAM (không có trên slide chính)**
Grad-CAM cho biết vùng nào của ảnh làm tăng điểm của lớp được dự đoán. Cách tính: lấy gradient của điểm lớp đó theo các bản đồ đặc trưng của lớp tích chập cuối, lấy trung bình gradient mỗi kênh làm trọng số, cộng các kênh có trọng số rồi qua ReLU thành bản đồ nhiệt (Selvaraju và cộng sự, 2017).
Mở ở đâu: demo, tab **3. Giải thích (Grad-CAM)**, chọn ảnh ví dụ, bấm **Tạo bản đồ nhiệt**; code `app/core.py:85` (`gradcam`), trọng số ở `app/core.py:111` (`w = tf.reduce_mean(g, axis=(1, 2))`); slide dự phòng PL 10. Chỉ chạy được với LeNet, vì mô hình ghép không có lớp tích chập.
Nếu thầy hỏi "sao vùng nóng nằm cả trên nền?": "Dạ đúng, ở nhiều ảnh vùng nóng nằm trên nền quanh quả. Bộ dữ liệu này mỗi giống được chụp trên nền khá riêng, nên mạng có thể đã dùng cả nền để đoán. Điều này khớp với thí nghiệm bốn góc ảnh ở trang 40: gần như không thấy quả mà HOG vẫn đoán đúng phần lớn. Một ảnh Grad-CAM thì chỉ là gợi ý, nhóm em kết luận dựa vào thí nghiệm kia."

### 5.4 Nguyễn Anh Khoa

**K1. LeNet của bài giảng nhận ảnh xám, sao nhóm dùng ảnh màu? Vì sao ảnh 128?**
Bốn giống khác nhau nhiều ở màu vỏ nên nhóm giữ màu; lớp ra đổi thành bốn lớp (`src/models/cnn/models.py:21` (`def a_lenet`)). Cỡ ảnh thử 32, 64, 128 (`src/experiments/chung/grid.py:374` (`CNN_RUNS`)), 128 có trung bình trên val cao nhất dù chỉ hơn rất ít (PL 89). Nhóm chưa thử huấn luyện trên ảnh xám.

**K2. Lớp tích chập thứ hai của LeNet có bao nhiêu tham số?**
(5 × 5 × 6 + 1) × 16 = 2416: mỗi bộ lọc 5 × 5 đi qua 6 kênh vào, thêm một bias, có 16 bộ lọc. Số này không đổi theo cỡ ảnh. Với ảnh 128, cả mạng có 1628216 tham số, gần hết ở lớp Dense đầu (PL 11). Lớp này ở `src/models/cnn/models.py:28` (`layers.Conv2D(16, 5, activation="relu", name="conv2")`).

**K3. Learning rate, kích thước lô và bộ tối ưu chọn thế nào?**
LeNet: thử cỡ ảnh cùng learning rate trước, rồi bộ tối ưu cùng kích thước lô. VGG16: learning rate trước, rồi bộ tối ưu cùng lô. Các mức thử: `src/params.py:86` (`OPT_GRID`), `src/params.py:87` (`BATCH_GRID`), `src/params.py:81` (`SCRATCH_LRS`). Mỗi cấu hình chạy 3 seed, lấy cấu hình có trung bình macro-F1 trên val cao nhất (`src/experiments/chung/grid.py:430` (`def pick_cell`)). Bảng đầy đủ: PL 91, PL 92.

**K4. Momentum 0.9 của SGD là gì? Có dò không?**
Momentum cộng dồn gradient của các bước trước để bước cập nhật bớt dao động. 0.9 là giá trị thường dùng, nhóm đặt cố định, không dò (`src/models/cnn/train.py:149` (`return keras.optimizers.SGD(lr, momentum=0.9)`)).

**K5. Sao không thử learning rate lớn hơn cho SGD?**
Có chạy thử SGD với learning rate 1e-1 trên LeNet, đa số lần chạy mạng đoán mọi ảnh vào một lớp, nên không đưa vào lưới. Lần chạy thử này không lưu trong `results/` nên nhóm chỉ kể lại, không dẫn số.

**K6. LeNet chọn SGD theo val nhưng trên test Adam cao hơn. Vậy chọn có đúng không?**
Đúng theo quy tắc, nhưng không giúp ích trên test. SGD lô 16: val 0.9689 ± 0.0027, test 0.9583 ± 0.0005. Adam lô 32: val 0.9633 ± 0.0035, test 0.9712 ± 0.0064. Val chỉ có 371 ảnh nên chọn theo val không bảo đảm test. Nhóm vẫn giữ, vì đổi theo test thì điểm test không còn khách quan (SGD: PL 91, Adam: PL 89).

**K7. SGD với learning rate 1e-2 trên VGG16 thì sao?**
Không học được: val chỉ 0.0983 ± 0.0323, tức là gần như đoán một lớp (PL 92). Nhóm đoán do đặc trưng của VGG16 có giá trị lớn nên bước cập nhật quá mạnh, nhưng chưa kiểm tra.

**K8. Quy tắc chọn CNN có đặt trước khi chạy không?**
Không. Quy tắc "trung bình 3 seed trên val cao nhất" đặt sau khi đã xem kết quả lưới, nên có thể lạc quan hơn quy tắc đặt trước. Đây là hạn chế, báo cáo có ghi. Test không dùng để chọn.

**K9. VGG16 cần ảnh ở thang nào? Đóng băng nghĩa là gì trong code?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh (`src/params.py:58` (`IMAGENET_MEAN_RGB`)), không chia 255. Đóng băng là đặt `trainable = False`, trọng số phần tích chập không cập nhật (`src/models/cnn/models.py:49` (`m.trainable = False`)). Phần phân lớp gồm Flatten, Dense 1024, Dense 256, softmax 4 (`src/models/cnn/models.py:53` (`def a_vgg16_head`)): học 25954564 trên tổng 40669252 tham số.

**K10. Điểm test của VGG16 có lạc quan không?**
Hơi lạc quan. Bảng so sánh dùng seed 42, là seed cao nhất, đạt 0.9933; trung bình 3 seed là 0.9879 ± 0.0038. Trang 50 ghi cả hai. Code lấy cấu hình đã chốt: `src/models/cnn/runs.py:39` (`def final_run`).

**K11. Hai CNN nhìn quả hay nhìn nền?**
Thay nền ảnh val bằng một màu rồi cho mạng đoán lại: VGG16 từ 0.9933 còn 0.9254, LeNet từ 0.9695 còn 0.9340 (PL 14). Mạng vẫn đúng phần lớn khi chỉ còn quả, nên có dùng quả; phần giảm có thể do mạng cũng dựa một phần vào nền, hoặc do ảnh nền một màu khác ảnh lúc học. Code: `src/experiments/khoa/segment_cnn.py:18` (`def thien_lech_nen_cnn`).

**K12. Embedding của CNN có tốt hơn đặc trưng thủ công không?**
Không. Embedding VGG16 chưa học trên chuối, dò bộ phân lớp bằng 5-fold trên dev, đạt 0.9928 ± 0.0012; đặc trưng ghép đạt 0.9964 ± 0.0031 (PL 12; `src/params.py:88` (`EMBEDDINGS`)).

**K13. CNN có bền hơn đặc trưng thủ công không?**
Bền hơn với nhiễu, không phải với mọi phép. Trên val, nhiễu σ = 10: LeNet 0.9668, VGG16 0.9746, HOG 0.4606. Nhưng khi che 25% ảnh thì LeNet chỉ còn 0.4075 (PL 13).

**K14. Dừng sớm làm thế nào? Khác bài giảng ở đâu?**
Bài giảng dừng khi loss trên val không giảm nữa. Nhóm tính macro-F1 trên val sau mỗi epoch, lưu trọng số tốt nhất, dừng khi macro-F1 không tăng sau một số epoch rồi nạp lại trọng số đó (`src/models/cnn/train.py:92` (`class F1Checkpoint`); số epoch chờ ở `src/params.py:54` (`CNN_TRAIN`)). Vòng huấn luyện: `src/models/cnn/train.py:155` (`def fit_loop`).

**K15. Transfer learning giúp được bao nhiêu khi ít dữ liệu?**
Chỉ học trên 25% tập train, VGG16 đạt 0.9704, LeNet 0.9230 trên val. Học đủ tập train, LeNet lên 0.9678 (PL 76). Thực nghiệm này dùng cấu hình ban đầu, một seed, nên chỉ xem xu hướng.

### 5.5 Về cách làm việc của nhóm

Các câu này nhóm tự chuẩn bị theo đúng thực tế, vì có thể bị yêu cầu mở lên cho xem:

- Nhóm trao đổi qua kênh nào, họp ở đâu, bao lâu một lần?
- Ai làm phần nào, ai ghép code? (Thái Duy: màu, cạnh, KNN, phân đoạn; Quốc Duy: HOG, Logistic Regression, ghép, chọn mô hình; Khoa: CNN. Bảng thí nghiệm theo người ở `results/OWNERS.md`, lệnh chạy ở README.)
- Phần nào nhóm tự viết, phần nào dùng thư viện? (mục 7.2 của báo cáo)
- Mã nguồn tổ chức thế nào? (README: `src/core`, `src/features`, `src/models`, `src/experiments/<người>`, `src/reporting`; tham số ở `src/params.py`)
- Không nói "mỗi người chạy một máy": xem câu C12.

## 6. Những điểm cần nhớ khi báo cáo

- Phương pháp đã học thì nói nhanh nó là gì, rồi nói chỗ nhóm làm khác và vì sao. Trình bày lại bài giảng thì bị trừ điểm.
- Hellinger, K-D Tree, Ball Tree, dừng sớm, Otsu đều có trong bài giảng. Momentum của SGD là phần thêm, nói một câu là giá trị thường dùng.
- Mỗi lựa chọn đều chỉ được vào một bảng thực nghiệm trên slide hoặc phụ lục.
- Thầy hỏi tham số ở đâu thì mở `src/params.py` hoặc đúng dòng ghi trong mục 5. Mỗi người tự mở thử trước buổi báo cáo.
- Chưa có thực nghiệm thì nói là chưa có. Đã trả lời đúng thì không rút lại khi bị hỏi vặn.
- Các bạn trong lớp cũng có thể hỏi; trả lời bằng số như với thầy.
- Khai báo dùng AI đúng như mục 7.3 của báo cáo.
- Đáp án 30 câu hỏi kiểm tra kèm chỗ mở code: `docs/hoi-dap-bao-ve.md` mục G. Bảng lựa chọn và thực nghiệm chứng minh: `docs/lua-chon-va-thuc-nghiem.md`.
