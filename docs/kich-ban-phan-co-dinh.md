## 3. Kịch bản demo (80 giây, trang {{trang:chung-demo}})

Lời nói của demo nằm ở trang {{trang:chung-demo}} phía trên; chữ trong ngoặc vuông là thao tác. Mục này ghi phần chuẩn bị và cách xử lý khi được yêu cầu chạy ảnh khác.

Demo có hai mô hình: LeNet (đúng cấu hình đã chốt, ảnh vào 128 × 128) và mô hình ghép. VGG16 không có trong demo vì file nặng.

Chuẩn bị trước buổi báo cáo:

- Chạy `python app/app.py`, mở trình duyệt ở http://127.0.0.1:7860. Lần dự đoán đầu của mỗi mô hình mất vài giây để nạp, nên bấm thử một lần trước khi lên trình bày.
- Ở tab 6, chọn LeNet, bấm **Tính metric** một lần cho tập test để lần bấm trên lớp ra ngay.
- Chỉ dùng các ảnh ví dụ có sẵn trong demo; nhóm đã chạy thử và biết kết quả.
- Ảnh ví dụ Sagor Kola bị LeNet đoán thành Bangla Kola (một trong các ảnh sai ở trang {{trang:k-lenet-errors}}). Kịch bản không dùng ảnh này. Nếu được yêu cầu chạy thì nói trước là mô hình sai ảnh này.

