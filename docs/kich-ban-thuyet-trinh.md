# Kịch bản thuyết trình đồ án CS231.R12: Nhận diện giống chuối từ ảnh

File này do `python -m src.reporting.slides.build` sinh ra, cùng danh sách slide với `slides/bao-cao-do-an.pdf` (không sửa tay). Lời nói ở trường `notes`, lý giải ở `why`, câu chuyển người ở `handoff` trong `src/reporting/slides/`; demo, cắt giờ, hỏi đáp ở `docs/kich-ban-phan-co-dinh.md`. Mọi số trong lời nói đọc từ `results/` và `src/params.py` lúc dựng.

Phần chính có 67 trang, tổng 1661 giây (khoảng 27.7 phút). Lời nói mỗi trang khoảng 3.5 tiếng mỗi giây, không quá số giây × 3.5 × 1.15 tiếng. Lời nói đi theo thứ tự trên slide; chữ trong ngoặc vuông [ ] là chỉ dẫn (chỉ vào đâu, bấm gì), không đọc.

## 1. Phân công và thời lượng

| Phần | Người nói | Trang | Số trang | Giây | Phút |
|---|---|---|---|---|---|
| Phần chung | Hoàng Quốc Duy, Nguyễn Thái Duy, Nguyễn Anh Khoa | 1, 2, 4, 6, 7, 8, 10, 30, 32, 33, 34, 58, 59, 60, 61, 62, 64, 65, 66, 67 | 20 | 510 | 8.5 |
| Phần riêng | Nguyễn Thái Duy | 11, 12, 13, 14, 15, 16, 17, 18, 35, 36, 37, 38, 39, 40 | 14 | 395 | 6.6 |
| Phần riêng | Hoàng Quốc Duy | 19, 20, 21, 22, 23, 24, 25, 41, 42, 43, 44, 45, 46, 47 | 14 | 374 | 6.2 |
| Phần riêng | Nguyễn Anh Khoa | 26, 27, 28, 29, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57 | 14 | 382 | 6.4 |

Lệch giữa ba phần riêng: 5.5% theo giây, 5.8% theo số tiếng (1384, 1306, 1341 tiếng; giới hạn 10%).
Tổng thời gian mỗi người nói: Hoàng Quốc Duy 605 s; Nguyễn Thái Duy 482 s; Nguyễn Anh Khoa 574 s.

## Mục lục theo người (mỗi người đọc riêng phần của mình)