| Bước | Thao tác | Ý chính khi nói |
|---|---|---|
| 1 | Tab **1. Dự đoán**: ảnh ví dụ Sabri Kola, bấm **Dự đoán** | tên giống và xác suất của bốn lớp |
| 2 | Tab **2. So sánh mô hình**: ảnh ví dụ Champa Kola, bấm **Chạy tất cả mô hình** | LeNet và mô hình ghép cùng trả về Champa Kola |
| 3 | Tab **6. Đánh giá theo metric**: chọn LeNet, bấm **Tính metric** | chấm lại cả tập test, macro-F1 {{v:kiem_tra_kho/a_lenet/metrics.json#macro_f1}}, khớp bảng ở trang {{trang:chung-compare}} |
| thêm | Tab **4. Thử độ bền**, mẫu "Nhiễu σ=10", mô hình LeNet (chỉ khi thầy hỏi về độ bền) | khi thêm nhiễu, LeNet còn {{v:kiem_tra_kho/a_lenet/metrics.json#stress#noise10#macro_f1}}, mô hình ghép chỉ còn {{v:kiem_tra_kho/trad_fusion/metrics.json#stress#noise10#macro_f1}} |
| thêm | Tab **3. Giải thích (Grad-CAM)** (chỉ khi thầy hỏi) | xem câu Q14 ở mục 5.3 |

**Khi thầy hoặc các bạn yêu cầu chạy một ảnh khác:**

1. Nói trước dự đoán của mình. Ảnh một quả chuối thuộc bốn giống, nền trơn: "Em nghĩ chương trình sẽ nhận đúng." Ảnh khác (giống khác, quả khác, cả nải, nền phức tạp): "Ảnh này nằm ngoài phạm vi bài toán. Chương trình vẫn chạy và trả về một trong bốn giống, vì đầu ra chỉ có bốn lớp."
2. Chạy ảnh. Chương trình không báo lỗi với ảnh nào.
3. Nếu bị hỏi kết quả với ảnh ngoài phạm vi là đúng hay sai: "Ảnh này không thuộc bốn giống nên không có nhãn đúng để so. Muốn chương trình trả lời 'không phải bốn giống này' thì phải thêm lớp thứ năm, phần đó nhóm em chưa làm."
4. Không nói ảnh ngoài phạm vi sẽ có xác suất thấp; xác suất vẫn có thể rất cao. Dòng nhắc "không chắc chắn" chỉ hiện khi xác suất cao nhất dưới ngưỡng {{code:app/core.py#LOW_CONF}}, đây là quy ước của demo.
5. Không tự chọn ảnh khó để chạy.

## 4. Nếu thầy cắt giờ

Bỏ qua các trang ý tưởng của phương pháp đã học ({{trang:td-color-idea}}, {{trang:td-edge-idea}}, {{trang:td-knn-idea}}, {{trang:td-segment-idea}}, {{trang:qd-hog-idea}}, {{trang:qd-linear-idea}}, {{trang:k-lenet-idea}}, {{trang:k-transfer-idea}}). Nếu vẫn thiếu giờ thì mỗi người mở trang kết quả của mình và nói đoạn dưới đây (60 đến 90 giây), rồi chuyển thẳng tới trang so sánh ({{trang:chung-compare}}), hạn chế ({{trang:chung-review}}) và kết luận ({{trang:chung-conclusion}}).

**Nguyễn Thái Duy** (mở trang {{trang:td-background}}):

> Phần của em là đặc trưng màu, đặc trưng cạnh, KNN và tách nền. Các phương pháp này thầy đã dạy nên em chỉ nói chỗ nhóm em làm khác. Với màu, bài giảng chia CCV thành 64 màu, nhóm em dò lại trên dev thì chia 512 màu tốt hơn, và cao hơn cả histogram HSV. Mô hình màu này chỉ sai {{v:final/trad_color/metrics.json#n_errors}} ảnh test. Với cạnh, nhóm em so cả bốn toán tử, Roberts cao nhất nhưng chỉ hơn Sobel rất ít. Với KNN, bài giảng gợi ý k bằng số lớp cộng một, nhóm em thử thì k bằng 1 tốt hơn. Mô hình cạnh sai {{v:final/trad_edge/metrics.json#n_errors}} ảnh test, phần lớn là quả Sagor, vì vector cạnh không biết màu và đổi theo hướng đặt quả. Cuối cùng, em tách quả khỏi nền để xem mô hình dựa vào đâu. Bài giảng chạy Otsu trên ảnh xám, nhưng vỏ chuối vàng sáng gần bằng nền nên bị cắt mất một phần. Nhóm em chạy Otsu trên khoảng cách màu tới nền thì mask gần đủ quả. Chỉ cho xem bốn góc ảnh, gần như không có quả, HOG vẫn đạt macro-F1 {{v:thien_lech_nen/metrics.json#HOG của 4 góc ảnh (128×128) + LogReg C=0.1#macro_f1}}. Nghĩa là mỗi giống được chụp trên nền khá riêng, và em thấy đây là hạn chế lớn nhất của bộ dữ liệu.

**Hoàng Quốc Duy** (mở trang {{trang:qd-fusion-dev}}):

> Phần của em là HOG, Logistic Regression, ghép đặc trưng và cách chọn mô hình. HOG thì nhóm em tự cài, có đổi thử kích thước ảnh, cell và số hướng, nhưng không bộ nào hơn rõ nên giữ tham số bài giảng. Logistic Regression trong bài giảng có hai lớp, nhóm em có bốn giống nên dùng softmax. Phần nhóm em làm thêm nhiều nhất là ghép màu với HOG. HOG có hơn ba nghìn chiều, histogram màu chỉ có 64 chiều, nối thẳng thì HOG lấn át màu. Vì vậy nhóm em chuẩn hóa từng phần, chia cho căn bậc hai số chiều rồi mới nối, để hai phần góp ngang nhau. Nhóm em ghép thử ba mươi cặp, đặc trưng màu nào ghép thêm HOG cũng tốt lên. Mọi cấu hình truyền thống được chọn bằng năm fold trên dev theo macro-F1, vì dữ liệu lệch lớp nên accuracy có thể che mất một giống bị nhận kém. Test không dùng để chọn. Kết quả là HOG một mình sai {{v:final/trad_hog/metrics.json#n_errors}} ảnh test, ghép thêm màu thì không sai ảnh nào. Em không coi đó là hoàn hảo, vì tập test nhỏ và cùng bộ dữ liệu với ảnh train. Khi thêm nhiễu vào ảnh, macro-F1 của mô hình ghép chỉ còn {{v:kiem_tra_kho/trad_fusion/metrics.json#stress#noise10#macro_f1}}.

**Nguyễn Anh Khoa** (mở trang {{trang:k-test}}):

> Phần của em là hai mạng CNN. LeNet nhóm em giữ các lớp như bài giảng, nhưng nhận ảnh màu và học từ đầu. VGG16 thì giữ nguyên phần tích chập đã học trên ImageNet, chỉ huấn luyện phần phân lớp. Learning rate, bộ tối ưu và kích thước lô đều chọn bằng thực nghiệm trên val, không lấy sẵn, mỗi cấu hình chạy ba seed rồi lấy trung bình. Bài giảng dừng sớm theo loss, nhóm em dừng theo macro-F1 vì đó là độ đo dùng để chọn. Trên test, VGG16 sai {{v:final/a_vgg16/metrics.json#n_errors}} ảnh, LeNet sai {{v:final/a_lenet/metrics.json#n_errors}} ảnh, một nửa là quả Sagor, phần lớn là quả chín có mảng thâm. LeNet kém hơn vì phải học từ đầu với ít ảnh. Nhóm em có thử cho học ít ảnh đi, thì VGG16 với một phần tư số ảnh đã ngang LeNet học trên toàn bộ. Khi làm ảnh tối đi, thêm nhiễu, xoay hay che bớt thì VGG16 cũng là mô hình bền nhất trong các mô hình của nhóm. Có một điểm em nói thẳng: LeNet dùng Adam lại cao hơn trên test so với cấu hình nhóm em chọn. Nhóm em vẫn giữ cấu hình chọn trên val, vì test không dùng để chọn.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file) và chỗ trong code dạng `file:dòng`. Thầy bảo mở code thì mở đúng dòng đó; tham số nằm ở `src/params.py`. "PL k" là số trang phụ lục của bộ slide.

Khi trả lời: nói con số trước rồi chỉ vào bảng hoặc dòng code. Câu nào chưa có thực nghiệm thì nói là chưa có, không đoán. Đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: đầu vào là ảnh một quả chuối, đầu ra là một trong bốn giống kèm xác suất. Nhóm không tìm vị trí quả. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về một nhãn. Bốn nhãn: {{code:src/config.py#CLASS_NAMES}}.

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần, xem bảng dưới (bảng gốc: {{code:src/params.py#INPUT_SCALE}}). Trong hai CNN, chỉ LeNet chia 255, và việc chia nằm trong mô hình ({{code:src/models/cnn/models.py#layers.Rescaling(1 / 255.0, name="rescale")(inp)}}). VGG16 nhận 0-255 rồi trừ trung bình ImageNet, không chia 255 ({{code:src/models/cnn/models.py#layers.Normalization(mean=IMAGENET_MEAN_RGB}}).

{{BANG_THANG_GIA_TRI}}

**C3. Tham số đặt ở đâu? Seed bao nhiêu, vì sao 70/15/15, vì sao 5 fold?**
Tham số ở `src/params.py`. Seed {{p:SEED}} ({{code:src/params.py#SEED}}), tỉ lệ {{p:SPLIT}} ({{code:src/params.py#SPLIT}}), phân tầng theo lớp; lệnh chia ở {{code:src/experiments/chung/split_data.py#train_test_split(df, test_size=0.30}}. Train có {{v:kiem_tra_kho/a_lenet/metrics.json#n_train}} ảnh, val và test mỗi tập {{v:kiem_tra_kho/a_lenet/metrics.json#n_test}} ảnh: val đủ để chọn cấu hình CNN mà test vẫn đủ để chấm. {{p:N_FOLDS}} fold ({{code:src/params.py#N_FOLDS}}) cho thêm độ lệch chuẩn, để biết một chênh lệch có đáng kể hay không.

**C4. Cross-validation làm thế nào?**
Mô hình truyền thống: {{p:N_FOLDS}}-fold phân tầng trên dev (train + val), xáo trộn với seed cố định ({{code:src/core/cv.py#StratifiedKFold(n_splits, shuffle=True, random_state=seed)}}). Mỗi fold học lại cả bước z-score lẫn bộ phân lớp ({{code:src/models/traditional.py#return make_pipeline(*steps)}}), nên trung bình và độ lệch chuẩn chỉ tính trên phần train của fold đó. CNN học lâu nên không chạy cross-validation: học trên train, chọn trên val, mỗi cấu hình chạy 3 seed ({{code:src/params.py#CNN_SEEDS}}).

**C5. Có rò rỉ tập test không?**
Test không dùng để chọn cấu hình. Truyền thống chọn bằng 5-fold trên dev, CNN chọn theo trung bình macro-F1 val của 3 seed ({{code:src/experiments/chung/grid.py#def pick_cell}}) và dừng sớm cũng theo val ({{code:src/models/cnn/train.py#class F1Checkpoint}}). Bảng CNN có cột test của 3 seed, chỉ để báo cáo. Điều nhóm tự khai: mỗi quả được chụp nhiều mặt mà bộ dữ liệu không ghi ảnh nào cùng một quả, nên ảnh cùng quả có thể nằm ở cả train và test. Rò rỉ kiểu tăng cường trước khi chia thì nhóm đã đo và tránh ({{PL:ro_ri_du_lieu}}).

**C6. Vì sao dùng macro-F1 làm độ đo chính?**
Dữ liệu lệch lớp: Champa {{v:phien_ban_du_lieu/table_versions.md#Lớp=Champa Kola#Version 2}} ảnh, Bangla {{v:phien_ban_du_lieu/table_versions.md#Lớp=Bangla Kola#Version 2}} ảnh. Luôn đoán Champa thì accuracy vẫn được {{v:lech_lop/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#accuracy}}, còn macro-F1 chỉ {{v:lech_lop/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#macro_f1}}. Macro-F1 tính F1 từng lớp rồi lấy trung bình cộng ({{code:src/core/metrics.py#"macro_f1": float(f1_score(y_true, y_pred, average="macro"}}), nên lớp bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: {{PL:metric-example}}.

**C7. Đúng hết 371 ảnh test có đáng tin không? Có quá khớp không?**
Chỉ mô hình ghép đúng hết. Trên dev, chấm 5-fold thì nó đạt {{v:select_traditional/selected.json#trad_fusion#cv_macro_f1}}, tức là vẫn có ảnh sai (trang {{trang:qd-fusion-errors}}). Test chỉ có 371 ảnh, chụp cùng điều kiện với ảnh train, nên không kết luận được là mô hình hoàn hảo. Khi thêm nhiễu, macro-F1 của nó còn {{v:kiem_tra_kho/trad_fusion/metrics.json#stress#noise10#macro_f1}} (trang {{trang:chung-robust}}).

**C8. Phần của nhóm khác tài liệu tham khảo ở đâu?**
Bài báo dùng cùng bộ dữ liệu chia fold trên bản đã tăng cường; nhóm chia trên ảnh gốc trước, và đo được mức điểm ảo do rò rỉ. Nhóm kiểm tra thêm hai việc bài báo không làm: mô hình nhìn quả hay nhìn nền, và độ bền khi ảnh bị biến đổi. Bảng so sánh ở {{PL:chung-vs-paper}}. Không so trực tiếp điểm số vì hai bên chia dữ liệu khác nhau.

**C9. Độ bền đo thế nào?**
Lấy ảnh test, biến đổi rồi chấm lại, không huấn luyện lại. Năm phép: nhân kênh V với 0.6 và 1.4, nhiễu Gauss σ = 10, xoay 30 độ, che 25% ảnh ({{code:src/core/stress.py#STRESS = }}). Đủ 6 mô hình ở {{PL:kiem_tra_kho}}, ảnh ví dụ ở {{PL:kiem_tra_kho-examples}}. Đây là biến đổi bằng máy, không thay được ảnh chụp thật ở chỗ khác.

**C10. Nhóm dùng AI vào việc gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang {{trang:chung-refs}}): dùng Claude Code và Codex CLI. AI đề xuất kế hoạch thí nghiệm, dàn ý slide, câu hỏi dự trù; hỗ trợ viết code, chạy thí nghiệm, soạn nháp báo cáo và slide, rà soát chéo. Nhóm xem và duyệt trước khi dùng; số liệu do code của nhóm chạy ra, lưu trong `results/`. Mỗi người phải giải thích được code phần mình khi được chỉ vào.

**C11. Dataset nhóm tự chụp hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự trên Mendeley Data, giấy phép CC BY 4.0, {{v:phien_ban_du_lieu/table_versions.md#Lớp=Tổng#Version 2}} ảnh gốc. Nhóm chỉ chia lại thành train, val, test; danh sách ảnh ở `data/splits/`. Có thử thêm ảnh của Version 1, kết quả không tốt hơn ({{PL:phien_ban_du_lieu}}).

**C12. Chạy trên máy nào? Chạy lại trên máy khác có ra cùng số không?**
CNN huấn luyện trên WSL2 với GPU RTX 4060; đánh giá cuối chạy trên Windows bằng CPU, cùng phiên bản thư viện. Hai cấu hình màu quyết định việc đổi sang CCV đã tính trên cả hai máy và ra cùng số. Riêng vector cạnh với Logistic Regression lệch giữa các lần chạy ở chữ số thập phân thứ ba.

**C13. Vì sao không dùng mô hình mạnh hơn?**
Nhóm giữ trong phạm vi môn học: KNN, Logistic Regression, LeNet, VGG16 đóng băng. Lý do là phạm vi, không phải vì đã so và thấy phương pháp khác kém; nhóm không có số của phương pháp khác nên không kết luận.

### 5.2 Nguyễn Thái Duy

**T1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
8 bin là mức của bài giảng ({{code:src/params.py#HSV_BINS}}). Nhóm dò thêm 4 và 16 bin ({{code:src/params.py#COLOR_BINS_GRID}}). 16 bin đạt {{v:luoi_so_bin/table_rule.md#Mô hình=trad_color#CV mới}} so với {{v:luoi_so_bin/table_rule.md#Mô hình=trad_color#CV đã chốt}} của 8 bin: hơn chưa tới một độ lệch chuẩn mà số chiều gấp 8 lần, nên giữ 8 ({{PL:td-color-bins}}).

**T2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
Ảnh 8 bit thì H chạy 0-179 (độ chia đôi), S và V 0-255 ({{code:src/features/color.py#[0, 180, 0, 256, 0, 256]}}). V là độ sáng nên bỏ đi thì ít phụ thuộc ánh sáng. Nhân V với 0.6, Logistic Regression trên histogram HSV còn {{v:mau_do_sang/metrics.json#hsv_hist+logreg#variants#v0.6#macro_f1}}, trên histogram H-S vẫn {{v:mau_do_sang/metrics.json#hs_hist+logreg#variants#v0.6#macro_f1}} ({{PL:mau_do_sang}}). Code: {{code:src/features/color.py#def hs_hist}}.

**T3. Histogram có chuẩn hóa không? Moment màu và màu chủ đạo là gì?**
Mỗi histogram chia cho tổng nên tổng bằng 1 ({{code:src/features/color.py#h / max(h.sum(), 1e-9)}}); trước bộ phân lớp còn z-score ({{code:src/models/traditional.py#[StandardScaler()]}}). Moment màu gồm trung bình, độ lệch chuẩn và moment bậc ba của từng kênh, 9 chiều ({{code:src/features/color.py#def color_moments}}). Màu chủ đạo là tâm cụm k-means với k = {{p:DOMINANT_K}} trên ảnh thu nhỏ {{p:DOMINANT_SIZE}} × {{p:DOMINANT_SIZE}}, khởi tạo k-means++ ({{code:src/features/color.py#cv2.KMEANS_PP_CENTERS}}). So các đặc trưng màu: {{PL:mau_so_sanh}}.

**T4. CCV khác histogram ở đâu? Đổi từ histogram HSV sang CCV có đáng tin không?**
CCV tách mỗi màu thành phần nằm trong vùng liền đủ lớn và phần rời rạc ({{code:src/features/color.py#coherent = sizes[lab] >= tau}}), nên biết màu có tụ thành mảng hay không; histogram thì không. Nhóm dò số mức màu và ngưỡng ({{code:src/params.py#CCV_GRID}}). Cấu hình tốt nhất đạt {{v:luoi_ccv/table_rule.md#Mô hình=trad_color#CV mới}}, histogram HSV đạt {{v:luoi_ccv/table_rule.md#Mô hình=trad_color#CV đã chốt}}, chênh {{v:luoi_ccv/table_rule.md#Mô hình=trad_color#Chênh (mới - đã chốt)}}. Nói thẳng là chênh này chỉ vừa vượt một độ lệch chuẩn, nên quyết định sát ngưỡng ({{PL:td-color-rule}}; bảng dò: {{PL:td-color-ccv}}).

**T5. Mặt nạ Roberts, Prewitt, Sobel khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 lấy hiệu theo đường chéo. Prewitt và Sobel 3 × 3, Sobel có trọng số 2 ở giữa nên làm trơn hơn. Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở {{code:src/features/edge.py#KERNELS}}; độ lớn gradient ở {{code:src/features/edge.py#return np.sqrt(gx * gx + gy * gy)}}.

**T6. Vector cạnh 512 chiều gồm những gì? Vì sao chọn Roberts dù nó nhạy nhiễu?**
Tổng độ lớn gradient theo {{p:IMG_SIZE}} hàng nối với {{p:IMG_SIZE}} cột ({{code:src/features/edge.py#return np.concatenate([mag.sum(1), mag.sum(0)])}}). Chọn theo điểm dev với KNN: Roberts {{v:luoi_chinh/table_single.md#Đặc trưng=Cạnh Roberts#KNN}}, Prewitt {{v:luoi_chinh/table_single.md#Đặc trưng=Cạnh Prewitt#KNN}}, Sobel {{v:luoi_chinh/table_single.md#Đặc trưng=Cạnh Sobel#KNN}}, Laplacian {{v:luoi_chinh/table_single.md#Đặc trưng=Cạnh Laplacian#KNN}}. Chênh giữa Roberts, Prewitt và Sobel nhỏ hơn độ lệch chuẩn. Khi thêm nhiễu thì Roberts kém bền hơn ({{PL:canh_nhieu}}); trên ảnh test có nhiễu σ = 10, mô hình cạnh còn {{v:kiem_tra_kho/trad_edge/metrics.json#stress#noise10#macro_f1}}. Ảnh thật nhiều nhiễu thì nên dùng Prewitt hoặc Sobel.

**T7. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh trắng đen và thêm hai ngưỡng phải chọn. Vector của nhóm cộng độ lớn gradient theo hàng và cột nên dùng thẳng gradient ({{code:src/features/edge.py#def gradient_magnitude}}). Nhóm chưa thử Canny.

**T8. Vì sao KNN dùng k = 1? k nhỏ có nhạy nhiễu không?**
k chọn bằng thực nghiệm trên dev trong các mức {{p:KNN_K}} ({{code:src/params.py#KNN_K}}). k = 1 cao nhất ở cả ba đặc trưng đã thử; ví dụ HOG đạt {{v:knn_chon_k/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#k=1}} so với {{v:knn_chon_k/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#k = số lớp + 1 = 5}} khi k = 5 ({{PL:td-knn-k}}). Lưu ý: mỗi quả chụp nhiều mặt, nên láng giềng gần nhất có khi là ảnh khác của chính quả đó; với quả hoàn toàn mới, k tốt nhất có thể khác.

**T9. Vì sao Manhattan? Hellinger là gì? KNN có cần chuẩn hóa không?**
Cần, vì các chiều khác thang. Lưới thử 4 cách ({{code:src/params.py#KNN_SCALINGS}}). Với cạnh Roberts cùng z-score, Manhattan đạt {{v:luoi_chinh/table_knn_scale.md#Đặc trưng=Cạnh Roberts#z-score, Manhattan}}, Euclidean {{v:luoi_chinh/table_knn_scale.md#Đặc trưng=Cạnh Roberts#z-score, Euclidean}}. Hellinger lấy căn bậc hai của histogram đã chia tổng rồi tính Euclidean ({{code:src/models/traditional.py#def _sqrt_l1}}); bài giảng có nhắc, chỉ dùng cho đặc trưng không âm. Với histogram HSV thì Hellinger tốt nhất trong bốn cách ({{PL:td-knn-metric}}).

**T10. KNN có huấn luyện không? K-D Tree, Ball Tree có cho kết quả khác không?**
Không học tham số, chỉ lưu đặc trưng ảnh train rồi tính khoảng cách lúc dự đoán. K-D Tree và Ball Tree (đã học) cho cùng láng giềng với cách so với mọi ảnh, chỉ khác tốc độ. HOG có 3780 chiều nên cây gần như không loại được nhánh nào: đoán 420 ảnh mất {{v:knn_tim_lang_gieng/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#kd_tree: dự đoán 420 ảnh (ms)}} ms so với {{v:knn_tim_lang_gieng/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#brute: dự đoán 420 ảnh (ms)}} ms ({{PL:td-knn-search}}; {{code:src/experiments/thaiduy/knn.py#KNeighborsClassifier(5, algorithm=alg, n_jobs=1).fit(X[tr], y[tr])}}).

**T11. Otsu chọn ngưỡng thế nào? Đánh giá mask bằng gì khi không có mask chuẩn?**
Otsu thử mọi ngưỡng và lấy ngưỡng làm phương sai giữa hai nhóm điểm ảnh lớn nhất. Nhóm chạy Otsu trên khoảng cách màu Lab tới màu nền, màu nền lấy ở viền ảnh rộng {{p:SEGMENT#border_ring}} điểm ảnh ({{code:src/core/segmentation.py#def otsu_color_distance}}). Không có mask chuẩn nên nhóm đếm số mảnh rời và tỉ lệ lỗ. Số mảnh rời trung bình: Otsu trên ảnh xám {{v:tach_nen/table.md#Phương pháp=Otsu (ảnh xám)#Số mảnh rời (trung bình)}}, Otsu trên khoảng cách màu {{v:tach_nen/table.md#Phương pháp=Otsu trên khoảng cách màu tới nền#Số mảnh rời (trung bình)}} ({{PL:td-segment-full}}).

**T12. Hậu xử lý mask gồm gì? Mask có sai không?**
Phép đóng lấp khe nhỏ, phép mở bỏ chấm vụn, giữ vùng liền lớn nhất rồi lấp lỗ ({{code:src/core/segmentation.py#def clean}}). Mask vẫn có thể dính một phần bóng đổ cạnh quả; nhóm chỉ xem bằng mắt, không có mask chuẩn để đo.

**T13. Mô hình nhìn quả hay nhìn nền, thử thế nào?**
Giữ cấu hình, đổi vùng ảnh dùng để học và dự đoán. HOG: toàn ảnh {{v:thien_lech_nen/metrics.json#HOG 64×128 + LogReg C=0.1|Toàn ảnh#macro_f1}}, chỉ vùng chuối {{v:thien_lech_nen/metrics.json#HOG 64×128 + LogReg C=0.1|Chỉ vùng chuối#macro_f1}}, chỉ bốn góc ảnh 64 × 64 {{v:thien_lech_nen/metrics.json#HOG của 4 góc ảnh (128×128) + LogReg C=0.1#macro_f1}}. Góc ảnh trung bình chỉ {{v:thien_lech_nen/metrics.json#_corner_foreground_fraction|%.1f}}% điểm ảnh có thể dính quả. Vậy nền cũng cho biết giống ({{PL:thien_lech_nen}}). Code: {{code:src/experiments/thaiduy/segment.py#def thien_lech_nen}}.

**T14. Vậy sao không tách nền trước rồi mới phân loại?**
Có thử: tô phẳng nền, cắt theo khung bao quanh quả, và cả hai ({{code:src/params.py#VUNG_ANH_LEVELS}}), mỗi kiểu chọn lại đặc trưng và bộ phân lớp. Tốt nhất với nền phẳng là {{v:luoi_vung_anh/table.md#Vùng ảnh=Nền phẳng#Macro-F1 5-fold CV}}, dùng cả ảnh là {{v:luoi_vung_anh/table.md#Vùng ảnh=Toàn ảnh#Macro-F1 5-fold CV}}, nên theo điểm dev nhóm giữ cả ảnh ({{PL:luoi_vung_anh}}). Điểm cao này có phần nhờ nền, nhóm ghi là hạn chế.

### 5.3 Hoàng Quốc Duy

**Q1. HOG: vì sao 64 × 128, cell 8, 9 hướng? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc ({{code:src/params.py#HOG}}). 64 × 128 với cell 8 có 8 × 16 cell; block 2 × 2 cell trượt một cell cho 7 × 15 block; mỗi block 4 cell × 9 hướng = 36 số; 7 × 15 × 36 = 3780 ({{code:src/features/hog.py#def hog_dim}}). Nhóm có dò cả ba tham số ({{code:src/params.py#HOG_GRID}}): bộ tốt nhất đạt {{v:luoi_hog/table_rule.md#Mô hình=trad_hog#CV mới}} so với {{v:luoi_hog/table_rule.md#Mô hình=trad_hog#CV đã chốt}}, hơn chưa tới một độ lệch chuẩn nên giữ ({{PL:luoi_hog}}).

**Q2. Hướng gradient có dấu hay không dấu? HOG tự cài có khớp thư viện không?**
Không dấu, 0 đến 180 độ ({{code:src/features/hog.py#% 180.0}}). Mỗi điểm ảnh chia độ lớn gradient cho hai hướng gần nhất như bài giảng ({{code:src/features/hog.py#if soft:}}). Khi tắt bước chia phiếu, bản tự cài trùng với hàm hog của scikit-image, lệch cỡ 10⁻⁷ trên 20 ảnh; chạy `python -m src.features.hog` để xem ({{code:src/features/hog.py#from skimage.feature import hog as sk_hog}}).

**Q3. Chuẩn hóa block của HOG để làm gì?**
Để khử thay đổi độ sáng kiểu nhân đều ({{code:src/features/hog.py#v = v / np.sqrt((v ** 2).sum(-1, keepdims=True) + eps ** 2)}}). Làm ảnh tối đi (V × 0.6), có chuẩn hóa thì macro-F1 giảm {{v:hog_do_sang/metrics.json#HOG, chuẩn hóa block L2+logreg#variants#v0.6#drop_macro_f1}}, bỏ chuẩn hóa giảm {{v:hog_do_sang/metrics.json#HOG, không chuẩn hóa block+logreg#variants#v0.6#drop_macro_f1}} ({{PL:hog_do_sang}}). Tăng sáng mạnh thì nhiều điểm ảnh chạm 255, mất cạnh, chuẩn hóa không cứu được.

**Q4. C trong Logistic Regression là gì? Vì sao HOG dùng C = 0.1 còn ghép dùng C = 100?**
C là nghịch đảo của mức phạt trọng số: C lớn thì phạt nhẹ. Các mức thử: {{p:LOGREG_C}} ({{code:src/params.py#LOGREG_C}}), mỗi bộ đặc trưng chọn C riêng. Mô hình ghép cần C lớn vì mỗi phần đã bị chia cho √d, giá trị nhỏ đi nên phải bớt phạt ({{PL:luoi_chinh-fusion-by-c}}). Code: {{code:src/models/traditional.py#def make_clf}}.

**Q5. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nhóm đã thử thêm {{p:LOGREG_C_EXT}} ({{code:src/params.py#LOGREG_C_EXT}}). C = 100 đạt {{v:luoi_c_mo_rong/table_selected.md#C=100#Macro-F1 (5-fold CV)}}, C = 1000 đạt {{v:luoi_c_mo_rong/table_selected.md#C=1000#Macro-F1 (5-fold CV)}}, C = 10000 đạt {{v:luoi_c_mo_rong/table_selected.md#C=10000#Macro-F1 (5-fold CV)}}, nên giữ C = 100 ({{PL:luoi_c_mo_rong}}).

**Q6. Chuẩn hóa từng phần là gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó ({{code:src/models/traditional.py#np.full(d, 1.0 / np.sqrt(d))}}, lớp {{code:src/models/traditional.py#class BlockScaler}}). Sau z-score mỗi chiều có phương sai 1, nên phần d chiều góp khoảng d vào bình phương khoảng cách; chia √d thì phần nào cũng góp khoảng 1. Mỗi cách dùng tham số tốt nhất của nó, Logistic Regression trung bình đạt {{v:luoi_chinh/table_fusion_best.md#Bộ phân lớp=LogReg#Chuẩn hóa từng phần}} so với {{v:luoi_chinh/table_fusion_best.md#Bộ phân lớp=LogReg#z-score chung}} khi nối thẳng ({{PL:luoi_chinh-fusion-best}}).

**Q7. Vì sao ghép màu với HOG mà không ghép với vector cạnh? Ghép cả ba thì sao?**
Đặc trưng màu nào ghép thêm HOG cũng tốt lên, còn ghép vector cạnh thì chỉ một nửa tốt lên. Histogram H-S một mình đạt {{v:luoi_chinh/table_fusion_hog.md#Đặc trưng màu=Hist H-S#LogReg: màu riêng}}, ghép HOG lên {{v:luoi_chinh/table_fusion_hog.md#Đặc trưng màu=Hist H-S#LogReg: ghép, chuẩn hóa từng phần}} ({{PL:luoi_chinh-fusion-hog}}). Ghép cả ba tốt nhất đạt {{v:luoi_ghep_ba/table_rule.md#Mô hình=trad_fusion#CV mới}}, không hơn nên không thêm ({{PL:luoi_ghep_ba}}).

**Q8. Vì sao ghép histogram H-S mà không ghép CCV, khi mô hình màu dùng CCV?**
Đã thử: CCV ghép HOG đạt {{v:luoi_ccv/table_rule.md#Mô hình=trad_fusion#CV mới}}, histogram H-S ghép HOG đạt {{v:luoi_ccv/table_rule.md#Mô hình=trad_fusion#CV đã chốt}}, nên giữ H-S ({{PL:td-color-rule}}). H-S cũng ít chiều hơn và bỏ kênh V nên ít phụ thuộc độ sáng. Bước chốt cấu hình: {{code:src/experiments/quocduy/select.py#def main}}.

**Q9. Vì sao accuracy chưa đủ? Có số liệu không?**
HOG với KNN k = 31 có accuracy {{v:lech_lop/metrics.json#HOG 64×128 + KNN k=31#accuracy}} nhưng recall của Sagor chỉ {{v:lech_lop/metrics.json#HOG 64×128 + KNN k=31#recall#3}}: gần một nửa số ảnh Sagor bị đoán sai mà accuracy không cho thấy ({{PL:lech_lop}}; {{code:src/experiments/quocduy/imbalance.py#def lech_lop}}). Với sáu mô hình cuối thì accuracy và macro-F1 chênh rất ít.

**Q10. Sao không lấy cấu hình có điểm test cao nhất?**
Đã dùng test để chọn thì điểm test không còn cho biết mô hình làm tốt tới đâu trên ảnh mới, vì mình đã chọn đúng cấu hình may mắn trên tập đó. Nhóm chọn bằng 5-fold trên dev ({{code:src/core/cv.py#def cv_eval}}), rồi học lại trên train + val và chấm test ({{code:src/experiments/chung/final_eval.py#def main}}).

**Q11. Quy tắc "hơn quá một độ lệch chuẩn" đặt lúc nào?**
Trước khi chạy các lưới bổ sung của mô hình truyền thống (`docs/ke-hoach-thuc-nghiem.md` mục 14): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn giữa các fold ({{code:src/experiments/chung/grid.py#def keep_or_replace}}). Quy tắc chỉ dẫn tới một lần đổi, ở mô hình màu ({{PL:qd-rule}}). Đây là ngưỡng nhóm tự đặt, không phải kiểm định thống kê.

**Q12. Mô hình ghép không sai ảnh test nào, vậy ảnh trên trang phân tích lỗi lấy ở đâu?**
Trang {{trang:qd-fusion-errors}} dùng ảnh sai khi chấm 5-fold trên dev: mỗi ảnh được đoán bởi mô hình của fold không học ảnh đó ({{code:src/experiments/chung/error_figs.py#def fusion_oof}}). Đủ mọi ảnh sai: {{PL:errors-all-trad_fusion}}.

**Q13. Khi nào Logistic Regression thua KNN?**
Khi đặc trưng ít chiều. Moment màu 9 chiều: KNN {{v:logreg_so_knn/metrics.json#moments|knn#macro_f1}}, Logistic Regression {{v:logreg_so_knn/metrics.json#moments|logreg#macro_f1}}. HOG 3780 chiều: KNN {{v:logreg_so_knn/metrics.json#hog|knn#macro_f1}}, Logistic Regression {{v:logreg_so_knn/metrics.json#hog|logreg#macro_f1}} (k = 5, C = 1; {{PL:logreg_so_knn}}). Với vector cạnh 512 chiều thì KNN lại hợp hơn.

**Q14. Dự phòng: Grad-CAM (không có trên slide chính)**
Grad-CAM cho biết vùng nào của ảnh làm tăng điểm của lớp được dự đoán. Cách tính: lấy gradient của điểm lớp đó theo các bản đồ đặc trưng của lớp tích chập cuối, lấy trung bình gradient mỗi kênh làm trọng số, cộng các kênh có trọng số rồi qua ReLU thành bản đồ nhiệt (Selvaraju và cộng sự, 2017).
Mở ở đâu: demo, tab **3. Giải thích (Grad-CAM)**, chọn ảnh ví dụ, bấm **Tạo bản đồ nhiệt**; code {{code:app/core.py#gradcam}}, trọng số ở {{code:app/core.py#w = tf.reduce_mean(g, axis=(1, 2))}}; slide dự phòng {{PL:qd-gradcam}}. Chỉ chạy được với LeNet, vì mô hình ghép không có lớp tích chập.
Nếu thầy hỏi "sao vùng nóng nằm cả trên nền?": "Dạ đúng, ở nhiều ảnh vùng nóng nằm trên nền quanh quả. Bộ dữ liệu này mỗi giống được chụp trên nền khá riêng, nên mạng có thể đã dùng cả nền để đoán. Điều này khớp với thí nghiệm bốn góc ảnh ở trang {{trang:td-background}}: gần như không thấy quả mà HOG vẫn đoán đúng phần lớn. Một ảnh Grad-CAM thì chỉ là gợi ý, nhóm em kết luận dựa vào thí nghiệm kia."

### 5.4 Nguyễn Anh Khoa

**K1. LeNet của bài giảng nhận ảnh xám, sao nhóm dùng ảnh màu? Vì sao ảnh 128?**
Bốn giống khác nhau nhiều ở màu vỏ nên nhóm giữ màu; lớp ra đổi thành bốn lớp ({{code:src/models/cnn/models.py#def a_lenet}}). Cỡ ảnh thử 32, 64, 128 ({{code:src/experiments/chung/grid.py#CNN_RUNS}}), 128 có trung bình trên val cao nhất dù chỉ hơn rất ít ({{PL:luoi_lenet_anh_lr}}). Nhóm chưa thử huấn luyện trên ảnh xám.

**K2. Lớp tích chập thứ hai của LeNet có bao nhiêu tham số?**
(5 × 5 × 6 + 1) × 16 = {{v:cnn_so_tham_so/table.md#Công thức=(5×5×6+1)×16#Tính tay}}: mỗi bộ lọc 5 × 5 đi qua 6 kênh vào, thêm một bias, có 16 bộ lọc. Số này không đổi theo cỡ ảnh. Với ảnh 128, cả mạng có {{v:cnn_so_tham_so/table_totals.md#Mô hình=a_lenet#Tổng số tham số}} tham số, gần hết ở lớp Dense đầu ({{PL:k-capacity}}). Lớp này ở {{code:src/models/cnn/models.py#layers.Conv2D(16, 5, activation="relu", name="conv2")}}.

**K3. Learning rate, kích thước lô và bộ tối ưu chọn thế nào?**
LeNet: thử cỡ ảnh cùng learning rate trước, rồi bộ tối ưu cùng kích thước lô. VGG16: learning rate trước, rồi bộ tối ưu cùng lô. Các mức thử: {{code:src/params.py#OPT_GRID}}, {{code:src/params.py#BATCH_GRID}}, {{code:src/params.py#SCRATCH_LRS}}. Mỗi cấu hình chạy 3 seed, lấy cấu hình có trung bình macro-F1 trên val cao nhất ({{code:src/experiments/chung/grid.py#def pick_cell}}). Bảng đầy đủ: {{PL:luoi_lenet_toi_uu}}, {{PL:luoi_vgg16_toi_uu}}.

**K4. Momentum 0.9 của SGD là gì? Có dò không?**
Momentum cộng dồn gradient của các bước trước để bước cập nhật bớt dao động. 0.9 là giá trị thường dùng, nhóm đặt cố định, không dò ({{code:src/models/cnn/train.py#return keras.optimizers.SGD(lr, momentum=0.9)}}).

**K5. Sao không thử learning rate lớn hơn cho SGD?**
Có chạy thử SGD với learning rate 1e-1 trên LeNet, đa số lần chạy mạng đoán mọi ảnh vào một lớp, nên không đưa vào lưới. Lần chạy thử này không lưu trong `results/` nên nhóm chỉ kể lại, không dẫn số.

**K6. LeNet chọn SGD theo val nhưng trên test Adam cao hơn. Vậy chọn có đúng không?**
Đúng theo quy tắc, nhưng không giúp ích trên test. SGD lô 16: val {{v:luoi_lenet_toi_uu/table_a_lenet.md#Run=a_lenet_s128_sgd1e-3_b16#Macro-F1 val TB ± ĐLC (3 seed)}}, test {{v:luoi_lenet_toi_uu/table_a_lenet.md#Run=a_lenet_s128_sgd1e-3_b16#Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)}}. Adam lô 32: val {{v:luoi_lenet_anh_lr/table_a_lenet.md#Run=a_lenet_s128#Macro-F1 val TB ± ĐLC (3 seed)}}, test {{v:luoi_lenet_anh_lr/table_a_lenet.md#Run=a_lenet_s128#Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)}}. Val chỉ có 371 ảnh nên chọn theo val không bảo đảm test. Nhóm vẫn giữ, vì đổi theo test thì điểm test không còn khách quan (SGD: {{PL:luoi_lenet_toi_uu}}, Adam: {{PL:luoi_lenet_anh_lr}}).

**K7. SGD với learning rate 1e-2 trên VGG16 thì sao?**
Không học được: val chỉ {{v:luoi_vgg16_toi_uu/table_a_vgg16.md#Run=a_vgg16_lr1e-3_sgd1e-2_b16#Macro-F1 val TB ± ĐLC (3 seed)}}, tức là gần như đoán một lớp ({{PL:luoi_vgg16_toi_uu}}). Nhóm đoán do đặc trưng của VGG16 có giá trị lớn nên bước cập nhật quá mạnh, nhưng chưa kiểm tra.

**K8. Quy tắc chọn CNN có đặt trước khi chạy không?**
Không. Quy tắc "trung bình 3 seed trên val cao nhất" đặt sau khi đã xem kết quả lưới, nên có thể lạc quan hơn quy tắc đặt trước. Đây là hạn chế, báo cáo có ghi. Test không dùng để chọn.

**K9. VGG16 cần ảnh ở thang nào? Đóng băng nghĩa là gì trong code?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh ({{code:src/params.py#IMAGENET_MEAN_RGB}}), không chia 255. Đóng băng là đặt `trainable = False`, trọng số phần tích chập không cập nhật ({{code:src/models/cnn/models.py#m.trainable = False}}). Phần phân lớp gồm Flatten, Dense 1024, Dense 256, softmax 4 ({{code:src/models/cnn/models.py#def a_vgg16_head}}): học {{v:cnn_so_tham_so/table_totals.md#Mô hình=a_vgg16#Tham số được huấn luyện}} trên tổng {{v:cnn_so_tham_so/table_totals.md#Mô hình=a_vgg16#Tổng số tham số}} tham số.

**K10. Điểm test của VGG16 có lạc quan không?**
Hơi lạc quan. Bảng so sánh dùng seed 42, là seed cao nhất, đạt {{v:luoi_vgg16_toi_uu/table_a_vgg16.md#Run=a_vgg16_lr1e-3_adam1e-3_b16#Macro-F1 test (seed 42)}}; trung bình 3 seed là {{v:luoi_vgg16_toi_uu/table_a_vgg16.md#Run=a_vgg16_lr1e-3_adam1e-3_b16#Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)}}. Trang {{trang:k-test}} ghi cả hai. Code lấy cấu hình đã chốt: {{code:src/models/cnn/runs.py#def final_run}}.

**K11. Hai CNN nhìn quả hay nhìn nền?**
Thay nền ảnh val bằng một màu rồi cho mạng đoán lại: VGG16 từ {{v:thien_lech_nen/cnn_metrics.json#a_vgg16_lr1e-3_adam1e-3_b16|Toàn ảnh#macro_f1}} còn {{v:thien_lech_nen/cnn_metrics.json#a_vgg16_lr1e-3_adam1e-3_b16|Chỉ vùng chuối#macro_f1}}, LeNet từ {{v:thien_lech_nen/cnn_metrics.json#a_lenet_s128_sgd1e-3_b16|Toàn ảnh#macro_f1}} còn {{v:thien_lech_nen/cnn_metrics.json#a_lenet_s128_sgd1e-3_b16|Chỉ vùng chuối#macro_f1}} ({{PL:k-background}}). Mạng vẫn đúng phần lớn khi chỉ còn quả, nên có dùng quả; phần giảm có thể do mạng cũng dựa một phần vào nền, hoặc do ảnh nền một màu khác ảnh lúc học. Code: {{code:src/experiments/khoa/segment_cnn.py#def thien_lech_nen_cnn}}.

**K12. Embedding của CNN có tốt hơn đặc trưng thủ công không?**
Không. Embedding VGG16 chưa học trên chuối, dò bộ phân lớp bằng 5-fold trên dev, đạt {{v:luoi_embedding/table_rule.md#Mô hình=trad_fusion#CV mới}}; đặc trưng ghép đạt {{v:luoi_embedding/table_rule.md#Mô hình=trad_fusion#CV đã chốt}} ({{PL:k-embedding}}; {{code:src/params.py#EMBEDDINGS}}).

**K13. CNN có bền hơn đặc trưng thủ công không?**
Bền hơn với nhiễu, không phải với mọi phép. Trên val, nhiễu σ = 10: LeNet {{v:do_ben_val/metrics.json#CNN: a_lenet_s128_sgd1e-3_b16#noise10#macro_f1}}, VGG16 {{v:do_ben_val/metrics.json#CNN: a_vgg16_lr1e-3_adam1e-3_b16#noise10#macro_f1}}, HOG {{v:do_ben_val/metrics.json#Truyền thống: HOG 64×128#noise10#macro_f1}}. Nhưng khi che 25% ảnh thì LeNet chỉ còn {{v:do_ben_val/metrics.json#CNN: a_lenet_s128_sgd1e-3_b16#occlude25#macro_f1}} ({{PL:k-robust}}).

**K14. Dừng sớm làm thế nào? Khác bài giảng ở đâu?**
Bài giảng dừng khi loss trên val không giảm nữa. Nhóm tính macro-F1 trên val sau mỗi epoch, lưu trọng số tốt nhất, dừng khi macro-F1 không tăng sau một số epoch rồi nạp lại trọng số đó ({{code:src/models/cnn/train.py#class F1Checkpoint}}; số epoch chờ ở {{code:src/params.py#CNN_TRAIN}}). Vòng huấn luyện: {{code:src/models/cnn/train.py#def fit_loop}}.

**K15. Transfer learning giúp được bao nhiêu khi ít dữ liệu?**
Chỉ học trên 25% tập train, VGG16 đạt {{v:cnn_luong_du_lieu/metrics.json#a_vgg16#0.25#macro_f1}}, LeNet {{v:cnn_luong_du_lieu/metrics.json#a_lenet#0.25#macro_f1}} trên val. Học đủ tập train, LeNet lên {{v:cnn_luong_du_lieu/metrics.json#a_lenet#1.0#macro_f1}} ({{PL:cnn_luong_du_lieu}}). Thực nghiệm này dùng cấu hình ban đầu, một seed, nên chỉ xem xu hướng.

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