- **Hoàng Quốc Duy:** [1](#trang-1), [2](#trang-2), [3](#trang-3), [4](#trang-4), [5](#trang-5), [6](#trang-6), [7](#trang-7), [8](#trang-8), [9](#trang-9), [10](#trang-10), [19](#trang-19), [20](#trang-20), [21](#trang-21), [22](#trang-22), [23](#trang-23), [24](#trang-24), [25](#trang-25), [30](#trang-30), [41](#trang-41), [42](#trang-42), [43](#trang-43), [44](#trang-44), [45](#trang-45), [46](#trang-46), [47](#trang-47), [63](#trang-63), [64](#trang-64), [65](#trang-65), [66](#trang-66), [67](#trang-67)
- **Nguyễn Thái Duy:** [11](#trang-11), [12](#trang-12), [13](#trang-13), [14](#trang-14), [15](#trang-15), [16](#trang-16), [17](#trang-17), [18](#trang-18), [31](#trang-31), [32](#trang-32), [33](#trang-33), [34](#trang-34), [35](#trang-35), [36](#trang-36), [37](#trang-37), [38](#trang-38), [39](#trang-39), [40](#trang-40)
- **Nguyễn Anh Khoa:** [26](#trang-26), [27](#trang-27), [28](#trang-28), [29](#trang-29), [48](#trang-48), [49](#trang-49), [50](#trang-50), [51](#trang-51), [52](#trang-52), [53](#trang-53), [54](#trang-54), [55](#trang-55), [56](#trang-56), [57](#trang-57), [58](#trang-58), [59](#trang-59), [60](#trang-60), [61](#trang-61), [62](#trang-62)

## 2. Lời thuyết trình theo từng trang

<a id="trang-1"></a>
### Trang 1. Nhận diện giống chuối từ ảnh

*Người nói: Hoàng Quốc Duy (phần chung). 10 giây; lời nói 35 tiếng (giới hạn 40).*

Kính chào thầy và các bạn. Nhóm em gồm ba thành viên: Hoàng Quốc Duy, Nguyễn Thái Duy, Nguyễn Anh Khoa. Hôm nay nhóm em trình bày đồ án nhận diện giống chuối từ ảnh.

<a id="trang-2"></a>
### Trang 2. Nội dung báo cáo

*Người nói: Hoàng Quốc Duy (phần chung). 9 giây; lời nói 33 tiếng (giới hạn 36).*

Bài trình bày gồm năm phần như trên slide: lý do chọn đề tài, phát biểu và minh họa bài toán, phương pháp giải quyết, thực nghiệm, rồi nhận xét và kết luận.

<a id="trang-3"></a>
### Trang 3. Tiêu đề phần: Lý do, cơ sở thực hiện đề tài

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-4"></a>
### Trang 4. Lý do chọn đề tài

*Người nói: Hoàng Quốc Duy (phần chung). 29 giây; lời nói 103 tiếng (giới hạn 116).*

Nhóm em chọn đề tài vì ba lý do. Một là nhu cầu thực tế: chuối có nhiều giống, giá bán và cách dùng khác nhau, mà ở chợ vẫn nhận ra bằng mắt. Hai là có cơ sở để làm: bộ dữ liệu BananaImageBD công khai, kèm bài báo để đối chiếu. [Chỉ hình bên phải] Ba là hợp với môn học: bốn giống khác nhau cả màu lẫn hình dạng, nên so được nhiều loại đặc trưng; dữ liệu nhỏ, nên thấy rõ lợi ích của transfer learning; nền trơn, nên dùng được phân đoạn để kiểm tra mô hình nhìn quả hay nhìn nền.

<a id="trang-5"></a>
### Trang 5. Tiêu đề phần: Phát biểu và minh họa bài toán

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-6"></a>
### Trang 6. Phát biểu bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 27 giây; lời nói 95 tiếng (giới hạn 108).*

Đây là bài toán phân loại ảnh. Đầu vào là tập D gồm N ảnh đã gán nhãn; tập nhãn L là bốn giống chuối; mỗi x là một ảnh màu chụp một quả chuối, y là giống của quả đó. Đầu ra là mô hình f. [Chỉ công thức] Với ảnh mới, f trả về bốn xác suất không âm, cộng lại bằng một; nhãn dự đoán là lớp có xác suất lớn nhất. [Chỉ hai khung dưới] Khi sử dụng, người dùng đưa vào một ảnh chụp một quả chuối, nhận lại tên giống và xác suất của bốn lớp.

<a id="trang-7"></a>
### Trang 7. Phạm vi và giả định

*Người nói: Hoàng Quốc Duy (phần chung). 17 giây; lời nói 59 tiếng (giới hạn 68).*

[Chỉ khung trên] Phạm vi theo đúng bộ dữ liệu: bốn giống, ảnh tĩnh, mỗi ảnh một quả; không xác định vị trí quả, không phân loại độ chín. [Chỉ khung dưới] Giả định ảnh chụp đúng một quả thuộc bốn giống này, trên nền trơn. Đầu ra không có lớp khác, nên ảnh ngoài phạm vi vẫn bị gán vào một trong bốn giống.

<a id="trang-8"></a>
### Trang 8. Minh họa bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 11 giây; lời nói 37 tiếng (giới hạn 44).*

[Chỉ hàng trên, từ trái sang phải] Ảnh thứ nhất đi qua mô hình f, ra bốn xác suất; cột cao nhất là Bangla nên đoán Bangla. [Chỉ hàng dưới] Ảnh thứ hai tương tự, đoán Champa. Số trong hình là đầu ra thật của a_lenet.

<a id="trang-9"></a>
### Trang 9. Tiêu đề phần: Phương pháp giải quyết

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-10"></a>
### Trang 10. Tổng quan phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 29 giây; lời nói 103 tiếng (giới hạn 116).*

[Chỉ hàng trên của sơ đồ] Nhóm em giải theo hai hướng. Hướng một, truyền thống: rút đặc trưng màu và hình dạng, chuẩn hóa, ghép lại, rồi đưa vào KNN hoặc Logistic Regression. [Chỉ hàng dưới] Hướng hai, học sâu: LeNet học từ đầu, và VGG16 dùng lại thân đã học trên ImageNet. Hai hướng dùng chung một cách chia dữ liệu và một bộ độ đo. [Chỉ ba dòng dưới hình] Phân công như trên slide: bạn Thái Duy từ màu tới phân đoạn, em từ HOG tới chọn mô hình, bạn Khoa phần CNN.

**Chuyển người:** Bạn Nguyễn Thái Duy trình bày phần đầu: đặc trưng màu, toán tử cạnh, KNN và phân đoạn.

<a id="trang-11"></a>
### Trang 11. Đặc trưng màu: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 26 giây; lời nói 91 tiếng (giới hạn 104).*

Phần của em gồm bốn mảng: màu, toán tử cạnh, KNN và phân đoạn. [Chỉ hai histogram] Đặc trưng màu là đếm: chia màu thành các bin, rồi đếm tỉ lệ điểm ảnh rơi vào mỗi bin. [Chỉ cột màu chủ đạo] Cũng có thể tóm tắt bằng ít số, như moment màu và màu chủ đạo; còn CCV tách mỗi màu thành phần nằm trong vùng liền lớn và phần rời rạc. [Chỉ hình thứ hai] Xáo trộn các ô của ảnh thì histogram không đổi, tức là nó bỏ vị trí. Nó tính trên cả ảnh, nên gồm cả màu nền.

<a id="trang-12"></a>
### Trang 12. Đặc trưng màu: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 26 giây; lời nói 91 tiếng (giới hạn 104).*

Ảnh vào là RGB thang 0 đến 255; kênh H của OpenCV chỉ tới 179. Histogram chia cho tổng, rồi z-score trước bộ phân lớp. [Chỉ bảng, từ trên xuống] Ba histogram: RGB 96 chiều, HSV 512 chiều, H-S 64 chiều. Moment màu có 9 số, màu chủ đạo gom ba cụm bằng k-means. CCV sau lưới L10 chốt tám mức mỗi kênh, ngưỡng nửa phần trăm ảnh. Khác bài giảng là nhóm em thêm histogram H-S, bỏ kênh độ sáng V.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Hist HSV dùng (8, 8, 8) bin?* Trả lời: L6 (số bin × bộ phân lớp): tốt nhất là Hist HSV (16×16×16 bin) + LogReg C=0.1, CV 0.9927 ± 0.0034, chênh +0.0013 so với 8 bin: chưa quá một độ lệch chuẩn, mà số chiều gấp 8 lần, nên giữ (8, 8, 8). Bảng: PL 97.
- *Nếu thầy hỏi: Vì sao thêm Hist H-S, bỏ kênh V?* Trả lời: M2: nhân kênh V với 0.6 thì Hist HSV + LogReg sụt mạnh, Hist H-S + LogReg gần như không sụt (bảng M2): bỏ V để bền khi ảnh đổi độ sáng. Bảng: PL 23.

<a id="trang-13"></a>
### Trang 13. Đặc trưng cạnh: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 19 giây; lời nói 65 tiếng (giới hạn 76).*

Mảng thứ hai là toán tử cạnh. [Chỉ bốn hình bên phải] Roberts, Prewitt, Sobel là mặt nạ đạo hàm bậc một, Laplacian là bậc hai; ảnh độ lớn gradient sáng lên ở biên quả và vết thâm. Vector cạnh mô tả hình dạng và vị trí biên, không chứa màu. Nó giữ một phần vị trí, vì mỗi phần tử tính trên một hàng hoặc một cột của ảnh.

<a id="trang-14"></a>
### Trang 14. Đặc trưng cạnh: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 24 giây; lời nói 84 tiếng (giới hạn 96).*

[Chỉ bảng, từ trên xuống] Ảnh vào là ảnh xám 256 nhân 256, giữ thang 0 đến 255. Nhóm em dùng cả bốn toán tử; với Laplacian thì lấy trị tuyệt đối. Độ lớn gradient được cộng theo từng hàng và từng cột, thành vector 512 chiều. Trước bộ phân lớp thì z-score từng chiều. Nhóm em không chọn trước toán tử: cả bốn đều vào lưới L1, còn độ nhạy nhiễu đo riêng ở thí nghiệm C1.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn Roberts dù Roberts nhạy nhiễu (C1)?* Trả lời: Lưới L1 (KNN): Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138: chênh nhỏ hơn độ lệch chuẩn, chưa đủ cơ sở phân biệt; chọn theo điểm CV cao nhất. C1 đo độ nhạy nhiễu khi thêm nhiễu Gauss vào ảnh chấm, ảnh gốc không có nhiễu đó. Bảng: PL 33.

<a id="trang-15"></a>
### Trang 15. KNN: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 19 giây; lời nói 68 tiếng (giới hạn 76).*

Có đặc trưng rồi thì cần bộ phân lớp; mảng thứ ba là KNN. [Chỉ hình trái] Mỗi điểm là một ảnh train, ngôi sao là ảnh cần đoán. [Chỉ hình phải] Với k bằng 1, ảnh mới lấy nhãn của ảnh gần nhất. KNN không học tham số, chỉ lưu ảnh train và tính khoảng cách lúc dự đoán. Kết quả phụ thuộc k, độ đo, cách chuẩn hóa và cách bỏ phiếu.

<a id="trang-16"></a>
### Trang 16. KNN: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 37 giây; lời nói 129 tiếng (giới hạn 148).*

[Chỉ cột giữa] Nhóm em không chọn sẵn theo kinh nghiệm: mọi tổ hợp ở cột giữa đều vào lưới L1. [Chỉ cột phải, từng hàng] Cột phải kiểm tra riêng từng yếu tố. P1, số láng giềng: k bằng 1 cao nhất ở cả ba đặc trưng, hơn quy tắc k bằng số lớp cộng một. P2, chuẩn hóa và độ đo: không cách nào thắng ở mọi đặc trưng; trên vector đơn vị, Euclidean và cosine cho cùng láng giềng. P3, cách bình chọn: ưu tiên điểm gần chỉ nhỉnh hơn, chênh nhỏ hơn độ lệch chuẩn. P4, cách tìm: hai cây tìm kiếm cho cùng kết quả nhưng với HOG thì chậm hơn, nên tìm trực tiếp. Ngoài bài giảng có khoảng cách Hellinger và hai cấu trúc cây.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao k nhỏ lại tốt, trái với nhận xét k nhỏ nhạy nhiễu?* Trả lời: Các lớp tách nhau rõ, và mỗi quả được chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Với quả chưa từng thấy, k tốt nhất có thể khác. Bảng: PL 48.
- *Nếu thầy hỏi: Cây tìm kiếm có bao giờ nhanh hơn?* Trả lời: P4 phụ: với đặc trưng 9 chiều và tập tham chiếu nhân bản tới 8400 điểm trở lên thì K-D Tree nhanh hơn brute; đặc trưng của nhóm có hàng trăm đến hàng nghìn chiều và chỉ 2100 ảnh, nên không có lợi. Bảng: PL 56.

<a id="trang-17"></a>
### Trang 17. Phân đoạn (tách nền): ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 21 giây; lời nói 75 tiếng (giới hạn 84).*

Mảng cuối là phân đoạn: chọn một ngưỡng, điểm ảnh một phía là quả, phía kia là nền. [Chỉ histogram] Ngưỡng có thể đặt cố định, để Otsu tự chọn, hoặc thích nghi theo vùng lân cận; ngoài ra có k-means màu. [Chỉ cột 3 và 4] Trên ảnh xám, vỏ vàng sáng gần bằng nền, nên cả ngưỡng cố định lẫn Otsu đều cắt mất một phần quả. [Chỉ cột cuối] Cột cuối là cách nhóm em dùng, nói rõ ở trang sau.

<a id="trang-18"></a>
### Trang 18. Phân đoạn: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 30 giây; lời nói 105 tiếng (giới hạn 120).*

[Chỉ bảng, từ trên xuống] Nhóm em dựa vào màu thay cho độ sáng. Ảnh được làm mờ rồi đổi sang Lab. Màu nền là trung vị màu của viền ảnh, vì quả nằm giữa ảnh. Tính khoảng cách từ mỗi điểm ảnh tới màu nền, rồi dùng Otsu trên ảnh khoảng cách đó. Nhóm em thêm bước hậu xử lý để mask liền một khối. Mask dùng vào hai việc: kiểm tra mô hình nhìn quả hay nền ở S2, và thử tách nền trong lưới L5.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Otsu trên khoảng cách màu mà không trên ảnh xám?* Trả lời: S1 (400 ảnh, không có nhãn mask): ít mảnh rời và ít lỗ thủng nhất trong 5 cách; ngưỡng trên ảnh xám cắt nhầm vỏ sáng màu thành nền. Bảng: PL 65.
- *Nếu thầy hỏi: Vì sao thêm hậu xử lý?* Trả lời: S1: sau hậu xử lý, mask còn đúng một mảnh và không còn lỗ thủng; mask liền là điều kiện để S2 tách được vùng quả và vùng nền. Bảng: PL 65.

**Chuyển người:** Tiếp theo, bạn Hoàng Quốc Duy trình bày HOG, Logistic Regression, ghép đặc trưng và cách nhóm chọn mô hình.

<a id="trang-19"></a>
### Trang 19. HOG: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 21 giây; lời nói 73 tiếng (giới hạn 84).*

Phần của em gồm HOG, Logistic Regression, ghép đặc trưng và cách chọn mô hình. [Chỉ hình, từ trái sang phải] Từ ảnh xám, HOG tính gradient, chia ảnh thành ô nhỏ, rồi trong mỗi ô đếm hướng gradient theo histogram. Sau đó chuẩn hóa theo khối. Thí nghiệm C2 cho thấy nhờ vậy ảnh tối đi thì HOG gần như không sụt; còn tăng sáng mạnh thì điểm ảnh bão hòa, mất cạnh, nên HOG vẫn sụt.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Chuẩn hóa khối giúp tới đâu?* Trả lời: C2, LogReg: làm tối (V×0.6) thì HOG có chuẩn hóa sụt 0.0041, bỏ chuẩn hóa sụt 0.0793. Tăng sáng (V×1.4) thì bản có chuẩn hóa sụt 0.2155: khoảng 69% điểm ảnh bão hòa, cạnh biến mất. Bảng: PL 36.
- *Nếu thầy hỏi: HOG có bền khi quả bị che không?* Trả lời: C4 (che 25% diện tích, LogReg): HOG sụt 0.1917, vector cạnh Sobel sụt 0.6169: histogram theo từng ô bền hơn tổng theo hàng, cột. Bảng: PL 43.

<a id="trang-20"></a>
### Trang 20. HOG: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 26 giây; lời nói 90 tiếng (giới hạn 104).*

[Chỉ bảng, từ trên xuống] Ảnh xám đưa về 64 nhân 128. Ô 8 nhân 8, 9 bin hướng không dấu. Khối 2 nhân 2 ô, chuẩn hóa L2. Tổng cộng 3780 chiều. Nhóm em tự cài HOG để tắt được bước chuẩn hóa khối trong thí nghiệm C2; bản chia phiếu cứng trùng với scikit-image. Tham số theo bài giảng; C3 và L4c dò lại kích thước ảnh, ô và số bin, không cấu hình nào hơn quá một độ lệch chuẩn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao 64 × 128, cell 8, 9 bin?* Trả lời: Tham số của bài giảng và bài báo gốc. C3 (LogReg C = 1): cell 16 kém cell 8 (0.9594 so với 0.9853); 6, 9, 12 bin đạt 0.9820, 0.9853, 0.9852; ảnh 128 × 128 đạt 0.9861 nhưng vector dài gấp 2.1 lần. L4c (tham số HOG × bộ phân lớp): tốt nhất là HOG 128×128, cell 8, 12 bin + LogReg C=0.01, CV 0.9871 ± 0.0045, chênh +0.0009: chưa quá một độ lệch chuẩn nên giữ. Bảng: PL 92.
- *Nếu thầy hỏi: Vì sao tự cài HOG?* Trả lời: Để thí nghiệm C2 bỏ được bước chuẩn hóa block. C3: phiếu cứng như skimage cho LogReg 0.9855, chia phiếu cho hai bin 0.9853: gần như nhau. Kiểm khớp skimage bằng python -m src.features.hog. Bảng: PL 40.

<a id="trang-21"></a>
### Trang 21. Logistic Regression: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 18 giây; lời nói 62 tiếng (giới hạn 72).*

[Chỉ đường đen trong hình] Logistic Regression tìm biên tuyến tính giữa các lớp; hình dùng hai đặc trưng thật của ảnh Bangla và Champa. Đầu ra qua softmax thành xác suất từng lớp; C lớn thì điều chuẩn yếu. Thí nghiệm P6: Logistic Regression kém KNN khi đặc trưng ít chiều như moment màu, nhưng hơn KNN khi nhiều chiều như histogram HSV và HOG.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: LogReg hay KNN, đo ở đâu?* Trả lời: P6 (KNN k = 5, LogReg C = 1): moment màu KNN 0.9716, LogReg 0.9079; HOG KNN 0.9462, LogReg 0.9853. P5 (HOG): LogReg dự đoán 0.0151 ms/ảnh, KNN 0.2764 ms/ảnh, nhưng huấn luyện lâu hơn (523.9 so với 82.4 ms). Vì vậy cả hai bộ phân lớp đều vào lưới L1 cho mọi đặc trưng. Bảng: PL 61.

<a id="trang-22"></a>
### Trang 22. Logistic Regression: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 28 giây; lời nói 99 tiếng (giới hạn 112).*

[Chỉ bảng, từ trên xuống] Hệ số C dò 5 mức trong lưới L1; L4a và L4b mở rộng tới 10000. Bốn lớp thì dùng softmax. Đặc trưng được z-score từng chiều, chỉ tính trên phần huấn luyện của mỗi fold. Nhóm em không cân bằng lại lớp, lý do ở thí nghiệm I1 phần sau. Logistic Regression chạy với mọi bộ đặc trưng của lưới L1, song song với KNN. C là siêu tham số duy nhất được dò; khi C tốt nhất nằm ở biên lưới thì mở rộng lưới.

<a id="trang-23"></a>
### Trang 23. Ghép đặc trưng: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 23 giây; lời nói 81 tiếng (giới hạn 92).*

Mảng thứ ba là ghép đặc trưng: nối các vector thành một. Đặc trưng màu bỏ vị trí, HOG không có màu, nên hai thứ bù cho nhau. [Chỉ sơ đồ] Phải chuẩn hóa trước khi nối: sau z-score, mỗi chiều góp như nhau, nên HOG 3780 chiều lấn át histogram H-S 64 chiều. [Chỉ biểu đồ bên phải] Nếu z-score chung, phần màu chỉ góp khoảng hai phần trăm khoảng cách; chuẩn hóa từng phần thì mỗi bên góp một nửa.

<a id="trang-24"></a>
### Trang 24. Ghép đặc trưng: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 22 giây; lời nói 76 tiếng (giới hạn 88).*

[Chỉ bảng, từ trên xuống] Cách ghép nhóm em đề xuất là chuẩn hóa từng phần: z-score rồi chia mỗi phần cho căn bậc hai số chiều của nó, sau đó mới nối. Cách để so là z-score chung cả vector. 6 đặc trưng màu ghép với 5 đặc trưng hình dạng là 30 cặp. Tính cả đặc trưng đơn, hai bộ phân lớp và hai cách ghép, lưới L1 có 1925 cấu hình.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chuẩn hóa từng phần mà không z-score chung?* Trả lời: L1, mỗi cách dùng C tốt nhất của chính nó: từng phần tốt hơn ở 26/30 (KNN), 26/30 (LogReg) cặp. So ở cùng C thì đảo ngược (LogReg -0.0554) vì chia cho √d tương đương chia C cho d. Bảng: PL 4.
- *Nếu thầy hỏi: Ở bộ phân lớp cố định thì sao?* Trả lời: C5 (KNN k = 5, LogReg C = 1), Hist H-S + HOG: KNN 0.9772 so với 0.9476 của z-score chung; LogReg 0.9921 so với 0.9890. Bảng: PL 46.

<a id="trang-25"></a>
### Trang 25. Đánh giá và chọn mô hình: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 31 giây; lời nói 108 tiếng (giới hạn 124).*

Mảng cuối của em là cách nhóm chọn mô hình truyền thống. [Chỉ bảng, từ trên xuống] Mọi lựa chọn dùng 5-fold cross-validation trên train cộng val, chỉ số là macro-F1 kèm độ lệch chuẩn qua các fold. Trong lưới L1, mỗi họ đặc trưng lấy cấu hình có CV cao nhất. Với các lưới bổ sung, quy tắc ghi trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn. Tập test không dùng để chọn; mô hình chốt học lại trên train cộng val rồi mới chấm test.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao phải ghi quy tắc trước khi chạy?* Trả lời: Nếu đặt quy tắc sau khi thấy số thì việc chọn phụ thuộc vào chính kết quả; ghi trước thì mọi lưới bổ sung đều theo cùng một ngưỡng, kể cả khi kết quả sát ngưỡng như L10. Bảng: PL 101.

**Chuyển người:** Phần phương pháp cuối là LeNet và VGG16, do bạn Nguyễn Anh Khoa trình bày.

<a id="trang-26"></a>
### Trang 26. LeNet: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 17 giây; lời nói 58 tiếng (giới hạn 68).*

[Chỉ sơ đồ, từ trái sang phải] LeNet gồm các lớp tích chập và gộp xen kẽ để rút đặc trưng, rồi các lớp kết nối đầy đủ để phân lớp. Bộ lọc do mạng tự học từ ảnh train, không thiết kế bằng tay; đặc trưng mạng sinh ra gọi là embedding. Nhóm em huấn luyện từ đầu, trọng số khởi tạo ngẫu nhiên.

<a id="trang-27"></a>
### Trang 27. LeNet: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 26 giây; lời nói 90 tiếng (giới hạn 104).*

[Chỉ bảng, từ trên xuống] Kiến trúc theo LeNet-5: hai lần tích chập và gộp, hai lớp Dense, rồi Softmax bốn lớp. Ảnh vào là ảnh màu, dò ba kích thước và chốt 128. Ảnh vào thang 0 đến 255, mô hình tự chia 255. Có khoảng 1.6 triệu tham số. Huấn luyện bằng SGD (momentum 0.9), learning rate 1e-3, lô 16, dừng sớm theo macro-F1 val. Các giá trị này chọn trên val, em trình bày ở phần thực nghiệm.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: LeNet bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?* Trả lời: Màu là đặc trưng mạnh của bài toán. Chưa có thực nghiệm huấn luyện trên ảnh xám.

<a id="trang-28"></a>
### Trang 28. Transfer learning với VGG16: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 17 giây; lời nói 61 tiếng (giới hạn 68).*

[Chỉ khối xanh] Thay vì học từ đầu, nhóm em dùng lại thân VGG16 đã học trên ImageNet làm bộ rút đặc trưng. Thân này đóng băng, tức không cập nhật trọng số. [Chỉ khối cam] Chỉ phần đầu mới cho bốn giống chuối được học. Nhờ vậy cần ít dữ liệu hơn học từ đầu, hợp với bộ dữ liệu nhỏ của nhóm em.

<a id="trang-29"></a>
### Trang 29. VGG16: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 35 giây; lời nói 121 tiếng (giới hạn 140).*

[Chỉ bảng, từ trên xuống] Ảnh vào 224 nhân 224, thang 0 đến 255; trừ trung bình ImageNet từng kênh và không chia 255, đúng như lúc trọng số gốc được học. Thân đóng băng; nhóm em đảo trục kênh của lớp đầu vì trọng số gốc học trên ảnh BGR. Phần đầu mới như ví dụ bài giảng: Flatten, hai lớp Dense rồi Softmax bốn lớp. Tổng cộng khoảng 41 triệu tham số, chỉ khoảng 26 triệu được học. Đặc trưng của thân chỉ tính một lần rồi lưu; biến thể chốt dùng Adam, learning rate 1e-3, lô 16.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao trừ trung bình mà không chia 255?* Trả lời: Trọng số ImageNet của VGG16 được học với ảnh đã trừ trung bình kiểu caffe; đưa ảnh khác thang thì thân mạng nhận phân bố khác lúc học.
- *Nếu thầy hỏi: Vì sao tính đặc trưng thân một lần?* Trả lời: Thân đóng băng nên đặc trưng không đổi giữa các epoch, chạy lại thân mỗi epoch là thừa.

**Chuyển người:** Bạn Hoàng Quốc Duy tóm tắt điểm khác biệt giữa các phương pháp.

<a id="trang-30"></a>
### Trang 30. Điểm khác biệt giữa các phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 27 giây; lời nói 93 tiếng (giới hạn 108).*

Em tóm tắt các phương pháp theo ba câu hỏi. [Chỉ cột 2] Một, đặc trưng do ai tạo: màu, cạnh, HOG do người thiết kế; LeNet tự học; VGG16 học sẵn trên ImageNet. [Chỉ cột 3] Hai, có giữ vị trí không: màu bỏ hẳn, vector cạnh giữ một phần, HOG và CNN thì giữ. [Chỉ cột cuối] Ba, phải học bao nhiêu từ ảnh chuối: LeNet học mọi trọng số nên cần nhiều ảnh nhất, các phương pháp khác chỉ học phần cuối.

**Chuyển người:** Mời bạn Nguyễn Thái Duy trình bày dataset, độ đo và phần thực nghiệm đầu.

<a id="trang-31"></a>
### Trang 31. Tiêu đề phần: Thực nghiệm

*Người nói: Nguyễn Thái Duy. Lướt qua, 0 giây.*

<a id="trang-32"></a>
### Trang 32. 4.1 Dataset: nguồn ảnh, phiên bản, rò rỉ

*Người nói: Nguyễn Thái Duy (phần chung). 35 giây; lời nói 121 tiếng (giới hạn 140).*

Dữ liệu là bộ có sẵn BananaImageBD, phiên bản 2 trên Mendeley Data; nhóm em không tự thu thập. Có 2471 ảnh gốc, mỗi quả đặt trên giấy trắng. [Chỉ cột Version 2] Dữ liệu lệch lớp: Champa Kola gấp 2.2 lần Bangla Kola. Thí nghiệm D2: thêm 41 ảnh chỉ có ở phiên bản 1 vào phần huấn luyện, điểm CV gần như không đổi, nên dùng phiên bản 2. Thí nghiệm D1: tăng cường ảnh rồi mới chia thì accuracy 0.9992, chia trước thì chỉ 0.9776. Bản sao của ảnh test lọt vào train làm điểm bị thổi phồng, nên nhóm em không dùng bản Augmented có sẵn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao dùng Version 2 mà không Version 1?* Trả lời: D2: thêm 41 ảnh chỉ có ở Version 1 (đều là Champa Kola) vào phần huấn luyện của 4 cấu hình truyền thống đã chốt, macro-F1 5-fold CV đổi từ -0.0019 đến 0.0000, trong khi độ lệch chuẩn giữa các fold từ 0.0020 đến 0.0147; Version 2 là bản tác giả cập nhật sau. Bảng: PL 2.
- *Nếu thầy hỏi: Vì sao không dùng bản Augmented có sẵn?* Trả lời: D1: tăng cường rồi mới chia thì bản sao của ảnh test nằm trong train; Hist HSV + KNN đạt accuracy 0.9992 thay vì 0.9776 khi chia trước (thổi phồng 0.0216, hiệu của hai số đã làm tròn). Bảng: PL 18.

<a id="trang-33"></a>
### Trang 33. 4.1 Dataset: chia train / val / test

*Người nói: Nguyễn Thái Duy (phần chung). 23 giây; lời nói 81 tiếng (giới hạn 92).*

Nhóm em chia một lần, cố định, phân tầng theo lớp: 70 phần trăm train, 15 phần trăm val, 15 phần trăm test. [Chỉ hàng Tổng] Tức là 1729 ảnh train, 371 ảnh val và 371 ảnh test. Hướng truyền thống chọn cấu hình bằng cross-validation năm fold trên train cộng val. CNN học trên train và chọn trên val. Tập test không dùng để chọn, chỉ để chấm cấu hình đã chọn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn theo CV mà không theo điểm test?* Trả lời: L3 chấm thêm cả 1925 cấu hình trên test chỉ để kiểm chứng: trong từng họ đặc trưng đơn, chọn theo test lạc quan hơn chọn theo CV (màu +0.0035, cạnh +0.0090, HOG +0.0035), còn cấu hình ghép chọn theo CV đạt 1.0000 trên test. Bảng: PL 12.
- *Nếu thầy hỏi: Vì sao 70/15/15 và 5 fold?* Trả lời: Tỉ lệ và seed đặt ở src/params.py (SPLIT, SEED, N_FOLDS). Val 371 ảnh đủ để chọn cấu hình CNN; 5 fold cho độ lệch chuẩn giữa các fold làm thước đo "chưa đủ cơ sở phân biệt".

<a id="trang-34"></a>
### Trang 34. 4.2 Độ đo đánh giá

*Người nói: Nguyễn Thái Duy (phần chung). 29 giây; lời nói 102 tiếng (giới hạn 116).*

Các độ đo đã học thì em không trình bày lại. Chỉ số chính là macro-F1: trung bình cộng F1 của bốn lớp, nên mỗi lớp nặng như nhau, hợp với dữ liệu lệch lớp. Phần ngoài bài giảng là khoảng tin cậy 95 phần trăm bằng bootstrap: lấy mẫu lại có hoàn lại ảnh test hai nghìn lần, tính macro-F1 mỗi lần, rồi lấy hai phân vị ở hai đầu. Khi so hai cấu hình, nếu chênh lệch nhỏ hơn độ lệch chuẩn thì nhóm em chỉ nói là chưa đủ cơ sở phân biệt.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Macro-F1 khác accuracy ở đâu?* Trả lời: I1: bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Ví dụ đọc ma trận nhầm lẫn: PL 1. Bảng: PL 1.

<a id="trang-35"></a>
### Trang 35. 4.3 Màu và cạnh: chọn cấu hình trên dev (L1)

*Người nói: Nguyễn Thái Duy (phần riêng). 29 giây; lời nói 102 tiếng (giới hạn 116).*

Sang phần thực nghiệm của em. [Chỉ bảng] Mỗi ô là macro-F1 cross-validation của cấu hình tốt nhất, lấy trong 380 cấu hình của lưới L1. KNN tốt nhất ở k bằng 1 với 10 trên 10 đặc trưng. [Chỉ ô in đậm phía trên] Với màu, cao nhất là histogram HSV với Logistic Regression, 0.9913; KNN thắng ở đặc trưng ít chiều như moment và màu chủ đạo. [Chỉ ô in đậm phía dưới] Với cạnh, Roberts với KNN cao nhất, 0.9550; nhưng Roberts, Prewitt, Sobel chênh nhỏ hơn độ lệch chuẩn, nên em không nói Roberts tốt hơn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao KNN dùng k = 1?* Trả lời: L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở 89.8% đến 97.5% số cặp. Điều kiện: mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao Manhattan trên z-score?* Trả lời: Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp, trung bình +0.0230; riêng Cạnh Roberts với KNN: 0.9116 lên 0.9550; z-score hơn vector đơn vị ở 85.5% số cặp. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao ưu tiên điểm gần?* Trả lời: Hơn bình chọn số đông ở 78.1% số cặp, kém ở 1.5% (k = 1 thì hai cách trùng nhau). Bảng: PL 3.

<a id="trang-36"></a>
### Trang 36. 4.3 Đặc trưng màu: lưới bổ sung L6, L10 và quyết định thay

*Người nói: Nguyễn Thái Duy (phần riêng). 37 giây; lời nói 130 tiếng (giới hạn 148).*

Quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn. [Chỉ hàng L6] L6 dò số bin: 16 bin mỗi kênh hơn chưa tới một độ lệch chuẩn mà số chiều gấp 8, nên giữ 8 bin. [Chỉ hàng in đậm] L10 dò màu chủ đạo và CCV: CCV 8 mức hơn 0.0054, so với độ lệch chuẩn 0.0051, tức chỉ vượt ngưỡng 0.0003. Theo quy tắc thì thay, nên mô hình màu cuối là CCV. Đây là quyết định sát ngưỡng; hai cấu hình này tính trên WSL và trên Windows cho cùng số. [Chỉ hàng cuối] Với mô hình ghép thì CCV kém hơn, nên giữ histogram H-S.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: M5 nói CCV không tốt hơn histogram, sao giờ lại chọn CCV?* Trả lời: M5 chỉ thử CCV 64 màu với bộ phân lớp cố định; L10 dò mức lượng tử và ngưỡng, CCV 512 màu mới vượt Hist HSV. Kết luận của M5 đúng ở mức 64 màu. Bảng: PL 101.
- *Nếu thầy hỏi: Sao không bỏ quy tắc khi thấy sát ngưỡng?* Trả lời: Quy tắc ghi trước khi chạy; đổi quy tắc sau khi thấy số là chọn theo kết quả. Nhóm em giữ quy tắc và nói rõ quyết định này mong manh. Bảng: PL 101.
- *Nếu thầy hỏi: Chạy trên máy khác thì số có đổi không?* Trả lời: Hai cấu hình của L10 tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows.

<a id="trang-37"></a>
### Trang 37. 4.3 Đặc trưng màu: đánh giá trên test và phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 27 giây; lời nói 94 tiếng (giới hạn 108).*

[Chỉ dòng đầu] Trên test, mô hình màu đúng 370 trên 371 ảnh, macro-F1 0.9965. [Chỉ ảnh] Ảnh sai duy nhất là một quả Sagor bị đoán thành Bangla, xác suất 0.8840. Vỏ vàng ngả xanh, rải đốm nâu nhỏ, có một vết thâm ở đầu quả. Mô hình khá chắc mà vẫn sai, vì CCV chỉ có màu và độ liền của màu, không có dáng quả. Năm mô hình còn lại đều đoán đúng ảnh này, kể cả HOG và mô hình ghép.

<a id="trang-38"></a>
### Trang 38. 4.3 Đặc trưng cạnh: đánh giá trên test và phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 31 giây; lời nói 110 tiếng (giới hạn 124).*

[Chỉ dòng đầu] Vector cạnh đúng 359 trên 371 ảnh, macro-F1 0.9641. Nó sai 12 ảnh, nhiều nhất trong bốn mô hình truyền thống; 9 ảnh trong đó là Sagor, lớp có quả chiếm diện tích ảnh lớn nhất. [Chỉ các ảnh] Cặp nhầm nhiều nhất là Sagor thành Bangla 5 ảnh, rồi Sagor thành Champa 4 ảnh. KNN k bằng 1 luôn cho xác suất bằng 1, nên không xếp được lỗi theo độ tự tin. Vector cạnh chỉ mô tả biên và hình dạng, không có màu, nên khi dáng hai quả gần giống nhau thì nó không còn gì để phân biệt.

<a id="trang-39"></a>
### Trang 39. 4.3 Phân đoạn: so các cách tách nền (S1)

*Người nói: Nguyễn Thái Duy (phần riêng). 25 giây; lời nói 86 tiếng (giới hạn 100).*

Thí nghiệm S1 so sáu cách tách nền trên bốn trăm ảnh. Không có nhãn mask, nên em đo chỉ số không cần nhãn: mask tốt thì ít mảnh rời, ít lỗ thủng. [Chỉ hàng 1 và 3, rồi mask tương ứng ở dưới] Ngưỡng cố định và ngưỡng thích nghi cho mask vụn, trung bình hơn mười mảnh mỗi ảnh. [Chỉ hàng 5] Otsu trên khoảng cách màu ít mảnh ngang k-means, và ít lỗ thủng hơn. [Chỉ hàng cuối] Thêm hậu xử lý thì mask còn đúng một mảnh, không lỗ thủng; đây là mask dùng cho S2.

<a id="trang-40"></a>
### Trang 40. 4.3 Phân đoạn: mô hình nhìn quả hay nhìn nền? (S2, L5)

*Người nói: Nguyễn Thái Duy (phần riêng). 44 giây; lời nói 154 tiếng (giới hạn 177).*

S2 hỏi mô hình nhìn quả hay nhìn nền: giữ cấu hình, chỉ đổi vùng ảnh, dùng mask vừa nói. Ảnh chỉ nền có được bằng cách xóa quả, dùng inpainting Telea, ngoài bài giảng. [Chỉ hàng 1] Với histogram HSV, chỉ nhìn quả đạt 0.9639, chỉ nhìn nền vẫn đạt 0.9335. [Chỉ hàng 2 và 3] Với HOG và mô hình ghép, chỉ nhìn nền còn cao hơn chỉ nhìn quả. Tức là dữ liệu thiên lệch theo bối cảnh chụp: mỗi giống có nền và cỡ quả riêng. [Chỉ dòng L5] Lưới L5 thử tách nền: nền phẳng có điểm CV chưa hơn ảnh gốc, nên giữ ảnh gốc. Nhưng trên test hoán đổi nền, nền phẳng đạt 0.9217, ảnh gốc chỉ 0.4099.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Sao S2 dùng Hist HSV mà không dùng CCV đã chốt?* Trả lời: S2 chạy trước lưới L10, khi cấu hình màu còn là Hist HSV + LogReg; kết luận về thiên lệch nền không phụ thuộc đặc trưng màu cụ thể, vì HOG và mô hình ghép còn dựa vào nền nhiều hơn. Bảng: PL 67.
- *Nếu thầy hỏi: Tách nền rồi kết quả tăng hay giảm?* Trả lời: S2: chỉ vùng chuối thấp hơn toàn ảnh, vì mô hình đang dùng cả thông tin nền. L5 chọn lại đặc trưng và bộ phân lớp trên ảnh đã tách nền: tốt nhất CV 0.9945 ± 0.0016, vẫn thấp hơn 0.9964 ± 0.0031; cắt khung bao mà giữ nền chỉ đạt 0.1757 trên test nền hoán đổi. Bảng: PL 94.

**Chuyển người:** Phần thực nghiệm tiếp theo là HOG, ghép đặc trưng và cách chọn mô hình, do bạn Hoàng Quốc Duy trình bày.

<a id="trang-41"></a>
### Trang 41. 4.4 HOG: chọn cấu hình trên dev (L1)

*Người nói: Hoàng Quốc Duy (phần riêng). 25 giây; lời nói 89 tiếng (giới hạn 100).*

Sang phần thực nghiệm của em, bắt đầu với HOG: 45 cấu hình trong lưới L1. [Chỉ dòng in đậm] Cao nhất là Logistic Regression với C bằng 0.1, đạt 0.9861; mọi mức C khác đều nằm trong một độ lệch chuẩn. [Chỉ dòng cuối] KNN tốt nhất đạt 0.9831, cũng kém chưa tới một độ lệch chuẩn, nên với HOG hai bộ phân lớp gần ngang nhau. Nhóm em chọn cấu hình này vì CV cao nhất, chứ không nói nó tốt hơn hẳn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Có thử tham số HOG khác không?* Trả lời: L4c: tốt nhất HOG 128×128, cell 8, 12 bin + LogReg C=0.01, CV 0.9871 ± 0.0045, chênh +0.0009: trong một độ lệch chuẩn nên giữ tham số bài giảng. Bảng: PL 92.

<a id="trang-42"></a>
### Trang 42. 4.4 Ghép đặc trưng: chọn cấu hình trên dev

*Người nói: Hoàng Quốc Duy (phần riêng). 33 giây; lời nói 114 tiếng (giới hạn 132).*

[Chỉ hình] Mỗi ô là điểm CV tốt nhất của một cặp màu và hình dạng, 30 cặp, mỗi cặp 50 cấu hình. [Chỉ cột HOG] Ghép với HOG hơn cả hai phần dùng riêng ở 6 trên 6 đặc trưng màu; ghép với vector cạnh chỉ hơn ở 3 trên 6. [Chỉ ô Hist H-S và HOG] Phương án chọn là histogram H-S ghép HOG, Logistic Regression, đạt 0.9964, hạng 1 trên 1925 cấu hình. Còn 8 cấu hình khác nằm trong một độ lệch chuẩn, nên nhóm em không nói nó hơn hẳn. Cách ghép nhóm em đề xuất hơn z-score chung ở 26 trên 30 cặp với Logistic Regression.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao C = 100?* Trả lời: C hay gặp nhất của chuẩn hóa từng phần là C=100 (23/30) cặp, nằm ở biên trên của lưới, nên L4a mở rộng C tới 10000. Với cấu hình đã chốt: C = 100 đạt 0.9964 ± 0.0031, C = 1000 đạt 0.9940 ± 0.0045, C = 10000 đạt 0.9951 ± 0.0028; C lớn hơn không hơn, giữ C = 100. Bảng: PL 87.
- *Nếu thầy hỏi: Vì sao ghép với HOG mà không với vector cạnh?* Trả lời: Ghép với HOG tăng điểm ở 6/6 đặc trưng màu và luôn cao hơn ghép với vector cạnh (hình ma trận). Bảng: PL 6.

<a id="trang-43"></a>
### Trang 43. 4.4 Quy tắc 1 ĐLC: lưới bổ sung L4a, L4b, L4c

*Người nói: Hoàng Quốc Duy (phần riêng). 35 giây; lời nói 121 tiếng (giới hạn 140).*

Quy tắc ghi trước khi chạy: chỉ thay khi cấu hình mới hơn cấu hình đã chốt quá một độ lệch chuẩn. [Chỉ cột Lưới, từ trên xuống] Em chạy thêm ba lưới: L4a mở rộng C, L4b ghép cả ba phần màu, cạnh và HOG, L4c dò lại tham số HOG. [Chỉ hàng cuối, cột Chênh và cột 1 ĐLC] Chỉ L4c cao hơn, thêm 0.0009, nhưng chưa tới một độ lệch chuẩn, nên giữ tham số bài giảng. L4a và L4b không hơn: tăng C hay thêm vector cạnh đều không giúp. Tính trên mọi lưới bổ sung, quy tắc được áp 13 lần và chỉ thay một lần, ở L10 của mô hình màu.

<a id="trang-44"></a>
### Trang 44. 4.4 I1: chọn cấu hình theo accuracy hay macro-F1

*Người nói: Hoàng Quốc Duy (phần riêng). 28 giây; lời nói 99 tiếng (giới hạn 112).*

Lớp đông nhất gấp 2.2 lần lớp ít nhất, nên em kiểm xem chọn theo accuracy hay macro-F1. [Chỉ hàng 1] Luôn đoán lớp đông nhất thì accuracy vẫn được 0.4024, còn macro-F1 chỉ 0.1435. [Chỉ hàng 2, cột cuối] HOG với KNN k bằng 31 có accuracy 0.8843, mà recall lớp Sagor chỉ 0.5516. [Chỉ hai hàng cuối] Ở các cấu hình tốt thì hai chỉ số gần bằng nhau. Quyết định: chọn bằng macro-F1, báo thêm recall thấp nhất, và không cân bằng lại lớp.

<a id="trang-45"></a>
### Trang 45. 4.4 L3: chọn cấu hình theo CV hay theo test

*Người nói: Hoàng Quốc Duy (phần riêng). 27 giây; lời nói 95 tiếng (giới hạn 108).*

L3 hỏi: nếu chọn cấu hình theo chính tập test thì sao. [Chỉ cột Mức lạc quan] Mức lạc quan là phần test cao hơn khi chọn theo test so với chọn theo CV. Nó không bao giờ âm, lớn nhất ở họ cạnh, 0.0090. [Chỉ hàng ghép] Ở nhóm ghép, cấu hình chọn theo CV đã đạt test cao nhất. [Chỉ cột cuối] Tương quan hạng Spearman giữa CV và test thấp nhất ở họ màu, 0.7580. Quyết định: mọi lựa chọn làm trên CV; test không dùng để chọn, L3 chỉ để báo cáo.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Sao không chọn luôn theo test cho cao?* Trả lời: Khi đó điểm test không còn là ước lượng cho ảnh mới: nó đã được dùng để chọn. Ở họ cạnh, 7 cấu hình có test cao hơn cấu hình chọn theo CV. Bảng: PL 12.

<a id="trang-46"></a>
### Trang 46. 4.4 HOG: đánh giá trên test và phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 23 giây; lời nói 80 tiếng (giới hạn 92).*

[Chỉ dòng đầu] Trên test, HOG đúng 368 trên 371 ảnh, macro-F1 0.9899. [Chỉ ảnh bên trái] Ảnh Sabri này bị đoán thành Sagor, xác suất 0.8957; 4 trên 6 mô hình cùng sai ảnh này, quả to và nhiều vết đen. [Chỉ hai ảnh còn lại] Hai lỗi còn lại là nhầm qua lại giữa Sagor và Bangla, xác suất đều thấp. Sagor thành Bangla cũng là cặp nhầm nhiều nhất khi cộng cả 6 mô hình.

<a id="trang-47"></a>
### Trang 47. 4.4 Ghép đặc trưng: đánh giá trên test và phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 34 giây; lời nói 119 tiếng (giới hạn 136).*

[Chỉ dòng đầu] Cấu hình ghép đúng cả 371 ảnh test. Khoảng tin cậy suy biến, vì mọi mẫu bootstrap đều cho 1, nên nó không cho biết sai số. [Chỉ hình] Vì không có ảnh test nào sai, hình là ảnh sai out-of-fold của cross-validation: mỗi ảnh được đoán bởi mô hình chưa thấy nó. Có 7 trên 2100 ảnh sai, nhiều nhất là Champa thành Sagor, 3 ảnh; lớp Sabri không sai ảnh nào. [Chỉ ảnh đầu tiên, rồi hai quả sẫm màu] Vài ảnh khác ảnh điển hình của lớp: một ảnh Champa nền trắng gần như không bóng, hai ảnh có quả gần như đen.

**Chuyển người:** Bạn Nguyễn Anh Khoa trình bày thực nghiệm của CNN và câu hỏi quả hay nền.

<a id="trang-48"></a>
### Trang 48. 4.5 CNN: số tham số và lượng dữ liệu (N1, N2)

*Người nói: Nguyễn Anh Khoa (phần riêng). 35 giây; lời nói 123 tiếng (giới hạn 140).*

[Chỉ bảng] Thí nghiệm N2 cho hai CNN học trên một phần tập train, dùng run cơ sở, chưa phải cấu hình chốt. Từ một phần tư lên toàn bộ tập train, a_lenet tăng từ 0.9230 lên 0.9678, a_vgg16 chỉ từ 0.9704 lên 0.9879: thân đã học trên ImageNet giúp VGG16 cần ít ảnh hơn. [Chỉ hai dòng dưới bảng] N1 là số tham số: với a_lenet, em tính tay từng lớp và khớp với Keras; gần hết nằm ở lớp kết nối đầy đủ đầu tiên. VGG16 có khoảng 41 triệu tham số nhưng chỉ khoảng 26 triệu được học.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao N2 không dùng biến thể chốt?* Trả lời: N2 dùng cấu hình cơ sở, một seed; mục đích là xem xu hướng theo lượng dữ liệu, không dùng để chọn cấu hình.

<a id="trang-49"></a>
### Trang 49. 4.5 CNN: chọn ảnh vào và learning rate (L11, L12)

*Người nói: Nguyễn Anh Khoa (phần riêng). 32 giây; lời nói 113 tiếng (giới hạn 128).*

[Chỉ các ô in đậm] Em chọn cấu hình CNN trên val: mỗi ô chạy ba seed, lấy ô có trung bình cao nhất. Quy tắc này đặt sau khi đã xem kết quả lưới, nên có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế. [Chỉ ba hàng a_lenet] Với a_lenet, ảnh 128, learning rate 1e-3 cao nhất, 0.9633; ảnh 32 và 64 kém trong một độ lệch chuẩn, gần như ngang. Learning rate 1e-2 không ổn định, có seed chỉ đoán một lớp. [Chỉ hàng cuối] Với a_vgg16, learning rate 1e-3 đạt 0.9899, ngang 1e-4.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Quy tắc chọn CNN có ghi trước khi chạy không?* Trả lời: Không. Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi rõ. Test không dùng để chọn.
- *Nếu thầy hỏi: Vì sao chạy 3 seed?* Trả lời: Một seed dao động mạnh: ảnh 128, lr 1e-2, seed 42 đạt 0.8839 nhưng seed 43, 44 chỉ đoán một lớp. Bảng: PL 103.

<a id="trang-50"></a>
### Trang 50. 4.5 LeNet: chọn bộ tối ưu và kích thước lô (L13)

*Người nói: Nguyễn Anh Khoa (phần riêng). 35 giây; lời nói 124 tiếng (giới hạn 140).*

Từ ô vừa chọn, em dò tiếp bộ tối ưu và kích thước lô. [Chỉ ô in đậm] Ô cao nhất trên val là SGD, learning rate 1e-3, lô 16: 0.9689, so với 0.9633 của ô trước. [Chỉ dòng Test] Nhưng trên test, trung bình ba seed của nó là 0.9583, kém ô trước với 0.9712: chọn theo val không bảo đảm test. Nhóm em vẫn giữ ô này, vì test không dùng để chọn. SGD dùng momentum 0.9, ngoài bài giảng; đây là giá trị mặc định, nhóm em không dò. Learning rate 1e-1 không đưa vào lưới, vì ở thử nghiệm sơ bộ nó không học được.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Test kém hơn sao vẫn chọn ô này?* Trả lời: Test không được dùng để chọn. Nhóm giữ ô theo quy tắc và báo cáo thẳng rằng ô thắng trên val kém ô L11 trên test. Bảng: PL 105.

<a id="trang-51"></a>
### Trang 51. 4.5 VGG16: chọn bộ tối ưu và kích thước lô (L14)

*Người nói: Nguyễn Anh Khoa (phần riêng). 23 giây; lời nói 80 tiếng (giới hạn 92).*

[Chỉ ô in đậm] Với VGG16, ô chọn là Adam, learning rate 1e-3, lô 16: 0.9910, so với 0.9899 của ô trước; chênh nhỏ hơn độ lệch chuẩn nên coi như ngang. [Chỉ hàng SGD, lr 1e-2] SGD với learning rate 1e-2 không học được; loss val thành NaN, nhưng chỉ ở lô 16. Nhóm em đoán do đặc trưng VGG chưa chuẩn hóa; đây chỉ là giả thuyết, chưa có thí nghiệm.

<a id="trang-52"></a>
### Trang 52. 4.5 CNN: đánh giá trên test

*Người nói: Nguyễn Anh Khoa (phần riêng). 33 giây; lời nói 117 tiếng (giới hạn 132).*

[Chỉ bảng] Trên 371 ảnh test, a_lenet đúng 357 ảnh, macro-F1 0.9583; a_vgg16 đúng 369 ảnh, macro-F1 0.9933. Bảng là seed 42. Với a_vgg16, đây là seed cao nhất; trung bình ba seed là 0.9879, nên số trên bảng hơi lạc quan. Với a_lenet, ba seed gần như bằng nhau. Val chỉ để chọn cấu hình và dừng sớm; dừng sớm nằm ngoài bài giảng: ngừng khi macro-F1 val không tăng sau một số epoch. Còn mô hình truyền thống học lại trên train cộng val.

<a id="trang-53"></a>
### Trang 53. 4.5 LeNet: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 24 giây; lời nói 84 tiếng (giới hạn 96).*

a_lenet sai 14 ảnh, nhiều nhất là Sagor thành Champa 4 ảnh, rồi Sagor thành Bangla 3 ảnh. Trong đó có một ảnh Sabri bị 4 trên 6 mô hình cùng đoán sai. [Chỉ hình] Sáu ảnh trong hình: nhiều quả đã chín, vỏ đầy vết thâm đen; có một quả Champa vỏ còn xanh, và một quả Bangla nhỏ, vàng tươi. Mô hình sai mà vẫn tự tin: 9 trên 14 ảnh có xác suất của lớp đoán sai trên 0.8.

<a id="trang-54"></a>
### Trang 54. 4.5 VGG16: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 22 giây; lời nói 78 tiếng (giới hạn 88).*

VGG16 sai 2 ảnh. [Chỉ ảnh bên trái] Một ảnh Sabri bị đoán thành Sagor. [Chỉ ảnh bên phải] Một ảnh Bangla bị đoán thành Sabri. Xác suất của lớp đoán sai từ 0.9988 đến 1.0000, tức sai mà rất tự tin. Cả 2 ảnh cũng bị mô hình khác đoán sai. Ảnh Sabri có quả to, vỏ nhiều mảng đen; ảnh Bangla là quả nhỏ, vàng tươi, ít đốm, và LeNet cũng đoán thành Sabri.

<a id="trang-55"></a>
### Trang 55. 4.5 Đặc trưng thủ công so với embedding của CNN (N7, L9)

*Người nói: Nguyễn Anh Khoa (phần riêng). 25 giây; lời nói 89 tiếng (giới hạn 100).*

[Chỉ ba hàng đầu, rồi hai hàng cuối] N7 so đặc trưng thủ công với embedding của CNN; màu ở đây là histogram HSV, không phải CCV đã chốt. Embedding VGG16 ImageNet, chưa học trên chuối, kém cấu hình ghép. Embedding của a_vgg16 đã học trên chuối cũng không hơn cấu hình ghép. [Chỉ dòng L9] Lưới L9 thử embedding VGG16 với cả lưới bộ phân lớp: tốt nhất 0.9928, so với 0.9964 của cấu hình ghép, nên theo quy tắc thì giữ.

<a id="trang-56"></a>
### Trang 56. 4.5 Độ bền khi ảnh bị biến đổi (N8)

*Người nói: Nguyễn Anh Khoa (phần riêng). 24 giây; lời nói 83 tiếng (giới hạn 96).*

Các mô hình học trên ảnh sạch, rồi chấm trên ảnh val bị biến đổi. [Chỉ cột Nhiễu] Thêm nhiễu mạnh, CNN gần như không đổi, còn mô hình ghép chỉ còn 0.1010. [Chỉ hàng CCV, cột V×0.6 và Ảnh xám] Ảnh tối đi hoặc thành ảnh xám thì đặc trưng màu sụp, CCV còn 0.1572 và 0.3023. [Chỉ cột Xáo trộn] Ngược lại, xáo trộn các mảnh 4 nhân 4 làm CNN sụp, còn CCV gần như không đổi, vì histogram màu bỏ vị trí.

<a id="trang-57"></a>
### Trang 57. 4.5 CNN dựa vào quả hay vào nền (S2CNN, Grad-CAM)

*Người nói: Nguyễn Anh Khoa (phần riêng). 34 giây; lời nói 120 tiếng (giới hạn 136).*

Câu hỏi cuối: CNN dựa vào quả hay vào nền. [Chỉ bảng] Em bỏ nền, hoặc xóa quả bằng inpainting Telea, ngoài bài giảng, rồi cho mô hình chấm lại. a_vgg16 chỉ nhìn nền vẫn đạt 0.8681, tức dựa nhiều vào nền; a_lenet chỉ đạt 0.2043. Grad-CAM, cũng ngoài bài giảng, cho thấy vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. [Chỉ hình trái, rồi hình phải] Với a_lenet trên ảnh Sabri này, vùng đó nằm ở nền, quả gần như không sáng, và xóa quả đi vẫn đoán Sabri. Điều này chưa khớp với bảng; nhóm em chưa giải thích được, và một ảnh không đại diện cho cả tập.

<a id="trang-58"></a>
### Trang 58. 4.6 So sánh 6 mô hình trên test (371 ảnh)

*Người nói: Nguyễn Anh Khoa (phần chung). 33 giây; lời nói 115 tiếng (giới hạn 132).*

Đây là bảng tổng hợp sáu mô hình trên cùng tập test. Mô hình truyền thống học lại trên train cộng val, còn CNN học trên train. [Chỉ dòng in đậm ở giữa] Histogram H-S ghép HOG với Logistic Regression đúng toàn bộ; khoảng tin cậy của nó suy biến vì không có ảnh sai. [Chỉ dòng cuối] VGG16 sai 2 ảnh; dòng này là seed 42, seed cao nhất trong ba seed, trung bình ba seed thấp hơn một chút. [Chỉ cột KTC] Khoảng tin cậy của đặc trưng màu, HOG, VGG16 đều chạm tới một, chồng lên cấu hình ghép, nên nhóm em không xếp hạng trong nhóm dẫn đầu; của vector cạnh, LeNet thì nằm hẳn dưới một.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao macro-F1 là chỉ số chính?* Trả lời: Dữ liệu lệch lớp 2.2 lần; macro-F1 cho mỗi lớp trọng số như nhau (I1).
- *Nếu thầy hỏi: Cấu hình ghép đạt 1.0000 có phải hoàn hảo không?* Trả lời: Không: chỉ một mô hình (trad_fusion) đạt mức này, và chỉ đúng trên bộ dữ liệu này. Với 0/371 ảnh sai, KTC bootstrap suy biến; quy tắc 3/n cho cận trên 95% của tỉ lệ lỗi thật khoảng 0.8%. Trên bộ kiểm tra khó (trang sau) cấu hình này tụt mạnh khi hoán đổi nền.

<a id="trang-59"></a>
### Trang 59. 4.6 Ma trận nhầm lẫn của 6 mô hình trên test

*Người nói: Nguyễn Anh Khoa (phần chung). 13 giây; lời nói 47 tiếng (giới hạn 52).*

Đây là ma trận nhầm lẫn của sáu mô hình: hàng là lớp thật, cột là lớp dự đoán, số đỏ là ảnh sai. [Chỉ hàng Sagor của vector cạnh và a_lenet] Có 18 trên 32 lượt sai là Sagor bị đoán thành Bangla hoặc Champa, nhiều nhất ở vector cạnh và LeNet.

<a id="trang-60"></a>
### Trang 60. 4.7 Bộ kiểm tra khó (nhánh G)

*Người nói: Nguyễn Anh Khoa (phần chung). 34 giây; lời nói 118 tiếng (giới hạn 136).*

Nhóm em chấm lại sáu mô hình đã chốt trên sáu bản biến đổi của tập test: nền hoán đổi, làm tối, làm sáng, thêm nhiễu, xoay và che một phần. [Chỉ cột cuối] Điểm bền là độ đo nhóm em tự đặt: trung bình cộng macro-F1 của sáu bộ đó. Không mô hình nào thấy ảnh biến đổi khi học. Nền hoán đổi là ghép quả lên nền của ảnh khác lớp; nền này có được nhờ xóa quả bằng inpainting Telea, ngoài bài giảng. [Chỉ dòng Ghép, cột Nền hoán đổi] Kết quả: cấu hình ghép đúng hết test nhưng khi hoán đổi nền chỉ còn 0.4099. [Chỉ dòng in đậm] VGG16 có điểm bền cao nhất, 0.8971.

<a id="trang-61"></a>
### Trang 61. 4.8 Thực nghiệm khác với tài liệu tham khảo

*Người nói: Nguyễn Anh Khoa (phần chung). 32 giây; lời nói 112 tiếng (giới hạn 128).*

Bài báo dùng cùng bộ dữ liệu; nhóm em khác ở ba điểm. [Chỉ hàng 1] Một, chia dữ liệu: bài báo chia fold trên bản đã tăng cường, nên ảnh gốc và bản tăng cường của nó có thể ở hai phía; nhóm em chia trên ảnh gốc trước, và đo được mức thổi phồng nếu làm ngược lại. [Chỉ hàng 2] Hai, nhóm em kiểm tra mô hình nhìn quả hay nhìn nền và chấm trên bộ kiểm tra khó; bài báo không có phần này. [Chỉ hàng 3] Ba, chọn cấu hình: nhóm em dùng lưới 1925 cấu hình truyền thống, ba seed cho CNN, và quy tắc chọn truyền thống ghi trước khi chạy.

<a id="trang-62"></a>
### Trang 62. 4.9 Chương trình demo

*Người nói: Nguyễn Anh Khoa (phần chung). 80 giây; lời nói 232 tiếng (giới hạn 322).*

Nhóm em xin chạy chương trình demo, viết bằng Gradio, có hai mô hình: a_lenet và cấu hình truyền thống tốt nhất; VGG16 không đưa vào vì quá nặng. [Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống, kèm xác suất của bốn lớp và thời gian dự đoán trên máy này. [Tab 2. So sánh mô hình: bấm ảnh ví dụ Champa Kola, bấm Chạy tất cả mô hình.] Cùng một ảnh chạy qua a_lenet và mô hình truyền thống. [Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Sabri Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM tô màu vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Với a_lenet, vùng sáng nằm chủ yếu ở nền, quả gần như không sáng, như em đã nói ở phần CNN; nhóm em chưa giải thích được điều này. [Tab 6. Đánh giá theo metric: chọn LeNet, bấm Tính metric.] Tab này tính lại các độ đo trên toàn bộ tập test ngay trên máy. LeNet trong demo là biến thể đã chốt, ảnh 128: accuracy 0.9623, macro-F1 0.9583, sai 14 trên 371 ảnh, khớp bảng kết quả trên test. [Nếu còn thời gian: tab 4. Thử độ bền, mô hình mặc định a_lenet, ảnh Sabri Kola, chọn mẫu Nhiễu σ=10.] Với a_lenet, ảnh thêm nhiễu thì dự đoán vẫn không đổi. Trên bộ kiểm tra khó, nhiễu này chỉ làm macro-F1 của a_lenet giảm từ 0.9583 xuống 0.9546, còn cấu hình ghép tụt còn 0.1716.

**Chuyển người:** Bạn Hoàng Quốc Duy trình bày nhận xét và kết luận.

<a id="trang-63"></a>
### Trang 63. Tiêu đề phần: Nhận xét và kết luận

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-64"></a>
### Trang 64. Nhận xét: ưu điểm và hạn chế

*Người nói: Hoàng Quốc Duy (phần chung). 30 giây; lời nói 106 tiếng (giới hạn 120).*

[Chỉ mục Ưu điểm] Về ưu điểm: cấu hình ghép truyền thống đúng toàn bộ tập test; mọi lựa chọn đều có thực nghiệm; và nhóm em đo được thiên lệch theo nền, độ bền và rò rỉ dữ liệu, những điều chỉ nhìn accuracy sẽ không thấy. [Chỉ mục Hạn chế] Về hạn chế, lớn nhất là thiên lệch theo nền: chỉ nhìn vùng nền, cả mô hình truyền thống lẫn VGG16 vẫn đoán đúng phần lớn. Thứ hai, mỗi quả chụp nhiều mặt mà chia ngẫu nhiên, nên ảnh cùng một quả có thể ở cả train và test. Thứ ba, tập test nhỏ và CNN chỉ có ba seed.

<a id="trang-65"></a>
### Trang 65. Kết luận

*Người nói: Hoàng Quốc Duy (phần chung). 29 giây; lời nói 101 tiếng (giới hạn 116).*

Nhóm em đã xây dựng được chương trình nhận diện bốn giống chuối, cấu hình truyền thống tốt nhất đúng toàn bộ tập test. Bài học thứ nhất: phương pháp tốt khi tính chất của nó khớp với dữ liệu; histogram không biết vị trí, HOG không biết màu, nên ghép lại thì tốt. Bài học thứ hai: cách đánh giá quan trọng không kém mô hình, vì độ chính xác cao chưa chắc mô hình học đúng thứ cần học. Hướng phát triển là ảnh ở bối cảnh khác, chia dữ liệu theo quả, và thêm lớp ngoài bốn giống.

<a id="trang-66"></a>
### Trang 66. Tài liệu tham khảo

*Người nói: Hoàng Quốc Duy (phần chung). 8 giây; lời nói 27 tiếng (giới hạn 32).*

Đây là tài liệu tham khảo. [Chỉ dòng cuối] Nhóm em có dùng công cụ AI hỗ trợ và khai báo ở đây; chi tiết ở mục 7 báo cáo.

<a id="trang-67"></a>
### Trang 67. Cảm ơn thầy và các bạn đã lắng nghe

*Người nói: Hoàng Quốc Duy (phần chung). 5 giây; lời nói 19 tiếng (giới hạn 20).*

Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe; nhóm em xin nhận câu hỏi.

## 3. Kịch bản demo (80 giây, trang 62)

Lời nói của demo nằm ở trang 62 phía trên (các chỉ dẫn thao tác trong ngoặc vuông). Mục này là phần chuẩn bị và cách xử lý khi bị yêu cầu chạy ảnh khác.

Demo có hai mô hình. `a_lenet` là biến thể đã chốt `a_lenet_s128_sgd1e-3_b16` (ảnh 128, xem `models/models.json`). `trad_best` chính là `trad_fusion`. `a_vgg16` không có trong demo vì quá nặng.

Chuẩn bị trước buổi báo cáo:

- Mở sẵn chương trình bằng `python app/app.py`, mở trình duyệt ở http://127.0.0.1:7860. Lần dự đoán đầu của mỗi mô hình mất vài giây để nạp, nên bấm thử một lần trước khi lên trình bày.
- Ở tab 6, bấm sẵn **Tính metric** một lần cho tập test để lần bấm trên lớp ra kết quả ngay.
- Chỉ dùng các ảnh ví dụ có sẵn trong demo, là những ảnh nhóm đã chạy thử và biết chắc kết quả.
- Ảnh ví dụ Sagor Kola (`Sagor_Kola_110`, ảnh test) bị `a_lenet` đoán thành Bangla Kola (một trong các ảnh sai ở trang 53). Kịch bản không dùng ảnh này; nếu bị yêu cầu chạy thì nói trước là mô hình sai ảnh này.
- Grad-CAM của `a_lenet` ở tab 3: ảnh Bangla, Sabri, Sagor sáng ở nền; ảnh Champa sáng ở quả. Demo Grad-CAM dùng ảnh Sabri (như ảnh chụp trong báo cáo).
- Ngưỡng nhắc "không chắc chắn" của demo: `app/core.py:38` (`LOW_CONF`). Đây là quy ước của demo, không rút ra từ thí nghiệm.

| Bước | Thao tác | Ý chính khi nói |
|---|---|---|
| 1 | Tab **1. Dự đoán**: ảnh ví dụ Sabri Kola, bấm **Dự đoán** | tên giống, xác suất bốn lớp, thời gian; mô hình `a_lenet` |
| 2 | Tab **2. So sánh mô hình**: ảnh ví dụ Champa Kola, bấm **Chạy tất cả mô hình** | hai mô hình (`a_lenet`, `trad_best`) cùng trả về Champa Kola |
| 3 | Tab **3. Giải thích (Grad-CAM)**: ảnh ví dụ Sabri Kola, bấm **Tạo bản đồ nhiệt** | vùng sáng là vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán; với `a_lenet` vùng sáng nằm chủ yếu ở nền, quả gần như không sáng; nhóm chưa giải thích được. Không nói "mạng nhìn vào đâu" |
| 4 | Tab **6. Đánh giá theo metric**: chọn LeNet, bấm **Tính metric** | độ đo tính lại trên test, khớp bảng kết quả (macro-F1 0.9583); LeNet của demo là biến thể đã chốt, ảnh 128 |
| thêm | Tab **4. Thử độ bền**, mẫu "Nhiễu σ=10" (chỉ khi còn thời gian) | dùng `a_lenet`, là mô hình mặc định của tab 4; macro-F1 trên bộ kiểm tra khó 0.9546, so với 0.9583 trên test sạch |

Bước "thêm" chỉ nói về `a_lenet`. Không nói `trad_fusion` bền với nhiễu: trên bộ kiểm tra khó, nhiễu σ=10 làm `trad_fusion` còn 0.1716. Mẫu nhiễu của demo nằm ở `app/app.py:145` (`"Nhiễu σ=10"`).

**Khi thầy hoặc các bạn yêu cầu chạy một ảnh khác:**

1. Nói trước dự đoán của mình. Ảnh chuối thuộc 4 giống, một quả trên nền trơn: "Em dự đoán chương trình sẽ nhận đúng." Ảnh ngoài phạm vi (giống khác, quả khác, con vật, nải chuối, nền phức tạp): "Ảnh này nằm ngoài phạm vi bài toán. Chương trình vẫn chạy và sẽ trả về một trong bốn giống, vì đầu ra của bài toán chỉ có bốn lớp."
2. Chạy ảnh. Chương trình không báo lỗi với bất kỳ ảnh nào.
3. Khi được hỏi kết quả đúng hay sai với ảnh ngoài phạm vi: "Chương trình chạy đúng theo phát biểu bài toán: output là một trong bốn giống. Ảnh này không thuộc tập nhãn nên không có nhãn đúng để so. Muốn chương trình trả lời 'không phải bốn giống này' thì phải phát biểu lại bài toán với lớp thứ năm; phần đó nhóm em chưa làm và đã ghi trong hạn chế."
4. Không nói rằng ảnh ngoài phạm vi sẽ có xác suất thấp: mô hình chỉ chia xác suất cho 4 lớp, nên ảnh ngoài phạm vi vẫn có thể ra xác suất rất cao. Dòng nhắc "mô hình không chắc chắn" chỉ hiện khi xác suất cao nhất dưới ngưỡng `app/core.py:38` (`LOW_CONF`); ngưỡng này là quy ước của demo.
5. Không tự chọn ảnh khó để chạy. Chỉ chạy ảnh ngoài kịch bản khi được yêu cầu.

## 4. Nếu thiếu thời gian (bản rút)

Các trang dưới đây vẫn để trên màn hình, chỉ nói đúng câu ở cột cuối rồi chuyển trang; các trang khác nói như mục 2. Số giây còn lại theo phần và độ lệch giữa ba phần riêng tính ở dòng dưới bảng. Trang tài liệu tham khảo không rút (câu khai báo AI phải nói đủ).

| Trang | Nội dung | Người nói | Bình thường | Bản rút | Câu nói trong bản rút (số tiếng) |
|---|---|---|---|---|---|
| 2 | Nội dung báo cáo | Hoàng Quốc Duy | 9 s | 3 s | "Bài trình bày gồm năm phần như trên slide." (9 tiếng) |
| 7 | Phạm vi và giả định | Hoàng Quốc Duy | 17 s | 7 s | "[Chỉ khung trên] Phạm vi theo đúng bộ dữ liệu: bốn giống, ảnh tĩnh, mỗi ảnh một quả; không xác định vị trí quả, không phân loại độ chín." (26 tiếng) |
| 8 | Minh họa bài toán | Hoàng Quốc Duy | 11 s | 3 s | "Hình này minh họa phát biểu vừa nêu." (8 tiếng) |
| 10 | Tổng quan phương pháp | Hoàng Quốc Duy | 29 s | 17 s | "[Chỉ hàng trên của sơ đồ] Nhóm em giải theo hai hướng. Hướng một, truyền thống: rút đặc trưng màu và hình dạng, chuẩn hóa, ghép lại, rồi đưa vào KNN hoặc Logistic Regression. [Chỉ hàng dưới] Hướng hai, học sâu: LeNet học từ đầu, và VGG16 dùng lại thân đã học trên ImageNet. Hai hướng dùng chung một cách chia dữ liệu và một bộ độ đo." (61 tiếng) |
| 11 | Đặc trưng màu: ý tưởng | Nguyễn Thái Duy | 26 s | 6 s | "Đặc trưng màu đếm tỉ lệ điểm ảnh theo từng khoảng màu, bỏ vị trí và gồm cả màu nền." (20 tiếng) |
| 13 | Đặc trưng cạnh: ý tưởng | Nguyễn Thái Duy | 19 s | 5 s | "Toán tử cạnh cho độ lớn gradient trên ảnh xám: chỉ có hình dạng, không có màu." (17 tiếng) |
| 15 | KNN: ý tưởng | Nguyễn Thái Duy | 19 s | 4 s | "KNN không học tham số: ảnh mới lấy nhãn của các ảnh train gần nhất." (15 tiếng) |
| 17 | Phân đoạn (tách nền): ý tưởng | Nguyễn Thái Duy | 21 s | 6 s | "Phân đoạn bằng ngưỡng; trên ảnh xám, ngưỡng cắt mất một phần quả vì vỏ vàng sáng gần bằng nền." (20 tiếng) |
| 19 | HOG: ý tưởng | Hoàng Quốc Duy | 21 s | 6 s | "Phần của em gồm HOG, Logistic Regression, ghép đặc trưng và cách chọn mô hình; HOG đếm hướng gradient theo từng ô." (22 tiếng) |
| 21 | Logistic Regression: ý tưởng | Hoàng Quốc Duy | 18 s | 6 s | "[Chỉ đường đen trong hình] Logistic Regression tìm biên tuyến tính giữa các lớp; hình dùng hai đặc trưng thật của ảnh Bangla và Champa." (20 tiếng) |
| 23 | Ghép đặc trưng: ý tưởng | Hoàng Quốc Duy | 23 s | 5 s | "Ghép đặc trưng thì phải chuẩn hóa trước khi nối, nếu không HOG nhiều chiều lấn át phần màu." (19 tiếng) |
| 26 | LeNet: ý tưởng | Nguyễn Anh Khoa | 17 s | 7 s | "[Chỉ sơ đồ, từ trái sang phải] LeNet gồm các lớp tích chập và gộp xen kẽ để rút đặc trưng, rồi các lớp kết nối đầy đủ để phân lớp." (24 tiếng) |
| 28 | Transfer learning với VGG16: ý tưởng | Nguyễn Anh Khoa | 17 s | 5 s | "Transfer learning: dùng thân VGG16 đã học trên ImageNet, đóng băng, chỉ học phần đầu mới." (18 tiếng) |
| 48 | 4.5 CNN: số tham số và lượng dữ liệu (N1, N2) | Nguyễn Anh Khoa | 35 s | 22 s | "[Chỉ bảng] Thí nghiệm N2 cho hai CNN học trên một phần tập train, dùng run cơ sở, chưa phải cấu hình chốt. Từ một phần tư lên toàn bộ tập train, a_lenet tăng từ 0.9230 lên 0.9678, a_vgg16 chỉ từ 0.9704 lên 0.9879: thân đã học trên ImageNet giúp VGG16 cần ít ảnh hơn." (76 tiếng) |
| 62 | 4.9 Chương trình demo | Nguyễn Anh Khoa | 80 s | 45 s | demo chỉ làm bước 1 (dự đoán) và bước 3 (Grad-CAM): "Nhóm em xin chạy chương trình demo, viết bằng Gradio, có hai mô hình: a_lenet và cấu hình truyền thống tốt nhất; VGG16 không đưa vào vì quá nặng. [Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống, kèm xác suất của bốn lớp và thời gian dự đoán trên máy này. [Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Sabri Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM tô màu vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Với a_lenet, vùng sáng nằm chủ yếu ở nền, quả gần như không sáng, như em đã nói ở phần CNN; nhóm em chưa giải thích được điều này." (103 tiếng) |

Còn lại theo phần: phần chung 439 s; Nguyễn Thái Duy 331 s; Hoàng Quốc Duy 329 s; Nguyễn Anh Khoa 347 s. Tổng 1446 s (khoảng 24.1 phút) so với 1661 s; ba phần riêng lệch 5.4%.

Không rút các trang sau, vì chúng ứng với mục chấm trong phiếu đánh giá hoặc là chỗ cho thấy mỗi lựa chọn đều có thực nghiệm: lý do (4), phát biểu bài toán (6), dataset (32), độ đo (34), các trang "chọn cấu hình" (35, 39, 41, 42, 49), thực nghiệm nhóm tự thiết kế về tách nền (40), lưới bộ tối ưu của CNN (50, 51), so sánh trên test (58), khác tài liệu tham khảo (61), kết luận (65).

Nếu còn trễ hơn nữa: ở các trang "ý tưởng" còn lại chỉ nói câu đầu; mục "Nếu thầy hỏi" để dành cho phần hỏi đáp.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file này) và **chỗ trong code** dạng `file:dòng`. Khi thầy bảo mở code, mở đúng dòng đó; tham số nằm ở `src/params.py`. Bảng số liệu ở các trang phụ lục ghi trong câu trả lời. Danh sách dài hơn: `docs/hoi-dap-bao-ve.md`.

Nguyên tắc khi trả lời: trả lời bằng số và chỉ vào bảng hoặc dòng code; câu nào chưa có thực nghiệm thì nói thật là chưa có và không đoán thêm; đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn lại, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: input là một ảnh chụp một quả chuối, output là một trong bốn giống kèm xác suất bốn lớp. Nhóm em không định vị quả, không có khung bao. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về đúng một nhãn. Bốn nhãn: `src/config.py:15` (`CLASS_NAMES`).

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần; bảng dưới lấy từ dòng code làm việc đó (bảng gốc: `src/params.py:96` (`INPUT_SCALE`)). Trong hai CNN: chỉ LeNet chia 255, và việc chia nằm trong mô hình (`src/models/cnn/models.py:25` (`layers.Rescaling(1 / 255.0, name="rescale")(inp)`)). VGG16 nhận 0-255 rồi trừ trung bình ImageNet, không chia 255 (`src/models/cnn/models.py:47` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`)).

| Thành phần | Thang giá trị | Nơi trong code |
|---|---|---|
| Ảnh đọc vào, mọi mô hình | RGB uint8 0-255, resize 256×256 (cv2.INTER_AREA) | `src/core/data.py:33` (`cv2.COLOR_BGR2RGB`); `src/core/data.py:35` (`interpolation=cv2.INTER_AREA`) |
| Histogram RGB/HSV/H-S | đếm trên 0-255 (H của OpenCV: 0-179), chia tổng = 1; trước bộ phân lớp: z-score | `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`); `src/features/color.py:17` (`h / max(h.sum(), 1e-9)`); `src/models/traditional.py:30` (`[StandardScaler()]`) |
| Moment màu | H/179, S/255, V/255 → 0-1 | `src/features/color.py:42` (`1 / 179.0, 1 / 255.0, 1 / 255.0`) |
| Màu chủ đạo | RGB/255 → 0-1 | `src/features/color.py:54` (`astype(np.float32) / 255.0`) |
| Vector cạnh | ảnh xám 0-255, không chia; z-score trước bộ phân lớp | `src/features/edge.py:21` (`g = gray.astype(np.float32)`) |
| HOG | ảnh xám 0-255; chuẩn hóa L2 theo block nên không phụ thuộc thang | `src/features/hog.py:67` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)`) |
| a_lenet | 0-255 vào, lớp Rescaling(1/255) trong mô hình → 0-1 | `src/models/cnn/models.py:25` (`layers.Rescaling(1 / 255.0`) |
| a_vgg16 | 0-255, trừ trung bình ImageNet từng kênh, không chia 255 | `src/models/cnn/models.py:47` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`); `src/params.py:58` (`IMAGENET_MEAN_RGB`) |

**C3. Tham số này đặt ở đâu? Seed bao nhiêu, chia tập thế nào, vì sao 70/15/15, vì sao 5 fold?**
Tham số chính ở `src/params.py`. Seed 42 (`src/params.py:13` (`SEED`)), tỉ lệ (0.7, 0.15, 0.15) (`src/params.py:15` (`SPLIT`)), phân tầng theo lớp; lệnh chia thật ở `src/experiments/chung/split_data.py:27` (`train_test_split(df, test_size=0.30`) (giá trị trong params là bản ghi lại, `test_params` kiểm hai chỗ trùng nhau). Kết quả: train 1729 ảnh, val và test mỗi tập 371 ảnh. Val đủ lớn để chọn cấu hình CNN mà test vẫn đủ để chấm. 5 fold (`src/params.py:17` (`N_FOLDS`)) cho độ lệch chuẩn giữa các fold, dùng làm thước đo "chưa đủ cơ sở phân biệt"; mỗi fold vẫn đủ ảnh của cả bốn lớp.

**C4. Cross-validation làm thế nào?**
Hướng truyền thống: 5-fold phân tầng, xáo trộn với seed cố định, trên train + val (`src/core/cv.py:19` (`StratifiedKFold(n_splits, shuffle=True, random_state=seed)`)). Mỗi fold học lại cả bước chuẩn hóa lẫn bộ phân lớp, vì z-score nằm trong pipeline (`src/models/traditional.py:69` (`return make_pipeline(*steps)`)), nên trung bình và độ lệch chuẩn chỉ tính trên phần huấn luyện của fold đó. Điểm báo cáo là trung bình ± độ lệch chuẩn macro-F1 qua các fold (`src/core/cv.py:47` (`"macro_f1_std": float(np.std(f1["clean"]))`)). CNN không chạy CV (huấn luyện 5 lần mỗi cấu hình quá tốn thời gian): học trên train, chọn theo val, mỗi ô chạy 3 seed (`src/params.py:87` (`CNN_SEEDS`)).

**C5. Có rò rỉ tập test không?**
Test không dùng để chọn; L3 và test 3 seed chỉ để báo cáo. Truyền thống chọn bằng CV trên train + val. CNN chọn theo trung bình macro-F1 val của 3 seed (`src/experiments/chung/grid.py:425` (`def pick_cell`)); dừng sớm cũng theo val (`src/models/cnn/train.py:89` (`class F1Checkpoint`)). Test chấm cấu hình đã chọn (`src/experiments/chung/final_eval.py:121` (`bootstrap_ci`) tính khoảng tin cậy trên đó). Hai điều nhóm em tự khai. Một: L3 chấm cả 1925 cấu hình trên test, chỉ để đo mức lạc quan của cách chọn theo test (PL 12). Hai: các bảng L11-L14 có cột test của 3 seed, chỉ để báo cáo. Ngoài ra mỗi quả chụp nhiều mặt, nên ảnh cùng một quả có thể ở cả train lẫn test. Rò rỉ kiểu bản Augmented (tăng cường trước khi chia) thì nhóm em đã đo và tránh (PL 18).

**C6. Vì sao dùng macro-F1 làm chỉ số chính?**
Dữ liệu lệch lớp (Champa Kola 994 ảnh, Bangla Kola 444 ảnh). Bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Macro-F1 là trung bình F1 của bốn lớp, mỗi lớp trọng số như nhau (`src/core/metrics.py:24` (`"macro_f1": float(f1_score(y_true, y_pred, average="macro"`)), nên lớp ít ảnh bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: PL 1.

**C7. Khoảng tin cậy bootstrap tính thế nào? Vì sao cần? (ngoài bài giảng, Efron)**
Lấy mẫu lại có hoàn lại 371 ảnh test 2000 lần (`src/params.py:74` (`BOOTSTRAP_N`)), mỗi lần tính macro-F1, lấy phân vị 2.5% và 97.5% làm khoảng tin cậy 95% (`src/experiments/chung/final_eval.py:121` (`def bootstrap_ci`); seed 42). Cần vì tập test nhỏ: hai mô hình chênh một hai ảnh có thể chỉ do ảnh nào rơi vào test. Hai quy ước nhóm tự đặt. Một: trên CV, chênh nhỏ hơn độ lệch chuẩn giữa các fold thì nói "chưa đủ cơ sở phân biệt". Hai: chỉ thay cấu hình đã chốt khi cấu hình mới hơn quá một độ lệch chuẩn, ghi trước khi chạy (`src/experiments/chung/grid.py:418` (`def keep_or_replace`)).

**Nếu thầy hỏi "điểm bền tính thế nào?"** (độ đo nhóm tự định nghĩa cho bộ kiểm tra khó, nhánh G): điểm bền là trung bình macro-F1 trên 6 phiên bản biến đổi của tập test. Sáu phép: nền hoán đổi (quả ghép lên nền của ảnh lớp khác), V × 0.6, V × 1.4, nhiễu Gauss σ=10, xoay +30°, che 25% (danh sách phép: `src/core/stress.py:12` (`STRESS = `); công thức: `src/experiments/chung/pipeline.py:108` (`"robust_score": float(np.mean(`)). Mỗi phép có trọng số như nhau. Đây là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác. Điểm bền của `trad_fusion` là 0.7276, của `a_vgg16` là 0.8971.

**C8. Kết quả 1.0000 có đáng tin không? Có quá khớp không?**
Chỉ một mô hình đúng hết test: `trad_fusion` (0 ảnh sai trên 371). Khoảng tin cậy của nó là [1.0000; 1.0000], suy biến vì không có ảnh sai nên mọi mẫu bootstrap đều ra 1.0000. Khi đó dùng quy tắc 3/n: với 0 lỗi trên n ảnh, cận trên 95% của tỉ lệ lỗi thật khoảng 3/n, với n = 371. Mỗi ảnh sai ứng với một bước nhỏ của accuracy, nên 0 sai so với 1 sai của `trad_color` chỉ là chênh một ảnh. Không có nghĩa mô hình nhận giống chuối hoàn hảo. Chỉ nhìn vùng nền, `trad_fusion` vẫn đạt 0.9862 (S2). Khi quả bị ghép lên nền của lớp khác, nó tụt còn 0.4099 (PL 86).

**C9. Phần của nhóm khác tài liệu tham khảo ở đâu?**
Trang 61. Nhóm làm thêm năm việc. D1 và D2: đo rò rỉ khi tăng cường trước khi chia, và đối chiếu hai phiên bản dataset (PL 18, PL 2). S2 và S2CNN: kiểm tra thiên lệch nền bằng cách chỉ đưa vùng nền hoặc vùng quả vào mô hình. Nhánh G: bộ kiểm tra khó 6 phép biến đổi. L3: đo mức lạc quan khi chọn theo test (PL 12). Quy tắc chọn truyền thống ghi trước khi chạy, và mọi mô hình CNN chạy 3 seed. Số của bài báo chỉ được trích kèm nguồn [n] ở trang 61; nhóm không có số tái hiện của bài báo.

**C10. Em dùng AI vào việc gì? Dòng code này làm gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang 66): Claude Code (các mô hình Claude Opus và Fable) và Codex CLI. AI đề xuất kế hoạch thí nghiệm, thiết kế các lưới bổ sung và quy tắc chọn, dàn ý slide, câu hỏi dự trù. AI hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp báo cáo và slide, rà soát chéo kết quả. Nhóm xem xét mọi đề xuất rồi mới dùng. Số liệu do code của nhóm sinh ra, lưu trong `results/`; cấu hình máy ghi trong `results/environment*.txt`. Mỗi người phải tự đọc hết các file trong thư mục của mình (`src/experiments/<tên>/`, các file đặc trưng hoặc mô hình mình trình bày) để giải thích được từng dòng khi được chỉ vào.

**C11. Dataset nhóm tự thu thập hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự, Mendeley Data, giấy phép CC BY 4.0. Version 2 có 2471 ảnh gốc. Nhóm em chỉ chia lại thành train, val, test; danh sách ảnh từng tập ở `data/splits/`.

**C12. CNN chạy trên máy nào? Chạy lại trên máy khác có ra cùng số không?**
Huấn luyện CNN trên WSL2 với GPU RTX 4060. Bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện. Dự đoán CNN trên CPU trùng số ghi lúc huấn luyện trên GPU. Phần vượt ngưỡng của L10 chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Không có số CPU so với GPU trong `results/`, nên không đưa số.

**C13. Vì sao chỉ dùng các phương pháp này, không dùng mô hình mạnh hơn hay kỹ thuật khác ngoài bài giảng? (câu "vì sao không dùng")**
Đồ án giữ trong phạm vi bài giảng CS231: KNN, Logistic Regression, LeNet, VGG16 đóng băng. Lý do là phạm vi môn học, không phải vì đã so và thấy phương pháp khác kém. Nhóm không có số của phương pháp nào khác trong `results/`, nên không kết luận chúng tốt hay kém trên bộ dữ liệu này. Phương pháp ngoài bài giảng chỉ dùng ở chỗ cần cho đánh giá hoặc kiểm thử (bootstrap, Grad-CAM, inpainting, Hellinger, dừng sớm, momentum), mỗi cái nói một câu kèm nguồn. Lưới truyền thống có 1925 cấu hình (PL 4).

### 5.2 Nguyễn Thái Duy

**T1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
(8, 8, 8) bin (`src/params.py:22` (`HSV_BINS`)). Thí nghiệm M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh là 4096 chiều, phần lớn phần tử bằng 0 nên KNN giảm (PL 25). Lưới đầy đủ số bin × bộ phân lớp là L6 (`src/params.py:84` (`COLOR_BINS_GRID`)). Tốt nhất là Hist HSV (16×16×16 bin) + LogReg C=0.1, CV 0.9927 ± 0.0034 so với 0.9913 ± 0.0051. Chênh chưa quá một độ lệch chuẩn nên giữ 8 bin (PL 97).

**T2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
H của OpenCV với ảnh 8 bit là 0-179 (chia đôi độ), S và V 0-255; khoảng histogram khai báo ở `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`). Bỏ V vì V là độ sáng. M2 nhân V với 0.6: Hist HSV LogReg sụt +0.673 ± 0.035, Hist H-S LogReg chỉ sụt +0.027 ± 0.011 (PL 23). Hist H-S: `src/features/color.py:28` (`def hs_hist`). Hist H-S là phần màu của `trad_fusion`.

**T3. Histogram có chuẩn hóa không? Moment màu và màu chủ đạo là gì, vì sao k = 3?**
Mỗi histogram chia cho tổng nên tổng bằng 1 (`src/features/color.py:17` (`h / max(h.sum(), 1e-9)`)); trước bộ phân lớp còn z-score trong pipeline (`src/models/traditional.py:30` (`[StandardScaler()]`)). Moment màu: trung bình, độ lệch chuẩn và moment bậc ba của từng kênh, 9 chiều (`src/features/color.py:35` (`def color_moments`)). Màu chủ đạo: k-means với k = 3 (`src/params.py:25` (`DOMINANT_K`)) trên ảnh thu nhỏ 64 × 64, khởi tạo k-means++ và seed cố định (`src/features/color.py:57` (`cv2.KMEANS_PP_CENTERS`)). L10 dò k trong (2, 3, 4, 5, 8); nó không thành đặc trưng cuối (PL 101).

**T4. CCV khác histogram ở đâu? Vì sao `trad_color` đổi từ Hist HSV sang CCV, quyết định này đáng tin không?**
CCV tách mỗi màu thành phần "liên kết" (nằm trong vùng liên thông đủ lớn) và "không liên kết", nên nhạy với bố cục; histogram thì không (`src/features/color.py:85` (`coherent = sizes[lab] >= tau`), M5, PL 29). L10 dò mức lượng tử và ngưỡng liên kết (`src/params.py:89` (`CCV_GRID`)). Cấu hình tốt nhất của L10 CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 đạt CV 0.9967 ± 0.0020, cấu hình chọn ở L1 0.9913 ± 0.0051; chênh +0.0054, quyết định "thay". Nói thẳng đây là quyết định sát ngưỡng: +0.0054 so với ĐLC 0.0051. Phần vượt ngưỡng chỉ 0.0003; hai cấu hình này tính trên WSL và trên Windows cho cùng số (PL 101).

**T5. Mặt nạ Sobel, Prewitt, Roberts khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 (đường chéo), Prewitt và Sobel 3 × 3 (Sobel có trọng số 2 ở giữa nên làm trơn hơn), Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở `src/features/edge.py:10` (`KERNELS`); độ lớn gradient `src/features/edge.py:27` (`return np.sqrt(gx * gx + gy * gy)`); danh sách toán tử `src/params.py:32` (`EDGE_OPS`).

**T6. Vector cạnh 512 chiều gồm những gì? Vì sao chọn Roberts trong khi C1 cho thấy Roberts nhạy nhiễu?**
Tổng độ lớn gradient theo 256 hàng và 256 cột của ảnh xám (`src/features/edge.py:35` (`return np.concatenate([mag.sum(1), mag.sum(0)])`)). Roberts được chọn theo điểm CV trên ảnh sạch: Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138, Laplacian 0.9406 ± 0.0135. Chênh với Prewitt và Sobel nhỏ hơn độ lệch chuẩn. C1 đo khi thêm nhiễu Gauss: ở σ=5 vector Roberts đổi 1.00, Prewitt 0.43 (PL 33). Nhiễu σ=10 làm `trad_edge` còn 0.0850 trên bộ kiểm tra khó, khớp C1. Ảnh gốc không có nhiễu đó. Nếu ảnh thật có nhiễu thì nên dùng Prewitt hoặc Sobel.

**T7. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh nhị phân sau lọc cực đại và ngưỡng kép, thêm hai ngưỡng phải chọn. Vector cạnh của nhóm cộng độ lớn gradient theo hàng và cột, nên dùng thẳng gradient của 4 toán tử (`src/features/edge.py:19` (`def gradient_magnitude`)). Canny không nằm trong 4 toán tử nhóm dùng. Nói thật: chưa có thực nghiệm với Canny.

**T8. Vì sao KNN dùng k = 1? Bài giảng nói k nhỏ nhạy nhiễu?**
k không đặt trước mà chọn bằng CV trong lưới (`src/params.py:37` (`KNN_K`)). P1: quy tắc k = số lớp + 1 = 5 kém k chọn bằng CV; k = 1 tốt nhất ở cả ba đặc trưng, ví dụ HOG 0.9462 ± 0.0074 so với 0.9665 ± 0.0110 (PL 48). So từng cặp cấu hình chỉ khác k: k = 3 kém k = 1 ở 89.8% số cặp, k = 9 ở 97.5% (PL 3). Điều kiện: mỗi quả chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác. `trad_edge` dùng Roberts + KNN k=1, Manhattan, ưu tiên điểm gần.

**T9. Vì sao Manhattan? Hellinger là gì (ngoài bài giảng)? KNN có cần chuẩn hóa không?**
Có, vì các chiều khác thang. Lưới thử 4 cách chuẩn hóa và độ đo (`src/params.py:48` (`KNN_SCALINGS`)). Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp; với vector cạnh Roberts, z-score + Euclidean 0.9116 lên 0.9550 khi dùng Manhattan. Hellinger: căn bậc hai của histogram đã chia tổng rồi tính Euclidean (`src/models/traditional.py:22` (`def _sqrt_l1`)), chỉ cho đặc trưng histogram vì cần giá trị không âm. Hellinger là phần nhóm thêm ngoài bài giảng, dùng để so sánh. Euclidean và cosine: trên vector đơn vị cho cùng láng giềng (PL 51).

**T10. KNN có "huấn luyện" không? K-D Tree hay Ball Tree có cho kết quả khác không? (ngoài bài giảng)**
Không học tham số: chỉ lưu đặc trưng ảnh train, tính khoảng cách lúc dự đoán. Nhóm tìm láng giềng trực tiếp (`src/params.py:41` (`KNN_DEFAULT`)). Dòng này là mặc định của `make_clf`, nên ghi `n_neighbors=5`; k thật được chọn trong lưới. P4: K-D Tree và Ball Tree cho kết quả trùng Brute Force, chỉ đổi tốc độ. Với HOG 3780 chiều, K-D Tree dự đoán 420 ảnh mất 2318.0 ms so với 76.2 ms của Brute Force (PL 56; code `src/experiments/thaiduy/knn.py:175` (`KNeighborsClassifier(5, algorithm=alg, n_jobs=1).fit(X[tr], y[tr])`)).

**T11. Otsu chọn ngưỡng thế nào? Vì sao không dùng ngưỡng cố định 127? Đánh giá mask bằng gì?**
Otsu (bài giảng) chọn ngưỡng làm cực đại phương sai giữa hai lớp điểm ảnh. Nhóm áp Otsu lên khoảng cách màu Lab tới màu nền, lấy từ viền 8 px (`src/core/segmentation.py:54` (`def otsu_color_distance`)). Ngưỡng cố định `src/params.py:66` (`SEGMENT`) dựa trên ảnh xám, mà vỏ vàng sáng gần bằng nền nên bị cắt nhầm. S1 (chưa có mask thật nên không tính IoU với nhãn): số mảnh rời trung bình, ngưỡng toàn cục 11.6, Otsu xám 2.9, Otsu khoảng cách màu 2.5, thêm hậu xử lý 1.0 (PL 65). Ngưỡng thích nghi và k-means: `src/core/segmentation.py:36` (`def adaptive`), `src/core/segmentation.py:42` (`def kmeans_color`).

**T12. Hậu xử lý mask là gì? Mask có sai không?**
Hậu xử lý do nhóm thêm sau Otsu (ngoài bài giảng): đóng rồi mở hình thái, giữ thành phần liên thông lớn nhất, lấp lỗ (`src/core/segmentation.py:110` (`def clean`)). Lý do: mask thô còn vài mảnh và lỗ. Mask vẫn có thể sai ở bóng đổ hoặc viền quả; nhóm không có mask thật để đo. Mask theo mô hình nền bậc hai (`src/core/segmentation.py:105` (`def banana_mask_v2`)) chỉ để tạo ảnh "nền hoán đổi" cho bộ kiểm tra khó và demo. Nó không phải mô hình nhận dạng.

**T13. Tách nền rồi kết quả tăng hay giảm? Ảnh "chỉ vùng nền" tạo thế nào?**
S2 trên 5-fold. Hist HSV + LogReg: toàn ảnh 0.9913, chỉ vùng chuối 0.9639, chỉ vùng nền 0.9335. HOG + LogReg: chỉ vùng chuối 0.8844, chỉ vùng nền 0.9797. Vùng nền cho điểm cao: dữ liệu thiên lệch nền (PL 67). Ảnh chỉ nền: nới mask rồi xóa quả bằng inpainting Telea [11] (ngoài bài giảng; `src/experiments/thaiduy/segment.py:112` (`return cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)`)). Kiểm vết còn lại và phép thử không cần mask (ghép 4 góc ảnh 64 × 64, chỉ 2.5% điểm ảnh thuộc quả): HOG vẫn đạt 0.9679 (PL 67).

**T14. L5 làm gì? Đưa nền phẳng hay cắt quả vào có giúp không?**
L5 đổi vùng ảnh đưa vào rút đặc trưng: nền phẳng, cắt theo khung bao lấy từ mask (lề `src/params.py:83` (`L5_CROP_MARGIN`)), hoặc cả hai (`src/params.py:82` (`L5_LEVELS`)). Không mức nào hơn cấu hình đã chốt quá một độ lệch chuẩn. Ví dụ cấu hình tốt nhất mới Hist HSV [bg+crop] + KNN k=1, Hellinger, bình chọn số đông đạt 0.9945 ± 0.0016, so với 0.9964 ± 0.0031 (PL 94). Nhóm không có phát biểu nào về định vị quả: mask chỉ cho khung bao thô.

### 5.3 Hoàng Quốc Duy

**Q1. HOG: vì sao 64 × 128, cell 8, 9 bin? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc (`src/params.py:34` (`HOG`)). 64 × 128 với cell 8 cho 8 × 16 cell; block 2 × 2 trượt 1 cell cho 7 × 15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780 (`src/features/hog.py:82` (`def hog_dim`)). C3 (bộ phân lớp cố định): số bin gần như không tạo khác biệt với LogReg (PL 40). Lưới tham số HOG × bộ phân lớp là L4c (`src/params.py:80` (`HOG_GRID`)): tốt nhất HOG 128×128, cell 8, 12 bin + LogReg C=0.01, CV 0.9871 ± 0.0045 so với 0.9861 ± 0.0069; chênh chưa quá một độ lệch chuẩn nên giữ (PL 92).

**Q2. Hướng gradient có dấu hay không dấu? "Chia phiếu cho hai bin" là gì? HOG tự cài có khớp thư viện không?**
Không dấu, 0-180° (`src/features/hog.py:38` (`% 180.0`)). Mỗi điểm ảnh góp độ lớn gradient cho hai bin gần nhất, tỉ lệ theo khoảng cách tới tâm bin, như bài giảng (`src/features/hog.py:47` (`if soft:`)). Tự cài khớp thư viện: chạy `python -m src.features.hog` thì so với `skimage.feature.hog` trên 20 ảnh, lệch cỡ 10⁻⁷ (`src/features/hog.py:91` (`from skimage.feature import hog as sk_hog`)). Khi đối chiếu, bản tự cài tắt chia phiếu.

**Q3. Chuẩn hóa block của HOG để làm gì?**
Chuẩn hóa L2 theo block (`src/features/hog.py:67` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True) + eps ** 2)`)) khử thay đổi độ sáng dạng nhân. C2: nhân V với 0.6, HOG có chuẩn hóa sụt +0.004 ± 0.004 (LogReg), không chuẩn hóa sụt +0.079 ± 0.009 (PL 36). Với V × 1.4 thì không còn là phép nhân thuần túy vì ảnh bão hòa ở 255; đừng kết luận gì ở chiều đó.

**Q4. C trong Logistic Regression là gì? Vì sao HOG dùng C = 0.1 còn cấu hình ghép dùng C = 100?**
C là nghịch đảo độ mạnh điều chuẩn L2: C lớn thì điều chuẩn yếu. Lưới C: (0.01, 0.1, 1.0, 10.0, 100.0) (`src/params.py:39` (`LOGREG_C`)); mỗi bộ đặc trưng chọn C riêng bằng CV. Cấu hình ghép cần C lớn vì chuẩn hóa từng phần chia mỗi phần cho √d, tương đương làm nhỏ C đi d lần (PL 5): ở C = 0.01 chuẩn hóa từng phần chỉ đạt 0.7034 (trung bình 30 cặp), ở C = 100 đạt 0.9769. Code: `src/models/traditional.py:56` (`def make_clf`).

**Q5. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nhóm đã thử: L4a mở rộng C ((1000.0, 10000.0), `src/params.py:78` (`LOGREG_C_EXT`)). Với cấu hình đã chốt, C = 100 đạt 0.9964 ± 0.0031, C = 1000 đạt 0.9940 ± 0.0045, C = 10000 đạt 0.9951 ± 0.0028. C lớn hơn không hơn nên giữ C = 100 (PL 87).

**Q6. "Chuẩn hóa từng phần" là công thức gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó (`src/models/traditional.py:49` (`np.full(d, 1.0 / np.sqrt(d))`), lớp `src/models/traditional.py:40` (`class BlockScaler`)). Sau z-score mỗi chiều có phương sai 1, nên một phần d chiều góp khoảng d vào bình phương khoảng cách. Chia √d thì mỗi phần góp khoảng 1: HOG 3780 chiều không còn lấn át Hist H-S 64 chiều. So với z-score chung khi mỗi cách dùng C hoặc k tốt nhất: LogReg: chuẩn hóa từng phần 0.9776 so với z-score chung 0.9713 (PL 4). Phải so ở C tốt nhất của từng cách, không so ở cùng C.

**Q7. Vì sao ghép màu với HOG mà không ghép với vector cạnh? Ghép cả ba thì sao?**
Ghép với HOG tăng điểm ở mọi đặc trưng màu: ví dụ Hist H-S LogReg riêng 0.9854, ghép từng phần 0.9964 (PL 6). Ghép cả ba là L4b: tốt nhất Hist HSV + Cạnh Laplacian + HOG + LogReg C=100, chuẩn hóa từng phần đạt 0.9963 ± 0.0023 so với 0.9964 ± 0.0031, nên không thêm cạnh (PL 90).

**Q8. Vì sao cấu hình ghép là Hist H-S + HOG, không phải Hist HSV hay CCV + HOG?**
Chọn theo CV trên lưới ghép (PL 4). L10 thử thay Hist H-S bằng CCV: 0.9938 ± 0.0028 so với 0.9964 ± 0.0031, quyết định "giữ (chưa đủ cơ sở phân biệt)". Đồng thời Hist H-S bỏ kênh V nên không phụ thuộc độ sáng (M2). Lựa chọn cuối do hàm chọn cấu hình (`src/experiments/quocduy/select.py:74` (`def main`)), đọc từ `results/select_traditional/selected.json`.

**Q9. Vì sao đo accuracy lại chưa đủ? I1 cho thấy gì?**
Dữ liệu mất cân bằng. Bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 0.1435. HOG + KNN k=31 có accuracy 0.884 mà recall thấp nhất chỉ 0.552 (Sagor) (PL 63; code `src/experiments/quocduy/imbalance.py:26` (`@experiment("I1", "Accuracy và macro-F1")`)). Dòng `a_lenet_frac25` của I1 dùng run cơ sở (`a_lenet` 64×64 Adam), không phải biến thể chốt. Với 6 mô hình cuối, macro-F1 và accuracy chênh rất ít, nên chênh đáng kể chỉ xảy ra ở bộ phân lớp yếu.

**Q10. Chọn cấu hình theo CV, sao không lấy cấu hình có điểm test cao nhất? (L3)**
Chọn theo test cho con số lạc quan. L3 chấm 1925 cấu hình: chọn theo test cao hơn chọn theo CV +0.0035 (màu), +0.0090 (cạnh), +0.0035 (HOG) (PL 12). Tương quan hạng giữa CV và test dùng hệ số Spearman [40] (ngoài bài giảng): nó đo hai thứ tự có cùng chiều không, từ 0 đến 1 là cùng chiều. L3 chỉ để báo cáo, không dùng chọn mô hình (`src/experiments/quocduy/grid.py:25` (`def l3`)).

**Q11. Quy tắc "hơn quá 1 độ lệch chuẩn" ghi lúc nào? Có đổi sau khi thấy số không?**
Quy tắc truyền thống ghi trước khi chạy L4-L10 (`docs/ke-hoach-thuc-nghiem.md` mục 14): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một ĐLC CV của cấu hình đã chốt (`src/experiments/chung/grid.py:418` (`def keep_or_replace`)). Dung sai số thực: đúng bằng một ĐLC là giữ. Riêng quy tắc chọn CNN đặt sau khi đã xem kết quả lưới (câu K8), của phần Khoa.

**Q12. `trad_fusion` đúng hết test, KTC [1; 1]: nói gì? Slide lỗi dùng ảnh nào?**
Không có ảnh test sai nên mọi mẫu bootstrap đều ra 1.0000: khoảng suy biến, không có nghĩa chắc chắn. Dùng quy tắc 3/n để nói cận trên của tỉ lệ lỗi. Slide lỗi của `trad_fusion` vì thế dùng ảnh sai out-of-fold 5-fold (`errors_trad_fusion.png`), tạo bởi `src/experiments/chung/error_figs.py:111` (`def fusion_oof`), không phải ảnh test. Nhóm ghi rõ điều này trên slide (47). Điểm yếu thật của nó lộ ở nhánh G: nền hoán đổi còn 0.4099, nhiễu σ=10 còn 0.1716.

**Q13. Khi nào LogReg thua KNN? Có luôn hơn không?**
Khi đặc trưng ít chiều. P6: moment màu 9 chiều, LogReg kém KNN -0.064; với HOG 3780 chiều LogReg hơn +0.039 (k = 5; PL 61). Khi KNN dùng cấu hình tốt nhất của nó (k = 1, Manhattan), LogReg chỉ hơn ít: HOG 0.9861 ± 0.0069 so với 0.9831 ± 0.0040, chênh nhỏ hơn độ lệch chuẩn. Vector cạnh 512 chiều thì hợp KNN hơn LogReg.

### 5.4 Nguyễn Anh Khoa

**K1. LeNet của bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu? Vì sao ảnh 128?**
Màu là đặc trưng mạnh của bài toán. LeNet của nhóm nhận ảnh màu, lớp ra 4 lớp (`src/models/cnn/models.py:21` (`def a_lenet`)). Kích thước ảnh dò ở L11 trong 32, 64, 128 (`src/experiments/chung/grid.py:369` (`CNN_RUNS`)). Biến thể chốt `a_lenet_s128_sgd1e-3_b16` có ảnh 128, chọn qua L11 và L13 (`src/params.py:63` (`CNN_FINAL`)). Nói thật: chưa có thực nghiệm huấn luyện trên ảnh xám.

**K2. Lớp tích chập thứ hai có bao nhiêu tham số? (N1)**
Công thức (F × F × C + 1) × K: (5×5×6+1)×16 = 2416, khớp `model.summary()` (PL 76). Lớp ở `src/models/cnn/models.py:28` (`layers.Conv2D(16, 5, activation="relu", name="conv2")`). Số này không đổi theo cỡ ảnh. Tổng ở ảnh vào 128: `a_lenet` 1628216 tham số.

**K3. Learning rate, lô và bộ tối ưu chọn thế nào? Có bao nhiêu seed?**
Lưới L11 (lr, cỡ ảnh) và L13 (bộ tối ưu, lô) cho `a_lenet`; L12 và L14 cho `a_vgg16` (`src/params.py:91` (`OPT_GRID`), `src/params.py:92` (`BATCH_GRID`), `src/params.py:86` (`SCRATCH_LRS`)). Mỗi ô chạy 3 seed ((42, 43, 44)), chọn ô có trung bình macro-F1 val cao nhất (`src/experiments/chung/grid.py:425` (`def pick_cell`)). Code lưới: `src/experiments/khoa/grid_cnn.py:106` (`def l13`). Bộ tối ưu: Adam và SGD, lô 16, 32, 64.

**K4. Momentum 0.9 của SGD là gì? Có dò không? (ngoài bài giảng)**
Momentum là phép cộng dồn gradient của các bước trước để vượt các bước nhiễu; nguồn Polyak (1964). 0.9 là giá trị mặc định phổ biến, nhóm đặt cố định cho SGD, không dò (`src/models/cnn/train.py:143` (`return keras.optimizers.SGD(lr, momentum=0.9)`)). Adam thuộc bài giảng. SGD được dò ba mức lr ở L13 (PL 105), như Adam đã dò lr ở L11.

**K5. Vì sao lưới SGD không có lr 1e-1?**
Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số này nằm ngoài `results/`, nên nhóm chỉ nói định tính và không dẫn số. Loss không thành NaN; mô hình chỉ không học được. Lưới dò SGD ba mức lr như Adam (`src/params.py:91` (`OPT_GRID`) nhân lr của ô chốt với 10, 1, 0.1).

**K6. L13 chọn SGD lô 16 theo val, nhưng test thấp hơn Adam lô 32. Vậy chọn có đúng không?**
Theo quy tắc thì đúng; theo test thì không "cải thiện". Ô chọn `a_lenet_s128_sgd1e-3_b16`: val 0.9689 ± 0.0027, test 3 seed 0.9583 ± 0.0005. Ô Adam lô 32 (`a_lenet_s128`, L11): val 0.9633 ± 0.0035, test 3 seed 0.9712 ± 0.0064. Val hơn một chút, test lại thấp hơn. Đây là ví dụ thật của "chọn theo val không bảo đảm test": val chỉ 371 ảnh, chênh nằm trong cỡ độ lệch chuẩn. Nhóm giữ ô chọn theo quy tắc trung bình 3 seed trên val, vì test không dùng để chọn, và nói thẳng điều này (PL 105, PL 103).

**K7. SGD lr 1e-2 trên VGG16 thì sao? Ô chọn ở L14 có hơn ô gốc không?**
SGD lr 1e-2 ở L14 không học được: val trung bình 0.0983 ± 0.0323 (lô 16), 0.1465 ± 0.0030 (lô 32), gần đoán một lớp. Loss NaN chỉ xuất hiện ở lô 16. "Đặc trưng VGG chưa chuẩn hóa nên bước lớn" chỉ là giả thuyết, chưa thí nghiệm. Ô chọn `a_vgg16_lr1e-3_adam1e-3_b16` có val 0.9910 ± 0.0016 so với ô gốc `a_vgg16_lr1e-3` 0.9899 ± 0.0024: hơn nhỏ hơn độ lệch chuẩn, coi như ngang (PL 106).

**K8. Quy tắc chọn CNN có ghi trước khi chạy không?**
Không. Quy tắc chọn CNN (trung bình macro-F1 val 3 seed cao nhất, `src/experiments/chung/grid.py:425` (`def pick_cell`)) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi rõ. Lưới bộ tối ưu L13 và L14 đặt sau khi xem thử nghiệm sơ bộ. Quy tắc này đơn giản nhưng không bảo đảm test tốt hơn (câu K6). Test không dùng để chọn.

**K9. VGG16 cần ảnh ở thang nào? Đóng băng nghĩa là gì trong code? Đầu phân lớp gồm gì?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh (`src/params.py:58` (`IMAGENET_MEAN_RGB`)), không chia 255. Trọng số gốc học trên ảnh BGR nên nhóm đảo trục kênh của kernel đầu (`src/models/cnn/models.py:44` (`w[0] = w[0][:, :, ::-1, :]`)) để đưa thẳng ảnh RGB vào. Đóng băng là `trainable = False`: trọng số thân không cập nhật (`src/models/cnn/models.py:49` (`m.trainable = False`)). Đầu phân lớp: Flatten → Dense(1024) → Dense(256) → Softmax(4) (`src/models/cnn/models.py:53` (`def a_vgg16_head`)): 25954564 tham số được học trên tổng 40669252 (PL 76).

**K10. `a_vgg16` 0.9933 trên test có lạc quan không?**
Có hơi. Bảng final dùng seed 42, là seed cao nhất. Qua 3 seed, test của `a_vgg16` là 0.9879 ± 0.0038; seed 42 cho 0.9933. Báo cáo nên nói cả hai. Cột "lúc chọn" trong bảng final lấy trung bình 3 seed của val (PL 106). Code chọn run: `src/models/cnn/runs.py:36` (`def final_run`).

**K11. Hai CNN dựa vào quả chuối hay nền? (S2CNN)**
Chấm trên tập val 371 ảnh (không phải test); mô hình học trên ảnh đầy đủ, đoán trên ảnh chỉ còn vùng chuối hoặc chỉ còn vùng nền. `a_vgg16` chỉ nhìn nền vẫn đạt 0.8681 (chỉ vùng chuối 0.9254): dựa nhiều vào nền. `a_lenet` chỉ nền chỉ đạt 0.2043. Ảnh chỉ nền xóa quả bằng inpainting Telea [11] (`src/experiments/khoa/segment_cnn.py:43` (`bg.append(cv2.inpaint(im, md, 7, cv2.INPAINT_TELEA))`)), nên điểm thấp của `a_lenet` có thể do ảnh lệch phân bố. Giả thuyết đó chưa kiểm; nhóm chưa giải thích được (trang 57). Đừng so điểm val với điểm test như cùng một tập.

**K12. Grad-CAM tính thế nào? Grad-CAM của `a_lenet` sáng ở nền, vậy mạng nhìn vào nền à? (ngoài bài giảng)**
Grad-CAM (Selvaraju et al., 2017): lấy bản đồ đặc trưng A của lớp tích chập cuối, gradient của điểm lớp (trước softmax) theo A, trung bình gradient theo không gian làm trọng số mỗi kênh, cộng có trọng số rồi lấy phần dương (`app/core.py:85` (`gradcam`), trọng số ở `app/core.py:111` (`w = tf.reduce_mean(g, axis=(1, 2))`)). Nó cho biết vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Nó không nói "mạng nhìn vào đâu để quyết định". Với `a_lenet`, ở 3 trong 4 ảnh ví dụ của demo (Bangla, Sabri, Sagor) vùng sáng nằm chủ yếu ở nền, quả gần như không sáng; ảnh Champa thì sáng ở quả. Điều này mâu thuẫn bề ngoài với S2CNN; nhóm chưa giải thích được. Grad-CAM dùng ở demo và 1 slide.

**K13. Embedding của CNN có tốt hơn đặc trưng thủ công không? (N7, L9)**
Không hơn rõ. Embedding chưa học trên chuối kém đặc trưng thủ công; sau khi học trên chuối thì ngang đặc trưng ghép tốt nhất với KNN, vẫn kém với LogReg. N7 (chấm val, Hist HSV chứ không phải CCV): embedding `a_vgg16` lớp Dense(256) + KNN 0.990; embedding VGG16 ImageNet chưa học trên chuối + KNN 0.932, kém Hist HSV 0.982 (PL 81). L9 (`src/params.py:93` (`EMBEDDINGS`)): embedding VGG16 + LogReg C=1 đạt CV 0.9928 ± 0.0012, thấp hơn `trad_fusion` 0.9964 ± 0.0031, nên giữ (PL 99).

**K14. CNN có bền hơn đặc trưng thủ công không? (N8)**
Chỉ một phần (N8, chấm val). Nhiễu σ=10: `a_lenet` 0.967, `a_vgg16` 0.975, HOG 0.461. Che 25%: `a_vgg16` 0.862, `a_lenet` 0.407. Xáo trộn 4×4: `a_vgg16` 0.128, vì lớp Flatten giữ vị trí (PL 83). Trên bộ kiểm tra khó của nhánh G (chấm test): điểm bền `a_vgg16` 0.8971, `a_lenet` 0.7961.

**K15. Dừng sớm làm thế nào? (ngoài bài giảng)**
Sau mỗi epoch tính macro-F1 trên val, lưu trọng số tốt nhất. Dừng khi macro-F1 không tăng sau `patience` epoch, rồi nạp lại trọng số tốt nhất (`src/models/cnn/train.py:89` (`class F1Checkpoint`); mặc định `src/params.py:54` (`CNN_TRAIN`)). Cột "Epoch chọn / tổng" trong bảng L11-L14 cho thấy epoch được chọn. Vòng huấn luyện: `src/models/cnn/train.py:149` (`def fit_loop`).

**K16. Transfer learning giúp được bao nhiêu khi ít dữ liệu? (N2)**
Với 25% train: `a_vgg16` 0.970, `a_lenet` 0.923. Từ 25% lên 100%, `a_lenet` tăng +0.045, `a_vgg16` tăng +0.017 (PL 79). N2 dùng cấu hình cơ sở (`a_lenet` 64×64 Adam; `a_vgg16` lr 1e-4), không phải cấu hình chốt.

### 5.5 Về cách làm việc của nhóm

Các câu này nhóm tự chuẩn bị theo đúng thực tế, vì có thể bị yêu cầu mở lên cho xem:

- Nhóm trao đổi qua kênh nào, họp ở đâu, bao lâu một lần?
- Ai làm phần nào? Ai ghép code? (bảng chủ sở hữu ở `results/OWNERS.md`, lệnh chạy từng phần ở README; phân công: Thái Duy màu, cạnh, KNN, phân đoạn; Quốc Duy HOG, LogReg, ghép, đánh giá và chọn mô hình; Khoa CNN)
- Phần nào nhóm tự viết, phần nào tham khảo, tham khảo từ đâu? (mục 7 của báo cáo)
- Mã nguồn tổ chức thế nào? (README: `src/core`, `src/features`, `src/models`, `src/experiments/<người>`, `src/reporting`; tham số ở `src/params.py`)
- Không nói "mỗi người chạy một máy": CNN huấn luyện trên WSL2 với GPU, đánh giá cuối trên Windows CPU (câu C12).

## 6. Những điểm cần nhớ khi báo cáo

- Thứ tự: lý do, phát biểu bài toán, phương pháp, rồi mới tới dataset, độ đo, kết quả. Không nói dataset ngay sau phát biểu bài toán.
- Phương pháp đã học: chỉ nói ngắn nó là gì và nhóm dùng thế nào, khác bài giảng ở đâu (nói lại bài giảng bị trừ điểm). Phương pháp ngoài bài giảng (Grad-CAM, bootstrap KTC, Hellinger, K-D Tree và Ball Tree, dừng sớm, momentum 0.9 của SGD, hậu xử lý mask, mask theo mô hình nền bậc hai chỉ để tạo ảnh kiểm thử, inpainting Telea, điểm bền): nói nó là gì, vì sao dùng, chỉ vào tài liệu gốc trên slide. Otsu thuộc bài giảng.
- Độ đo đã học không giải thích lại; thứ nhóm tự thêm (khoảng tin cậy bootstrap, quy ước "chưa đủ cơ sở phân biệt", điểm bền của bộ kiểm tra khó) thì phải nói được cách tính (câu C7 và đoạn "điểm bền" ngay sau nó).
- Mỗi lựa chọn đều chỉ được vào bảng thực nghiệm trên slide hoặc phụ lục. Khi so sánh, đọc số 4 chữ số thập phân.
- Thầy hỏi tham số ở đâu thì mở `src/params.py` hoặc đúng dòng code ghi trong mục 5; mỗi người tự mở thử trước buổi báo cáo.
- Đã trả lời đúng thì không rút lại khi bị hỏi vặn; chỉ đổi khi có số liệu mới. Chưa có thực nghiệm thì nói thật là chưa có.
- Câu hỏi có thể đến từ cả thầy lẫn sinh viên khác; trả lời các bạn cũng bằng số như với thầy. Khi nhóm khác báo cáo thì nên đặt câu hỏi.
- Khai báo dùng AI đúng như mục 7 của báo cáo; không nói khác báo cáo.
- Nộp bài: `report/report.pdf` và link GitHub của mã nguồn.
