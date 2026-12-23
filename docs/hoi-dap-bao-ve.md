# Hỏi đáp khi bảo vệ đồ án

Các câu hỏi có thể gặp khi trình bày, kèm câu trả lời ngắn và bảng hoặc hình làm bằng chứng. Mọi số liệu lấy từ `results/` (file nguồn ghi sau dấu →). Chỗ nào số nằm ngoài `results/` (thử nghiệm sơ bộ) thì nói rõ ngay trong câu.

Đồ án dùng phương pháp trong bài giảng CS231 (T1–T13). Ngoài bài giảng chỉ còn momentum 0.9 của SGD (giá trị phổ biến, giúp SGD bớt dao động) và phép mở/đóng sau Otsu (mask thô còn vài mảnh và lỗ). Sáu mô hình cuối: `trad_color` (CCV + LogReg), `trad_edge` (Roberts + KNN), `trad_hog` (HOG + LogReg), `trad_fusion` (Hist H-S + HOG + LogReg), `a_lenet`, `a_vgg16`.

Phân người trả lời (theo phân công): Thái Duy (màu, toán tử cạnh, KNN, phân đoạn), Quốc Duy (HOG, LogReg, ghép, đánh giá và chọn mô hình: accuracy so với macro-F1 khi lệch lớp, quy tắc 1 ĐLC), Khoa (CNN). Mục A và F là câu chung, ai nắm số thì trả lời.

## A. Dữ liệu và cách đánh giá (chung)

**1. Vì sao không dùng bản "Augmented" (7413 ảnh) có sẵn?**
Bản đó sinh ra từ cùng ảnh gốc; khi chia ngẫu nhiên, bản sao của ảnh test nằm trong train. Thí nghiệm rò rỉ dữ liệu đo được mức thổi phồng +0.021 accuracy với Hist HSV + KNN k=1 và +0.009 với Hist HSV + LogReg (cách (a) so với cách (c)). → `results/ro_ri_du_lieu/table.md`, `results/figures/ro_ri_du_lieu_leakage.png`.

**2. Vì sao với HOG rò rỉ gần như không ảnh hưởng?**
HOG mã hóa hướng cạnh theo vị trí, nên bản lật hoặc xoay của một ảnh có vector khác hẳn ảnh gốc. Mức thổi phồng đo được +0.005 ± 0.004 (KNN) và +0.000 ± 0.004 (LogReg). Rò rỉ chỉ hại khi đặc trưng bất biến với phép tăng cường. → `results/ro_ri_du_lieu/table.md`.

**3. Trong dữ liệu có ảnh trùng hoặc gần trùng không?**
Theo pHash 64 bit có 42 cặp rất giống nhau về bố cục (Hamming ≤ 2), 7 ảnh test có bản gần trùng trong train. Nhìn bằng mắt thì chỉ khoảng 4 cặp là cùng một quả chụp lại cùng một mặt (ví dụ Bangla 427 và 428); các cặp khác chủ yếu giống nền, vị trí và hướng quả, kể cả một cặp khác lớp (Bangla 348 và Sabri 383). Chia lại sao cho ảnh gần trùng cùng một fold thì macro-F1 đổi không quá 0.007 (lệch lớn nhất, cạnh + KNN ở ngưỡng ≤ 4), nhỏ hơn hoặc ngang độ lệch chuẩn. Trên test, `trad_fusion` đúng 1.0000 cả ở nhóm có và không có ảnh gần trùng; `a_vgg16` đúng 0.8889 trên 9 ảnh có gần trùng (≤ 2) và 0.9972 trên 362 ảnh còn lại. → `results/data/near_duplicates.json`, `results/ro_ri_du_lieu/table_near_duplicates.md`, `results/final/table_near_duplicates.md`.

**4. Kết quả 100% của `trad_fusion` trên test có đáng tin không?**
Test chỉ có 371 ảnh nên 100% không có nghĩa là chắc chắn. Mỗi ảnh sai tương ứng 0.27% accuracy, nên 0 sai so với 1 sai (`trad_color`) chỉ là chênh 1 ảnh. Slide lỗi của `trad_fusion` vì thế dùng ảnh sai out-of-fold 5-fold, không phải ảnh test. Thêm nữa thí nghiệm mô hình nhìn quả hay nhìn nền cho thấy dữ liệu thiên lệch nền (câu 15), nên 100% chỉ đúng trên bộ dữ liệu này. → `results/final/table.md`, `results/figures/errors_trad_fusion.png`.

**5. Final của CNN và truyền thống có cùng điều kiện huấn luyện không?**
Không hoàn toàn, và slide ghi rõ: CNN học trên train (1729 ảnh) và dừng sớm theo val; bốn mô hình truyền thống học lại trên train+val (2100 ảnh) vì không cần val. CNN trong bảng final là seed 42. → `results/final/table.md`, `results/final/summary.json`.

## B. Phần 1: màu, toán tử cạnh, KNN, phân đoạn (Thái Duy)

**6. Giống chuối khác nhau ở màu hay hình dạng?**
Cả hai đều đủ: Hist HSV + LogReg 0.9913, HOG + LogReg 0.9861 (5-fold). Khi bỏ màu (học và chấm trên ảnh xám), đặc trưng màu sụt từ 0.038 đến 0.232, còn HOG và cạnh gần như không đổi. → `results/mau_anh_xam/table.md`. Lưu ý: một phần cả hai con số đến từ nền ảnh (câu 15).

**7. HSV có bền với độ sáng không?**
Chỉ khi bỏ kênh V. Nhân V với 0.6 thì Hist HSV đủ 3 kênh sụt 0.663 (KNN) và 0.673 (LogReg), Hist RGB sụt 0.764 đến 0.873; Hist H-S chỉ sụt 0.000 và 0.027. → `results/mau_do_sang/table.md`.

**8. Nhiều bin hơn có tốt hơn không?**
Đến một mức. Hist HSV 4 bin mỗi kênh: 0.9628 (KNN), 0.9655 (LogReg); 8 bin: 0.9645 và 0.9913; 16 bin (4096 chiều, 87% phần tử bằng 0): KNN giảm còn 0.9166, LogReg vẫn 0.9916. Thêm lưới số bin xét 16×16×16 so với 8×8×8 theo quy tắc ghi trước: +0.0013, nhỏ hơn ĐLC, nên giữ. → `results/mau_so_bin/table.md`, `results/luoi_so_bin/table_rule.md`.

**9. CCV có tốt hơn histogram không? Vì sao `trad_color` đổi từ Hist HSV sang CCV?**
Ở thí nghiệm CCV so với histogram, CCV 64 màu + LogReg 0.9752 so với Hist 64 màu 0.9683 (chênh 0.0069, cùng cỡ với ĐLC: 0.0058 của CCV và 0.0082 của histogram); CCV nhạy hơn với bố cục: xáo trộn 4×4 làm CCV sụt 0.052 đến 0.082, histogram sụt 0.002 đến 0.003. Việc đổi `trad_color` đến từ lưới màu chủ đạo và CCV (mở rộng tham số CCV), xem câu 35. → `results/mau_ccv/table.md`, `results/luoi_ccv/table_rule.md`.

**10. Toán tử cạnh nào bền với nhiễu nhất? Vì sao?**
Prewitt và Sobel, vì có làm trơn. Ở σ = 5, vector đặc trưng đổi 0.43 (Prewitt) và 0.46 (Sobel), so với 1.00 (Roberts, mặt nạ 2×2) và 2.16 (Laplacian, đạo hàm bậc hai). Nhưng cấu hình cạnh cuối là Roberts + KNN: trên dữ liệu sạch Roberts có CV cao nhất (0.9550 so với 0.9527, 0.9524, 0.9406), chênh với Prewitt và Sobel nhỏ hơn ĐLC. → `results/canh_nhieu/table_feature_change.md`, `results/luoi_chinh/table_single.md`.

**11. Với KNN, quy tắc k = số lớp + 1 có tốt không?**
Không bằng k chọn bằng CV: k = 1 tốt nhất với cả ba đặc trưng, hơn k = 5 từ 0.006 đến 0.020. → `results/knn_chon_k/table.md`.

**12. Euclidean và cosine khác nhau thế nào?**
Trên vector đơn vị, ‖x − y‖² = 2 − 2·cos(x, y), nên hai độ đo cho cùng 10 láng giềng với 100% ảnh truy vấn (Hist HSV, HOG; moment màu 100% về tập, 99.3% kể cả thứ tự). Trước khi chuẩn hóa chỉ còn 11.2% (moment màu), 18.1% (Hist HSV), 99.3% (HOG). → `results/knn_khoang_cach/table_rank_agreement.md`, `results/hand_calc/metrics.json`.

**13. K-D Tree có làm KNN chính xác hơn không?**
Không, kết quả luôn trùng Brute Force; cây chỉ đổi tốc độ. Với 3780 chiều, K-D Tree dự đoán 420 ảnh mất 2318.0 ms so với 76.2 ms của Brute Force (chậm khoảng 30 lần); với 9 chiều cây cũng chưa nhanh hơn (3.4 so với 2.3 ms). → `results/knn_tim_lang_gieng/table.md`. Chuẩn hóa Hellinger và K-D/Ball Tree có trong bài giảng; nhóm dùng để so sánh.

**14. Phân đoạn nào tốt nhất? Phần phân đoạn dùng vào đâu?**
Otsu (bài giảng) trên ảnh khoảng cách màu tới nền, cộng phép mở/đóng làm sạch mask (`src/core/segmentation.py`, hàm `clean`): 1.0 mảnh rời, tỉ lệ lỗ thủng 0.000; thuần Otsu khoảng cách màu 2.5 mảnh, 0.010; Otsu xám 2.9 mảnh, 0.052; ngưỡng toàn cục 11.6 mảnh; ngưỡng thích nghi 16.9 mảnh, lỗ thủng 0.282. Chưa có mask thật nên không tính IoU với nhãn, chỉ có chỉ số không cần nhãn và IoU với phương pháp được chọn. → `results/tach_nen/table.md`. Phép mở/đóng nằm ngoài bài giảng; dùng vì mask thô còn vài mảnh và lỗ.

**15. Kết quả đáng tin không, dữ liệu có thiên lệch nền không (thí nghiệm mô hình nhìn quả hay nhìn nền)?**
Có thiên lệch. Bằng chứng gồm ba cách nhìn ảnh, đo bằng 5-fold trên train+val. Toàn ảnh: Hist HSV + LogReg 0.9913, HOG + LogReg 0.9861. Chỉ vùng chuối (nền tô một màu): 0.9639 và 0.8844, tức bỏ nền thì điểm giảm, HOG giảm nhiều nhất. Chỉ 4 góc ảnh 64 × 64 (2.5% điểm ảnh thuộc quả): HOG + LogReg vẫn 0.9679, Hist HSV 0.9395. Gần như không thấy quả mà vẫn đoán đúng nhiều nghĩa là nền mang thông tin về lớp. → `results/thien_lech_nen/table.md`, `results/thien_lech_nen/table_corners.md`.

**16. Mô hình màu sai ở đâu?**
`trad_color` sai đúng 1 ảnh test (`Sagor_Kola_413.jpg`, đoán Bangla với xác suất 0.884). → `results/final/errors.csv`, `results/figures/errors_trad_color.png`.

**17. Mô hình cạnh sai ở đâu?**
Trên test `trad_edge` sai 12 ảnh, recall thấp nhất 0.8846 ở lớp Sagor; nó cùng `trad_hog` đoán sai `Sabri_Kola_5.jpg` thành Sagor. Vector cạnh chỉ giữ tổng cạnh theo hàng và cột, mất hướng và vị trí hai chiều, nên là cấu hình truyền thống yếu nhất cả trên CV lẫn test. Trên bộ kiểm tra khó, nhiễu σ = 10 làm nó còn 0.0850, khớp thí nghiệm toán tử cạnh và nhiễu (Roberts không làm trơn). → `results/final/table.md`, `results/final/table_hard_images.md`, `results/kiem_tra_kho/table.md`, `results/figures/errors_trad_edge.png`.

## C. Phần 2: HOG, LogReg, ghép, đánh giá và chọn mô hình (Quốc Duy)

**18. Chuẩn hóa block của HOG có tác dụng gì?**
Khử thay đổi độ sáng dạng nhân: nhân V với 0.6 thì bản có chuẩn hóa sụt 0.009 (KNN), 0.004 (LogReg); không chuẩn hóa sụt 0.394 và 0.079. Với V×1.4 thì ngược lại vì 68.7% điểm ảnh bão hòa ở 255, không còn là phép nhân tuyến tính. → `results/hog_do_sang/table.md`, `results/hog_do_sang/table_saturation.md`.

**19. Tính tay HOG ra 3780 chiều thế nào?**
Ảnh 64×128, cell 8×8 → lưới 8×16 cell; block 2×2 cell trượt 1 cell → 7×15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780. → `python -m src.features.hog`, `results/hog_tham_so/table.md`.

**20. Vì sao histogram sụt mạnh khi che 25% còn HOG thì không?**
Phần lớn do z-score: ô đen dồn 25% khối lượng vào một bin gần như luôn bằng 0 ở ảnh huấn luyện, chia cho ĐLC rất nhỏ nên một chiều chi phối khoảng cách. Hist HSV + KNN z-score sụt 0.887; dùng Hellinger chỉ sụt 0.012, không chuẩn hóa 0.032. (Hist H-S lại không theo quy luật này: Hellinger sụt 0.374.) → `results/hog_che_khuat/table.md`, `results/hog_che_khuat/table_hist_scaling.md`. Thí nghiệm che 25% ảnh thuộc Quốc Duy, nhưng câu hỏi về histogram thì Thái Duy trả lời.

**21. Khi nào LogReg thua KNN? Có luôn hơn không?**
Khi đặc trưng ít chiều: moment màu 9 chiều, LogReg kém KNN 0.064; với 512 và 3780 chiều, LogReg hơn 0.027 và 0.039 (KNN k = 5). Khi KNN dùng cấu hình tốt nhất của nó (k = 1; Hellinger với Hist HSV, Manhattan với HOG), LogReg chỉ hơn 0.004 (Hist HSV) và 0.003 (HOG), nhỏ hơn ĐLC; vector cạnh 512 chiều thì hợp KNN hơn (hơn LogReg 0.024 đến 0.060). → `results/logreg_so_knn/table.md`, `results/luoi_chinh/table_single.md`.

**22. Vì sao ghép Hist H-S + HOG mà không ghép với vector cạnh? Chuẩn hóa từng phần là gì?**
Lưới ghép ba phần thử 28 bộ ghép: không bộ nào hơn cấu hình đã chốt quá 1 ĐLC; bộ tốt nhất mới (Hist HSV + Laplacian + HOG) kém 0.0002. Mỗi phần được chuẩn hóa riêng rồi mới nối, nên cần C lớn hơn (C = 100); so hai cách ghép phải so ở C tốt nhất của từng cách. → `results/luoi_ghep_ba/table_rule.md`, `results/luoi_chinh/table_fusion_by_c.md`.

**23. Vì sao đo accuracy lại chưa đủ, accuracy so với macro-F1 khi lệch lớp cho thấy gì?**
Dữ liệu mất cân bằng (Champa 994 ảnh, Bangla 444). Bộ phân lớp luôn đoán Champa có accuracy 0.402 nhưng macro-F1 0.143. HOG + KNN k=31 có accuracy 0.884 mà recall Sagor chỉ 0.552. Với 6 mô hình cuối, macro-F1 và accuracy chênh không quá 0.004 (CCV, HOG, ghép, edge) nên chênh đáng kể chỉ ở bộ phân lớp yếu. Dòng `a_lenet_frac25` của accuracy so với macro-F1 khi lệch lớp dùng run cơ sở (`a_lenet` 64×64 Adam), không phải biến thể chốt. → `results/lech_lop/table.md`, `results/figures/lech_lop_accuracy_vs_macro_f1.png`.

Nếu hỏi "macro-F1 tính theo công thức nào": tính F1 từng lớp rồi lấy trung bình cộng (scikit-learn, `average="macro"`). Bài Sokolova và Lapalme (2009) dùng công thức khác: trung bình điều hòa của macro-precision và macro-recall. Opitz và Burst (2019) so hai công thức và khuyên dùng cách thứ nhất. Trên 6 mô hình cuối, hai cách chênh nhau nhiều nhất 0.0013 (`trad_edge`: 0.9641 và 0.9654), thứ hạng không đổi. → tính từ `confusion_matrix` trong `results/final/*/metrics.json`.

**24. Tập test có bị dùng để chọn mô hình không?**
Không. Truyền thống chọn bằng 5-fold CV trên train+val; CNN chọn theo trung bình macro-F1 val của 3 seed. Test chỉ chấm để báo cáo (cột test của các lưới CNN 3 seed, bảng final). Các thí nghiệm biến đổi ảnh (xáo trộn ô ảnh, đổi độ sáng, che 25% ảnh, độ bền trên val…) chấm trên fold giữ lại hoặc val. Điểm yếu cần nói thẳng: ở lưới bộ tối ưu và lô của LeNet, ô chọn theo val lại kém trên test so với ô Adam lô 32 của lưới ảnh vào và learning rate (câu 36), và quy tắc chọn CNN được đặt sau khi đã xem kết quả lưới (câu 34). → `src/experiments/chung/final_eval.py`, `docs/nhat-ky-thuc-nghiem.md`.

**25. "± 0.005" tính thế nào, khi nào nói A hơn B?**
Là độ lệch chuẩn (ĐLC) của macro-F1 qua 5 fold (truyền thống) hoặc 3 seed (CNN). Chênh nhỏ hơn ĐLC thì ghi "chưa đủ cơ sở phân biệt". Quy tắc truyền thống ghi trước khi chạy: chỉ thay cấu hình đã chốt khi hơn quá 1 ĐLC CV của cấu hình đã chốt. → `results/select_traditional/table.md`, `results/final/table.md`.

**26. Mô hình HOG và ghép sai ở đâu?**
Trên test: `trad_hog` sai 3 ảnh, `trad_fusion` sai 0 (`trad_edge` ở câu 17). Cộng 6 mô hình có 26 ảnh test bị sai ít nhất một lần; nhầm nhiều nhất Sagor → Bangla (10 lượt) và Sagor → Champa (8 lượt). Ảnh `Sabri_Kola_5.jpg` bị 4/6 mô hình đoán sai. `trad_fusion` không sai ảnh test nào nên slide lỗi dùng ảnh sai out-of-fold. → `results/final/table_error_pairs.md`, `table_hard_images.md`, `results/figures/errors_trad_edge.png`, `errors_trad_hog.png`, `errors_trad_fusion.png`.

## D. Phần 3: CNN (Khoa)

**27. Tính số tham số lớp tích chập thế nào?**
(F×F×C + 1) × K. Ví dụ `conv2` của `a_lenet`: (5×5×6 + 1) × 16 = 2416; lớp đầy đủ (N_in + 1) × N_out. Tổng: `a_lenet` (ảnh vào 128×128) 1628216 tham số, `a_vgg16` (ảnh vào 224×224) 40669252 (huấn luyện được 25954564). → `results/cnn_so_tham_so/table.md`, `results/cnn_so_tham_so/table_totals.md`.

**28. Transfer learning giúp được bao nhiêu khi ít dữ liệu?**
Với 25% train (432 ảnh): `a_vgg16` 0.970, `a_lenet` 0.923; `a_lenet` dùng đủ 1729 ảnh đạt 0.968. Từ 25% lên 100%, `a_lenet` tăng 0.045, `a_vgg16` tăng 0.017. Lưu ý: lượng dữ liệu huấn luyện dùng run cơ sở (`a_lenet` 64×64 Adam; `a_vgg16` lr 1e-4), không phải biến thể chốt. → `results/cnn_luong_du_lieu/table.md`.

**29. Embedding của CNN có tốt hơn đặc trưng thủ công không?**
Chỉ sau khi được học trên dữ liệu chuối. Đặc trưng thủ công so với embedding (chấm val, Hist HSV chứ không phải CCV): `a_vgg16` lớp Dense(256) + KNN 0.990; embedding VGG16 ImageNet chưa học trên chuối + KNN 0.932, kém Hist HSV (0.982). Với LogReg, Hist H-S + HOG 0.998 ngang hoặc hơn embedding. → `results/so_embedding/table.md`, `results/luoi_embedding/table_rule.md` (lưới embedding VGG16: embedding VGG16 + LogReg C=1 đạt CV 0.9928, thấp hơn `trad_fusion` 0.9964, giữ).

**30. CNN có bền hơn đặc trưng thủ công không?**
Chỉ một phần (độ bền khi ảnh bị biến đổi (val), chấm val). Với nhiễu σ=10: `a_lenet` 0.967, `a_vgg16` 0.975, HOG 0.461. Với che 25%: `a_vgg16` 0.862, HOG 0.801, `a_lenet` 0.407, CCV 0.289. Với xáo trộn 4×4 cả hai CNN đều sập (`a_lenet` 0.257, `a_vgg16` 0.128) vì lớp Flatten giữ vị trí. → `results/do_ben_val/table.md`.

**31. Hai CNN dựa vào quả chuối hay nền? (thí nghiệm CNN nhìn quả hay nhìn nền)**
Chấm trên tập val 371 ảnh (không phải test), mô hình học trên ảnh đầy đủ rồi đoán trên ảnh chỉ còn vùng chuối (nền tô một màu). `a_vgg16`: toàn ảnh 0.9933, chỉ vùng chuối 0.9254. `a_lenet`: toàn ảnh 0.9695, chỉ vùng chuối 0.9340. Bỏ nền thì cả hai đều giảm, nên một phần kết quả dựa vào nền. Đừng so 0.9695 (val) với 0.9583 test của `a_lenet` như cùng một tập. → `results/thien_lech_nen/table_cnn.md`, `results/thien_lech_nen/cnn_metrics.json`.

**32. Grad-CAM là gì, xem ở đâu?**
Grad-CAM (Selvaraju et al., 2017) vẽ bản đồ nhiệt cho biết vùng ảnh ảnh hưởng nhiều tới điểm của lớp dự đoán; nó chỉ để giải thích, không phải mô hình nhận dạng. Xem ở tab 3 "Giải thích (Grad-CAM)" của demo, chạy trên `a_lenet`. → `app/core.py` (`Model.gradcam`), `results/figures/demo_gradcam.png`.

**33. Mô hình hay sai ở đâu?**
`a_lenet` sai 14 ảnh test (recall thấp nhất 0.9103, lớp Sagor), `a_vgg16` sai 2 (recall thấp nhất 0.9851, Bangla). `Sabri_Kola_5.jpg` (quả to, nền trắng) bị cả `a_lenet` và `a_vgg16` đoán Sagor. → `results/final/table.md`, `results/final/table_hard_images.md`, `results/figures/errors_a_lenet.png`, `errors_a_vgg16.png`.

## E. Các lựa chọn và điểm yếu (câu khó)

**34. Quy tắc chọn CNN và lưới bộ tối ưu được đặt khi nào?**
Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi ở mục 6.3. Quy tắc này đơn giản và chỉ phụ thuộc thứ tự liệt kê ô khi hai ô bằng nhau tuyệt đối, nhưng không bảo đảm test tốt hơn (câu 36). Hai lưới bộ tối ưu và lô (LeNet, VGG16) được đặt sau khi xem thử nghiệm sơ bộ; lưới được đề xuất và duyệt ngày 07/12, chạy xong 04:35 ngày 08/12. Quy tắc của hướng truyền thống thì ghi trước khi chạy. → báo cáo mục 4.6 và 5.7.4.

**35. Đổi `trad_color` sang CCV sau lưới màu chủ đạo và CCV có đáng tin không?**
Sát ngưỡng. Hist HSV + LogReg C=0.1: CV 0.9913 ± 0.0051; CCV (8 mức, ngưỡng 0.5%) + LogReg C=10: 0.9967 ± 0.0020. Chênh +0.0054 so với ĐLC 0.0051, tức vượt đúng một chút. Phần vượt ngưỡng chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (thí nghiệm toán tử cạnh và nhiễu, lưới chính họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của hai phần này tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Nhóm không đổi quy tắc, chấp nhận quyết định theo quy tắc ghi trước. Test không làm rõ thêm: CCV sai 1 ảnh (0.9965); Hist HSV + LogReg (cấu hình chọn ở lưới chính, trước lưới màu chủ đạo và CCV) sai 2 ảnh (`results/luoi_chinh/metrics.json`: test_errors = 2, test 0.9941). → `results/luoi_ccv/table_rule.md`, `results/final/table.md`.

**36. Lưới bộ tối ưu và lô của LeNet chọn SGD lô 16 theo val, nhưng test thấp hơn Adam lô 32. Vậy chọn đúng không?**
Theo quy tắc thì đúng, theo kết quả test thì không "cải thiện". Ô chọn `a_lenet_s128_sgd1e-3_b16`: val 0.9689 ± 0.0027, test 0.9583 ± 0.0005 (seed 42 cũng 0.9583). Ô Adam lô 32 (`a_lenet_s128`, lưới ảnh vào và learning rate của LeNet): val 0.9633 ± 0.0035, test 0.9712 ± 0.0064 (seed 42: 0.9802). Chênh val +0.0056 nhưng test −0.0129. Đây là ví dụ thật của "chọn theo val không bảo đảm test": val chỉ 371 ảnh, chênh nằm trong cỡ ĐLC. Nhóm giữ ô chọn theo quy tắc trung bình 3 seed trên val, vì test không dùng để chọn, và nói thẳng điều này. → `results/luoi_lenet_toi_uu/table_a_lenet.md`, `results/luoi_lenet_anh_lr/table_a_lenet.md`.

**37. Lưới bộ tối ưu và lô của VGG16: ô chọn có hơn ô Adam lô 32 của lưới learning rate của VGG16 không?**
Ô chọn `a_vgg16_lr1e-3_adam1e-3_b16` có val 0.9910 ± 0.0016 so với ô `a_vgg16_lr1e-3` (Adam lô 32, chọn ở lưới learning rate của VGG16) 0.9899 ± 0.0024: hơn 0.0011, nhỏ hơn ĐLC, coi như ngang. Test 3 seed của ô chọn 0.9879 ± 0.0038; seed 42 (0.9933) là seed cao nhất, và bảng final dùng seed 42, nên con số 0.9933 hơi lạc quan so với 0.9879. → `results/luoi_vgg16_toi_uu/table_a_vgg16.md`, `results/final/table.md`.

**38. SGD lr 1e-2 trên VGG16 thì sao? Vì sao không có lr 1e-1?**
SGD lr 1e-2 ở lưới bộ tối ưu và lô của VGG16 cho val trung bình 0.0983 đến 0.1465 (gần đoán một lớp); loss NaN chỉ ở lô 16. Nguyên nhân là giả thuyết (đặc trưng VGG chưa chuẩn hóa nên bước lớn), chưa thí nghiệm. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số đó nằm ngoài repo, nên chỉ nói định tính. → `results/luoi_vgg16_toi_uu/table_a_vgg16.md`.

**39. Momentum 0.9 và dừng sớm có trong bài giảng không?**
Dừng sớm có. Momentum thì không: bài giảng dạy SGD và Adam; momentum 0.9 là giá trị phổ biến giúp SGD bớt dao động, nhóm đặt cố định, không dò. Dừng sớm của nhóm: theo dõi macro-F1 trên val, dừng khi không tăng sau số epoch `patience` và lấy trọng số tốt nhất theo val (cột "Epoch chọn / tổng" của các lưới CNN 3 seed). → `src/params.py` (`CNN_TRAIN`), `src/models/cnn/train.py`.

**40. Chạy CPU và GPU có cho kết quả giống nhau không?**
Huấn luyện CNN chạy trên WSL2 + GPU RTX 4060. Bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện. Dự đoán CNN trên CPU trùng số ghi lúc huấn luyện trên GPU; hai cấu hình của lưới màu chủ đạo và CCV cho cùng số trên Windows. Riêng vector cạnh + LogReg (thí nghiệm toán tử cạnh và nhiễu, lưới chính họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của hai phần này tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Lưới màu chủ đạo và CCV sát ngưỡng (câu 35) được nói rõ. → báo cáo mục 4.3.3 và 5.3.

**41. Vì sao demo dùng `a_lenet` mà không dùng `a_vgg16`?**
`a_vgg16` có 40.7 triệu tham số, quá nặng cho demo. `models/a_lenet.keras` là run `a_lenet_s128_sgd1e-3_b16` (ảnh 128) cộng `trad_best`. → `models/models.json`, `app/core.py`.

## F. Bộ kiểm tra khó (chung)

**42. "Bộ kiểm tra khó" là gì?**
Trên ảnh test gốc, nhiều mô hình đã đạt 0.96–1.00 nên khó so. Bộ kiểm tra khó chấm thêm trên 5 bản biến đổi của test: V×0.6, V×1.4, nhiễu σ = 10, xoay +30°, che 25%. Không mô hình nào đứng đầu ở mọi phép, nên kết luận theo từng phép. → `results/kiem_tra_kho/table.md`.

**43. Muốn cải thiện thì làm gì tiếp?**
Thu ảnh của cả 4 giống trong cùng một bối cảnh chụp, hoặc một tập test ở bối cảnh khác; chia lại dữ liệu theo quả; thêm lớp "không thuộc 4 giống"; kiểm giả thuyết còn mở (VGG16 với SGD lr 1e-2); gán nhãn mask khoảng 20 ảnh để đo phân đoạn bằng IoU/Dice. → Báo cáo mục 6.4.

## G. Câu hỏi kiểm tra "có thật sự làm, thật sự hiểu" (kèm chỗ mở code)

Thầy thường hỏi ba kiểu: thuật ngữ và con số ("mấy hàng, mấy cột, bao nhiêu chiều"), "cái này ở đâu trong code", và "vì sao chọn như vậy, thực nghiệm đâu". Trả lời ngắn, nói con số trước, rồi mở đúng file. Bảng lựa chọn và thực nghiệm chứng minh: [lua-chon-va-thuc-nghiem.md](lua-chon-va-thuc-nghiem.md). Cấu trúc code: [cau-truc-code.md](cau-truc-code.md).

### Mỗi người cần thuộc: file nào, hàm nào

Mở file bằng Ctrl+P (gõ tên file), tìm hàm bằng Ctrl+F. Mọi tham số đã chốt nằm ở `src/params.py`.

| Người | File | Hàm cần chỉ được |
|---|---|---|
| Thái Duy | `src/features/color.py` | `hsv_hist`, `hs_hist`, `ccv`, `_quantize` |
| Thái Duy | `src/features/edge.py` | `KERNELS` (4 mặt nạ), `gradient_magnitude`, `edge_vector` |
| Thái Duy | `src/models/traditional.py` | `make_scaler`, `make_clf` (KNN) |
| Thái Duy | `src/core/segmentation.py` | `otsu_gray`, `otsu_color_distance`, `clean`, `banana_mask` |
| Thái Duy | `src/experiments/thaiduy/` | `color.py`, `edge.py`, `knn.py`, `segment.py`: mỗi hàm là một thí nghiệm, tên hàm trùng tên thư mục trong `results/` |
| Quốc Duy | `src/features/hog.py` | `hog_cells`, `hog_from_cells`, `hog_batch`, `hog_dim` |
| Quốc Duy | `src/models/traditional.py` | `make_clf` (Logistic Regression), `BlockScaler` (ghép đặc trưng) |
| Quốc Duy | `src/core/cv.py` | `folds`, `cv_eval` (5-fold) |
| Quốc Duy | `src/experiments/chung/grid.py`, `src/experiments/quocduy/select.py` | lưới chính và bước chốt cấu hình |
| Quốc Duy | `app/core.py` | `gradcam` (dự phòng nếu thầy hỏi Grad-CAM) |
| Khoa | `src/models/cnn/models.py` | `a_lenet`, `vgg16_features`, `a_vgg16_head`, `count_params` |
| Khoa | `src/models/cnn/train.py` | `fit_loop`, `F1Checkpoint` (dừng sớm), `sgd` |
| Khoa | `src/experiments/khoa/grid_cnn.py` | các lưới chọn ảnh vào, learning rate, bộ tối ưu, lô |
| Cả nhóm | `src/core/metrics.py` | `compute_metrics` (accuracy, macro-F1, ma trận nhầm lẫn) |
| Cả nhóm | `src/experiments/chung/split_data.py` | `make_splits` (chia train/val/test) |

### Chung

**1. Ảnh 256 × 256 × 3 là mấy hàng, mấy cột, mấy kênh? Ảnh HOG "64 × 128" thì ma trận có bao nhiêu hàng?**
256 hàng, 256 cột, 3 kênh màu. HOG ghi 64 × 128 theo kiểu rộng × cao, nên ma trận ảnh có 128 hàng và 64 cột. "256 × 256" là kích thước ảnh; "số chiều" chỉ dùng cho vector đặc trưng. Mở code: `src/params.py`, dòng `HOG = dict(size=(64, 128), ...)` có chú thích "size = (rộng, cao)".

**2. Feature vector khác embedding chỗ nào? Trong đồ án cái nào là feature, cái nào là embedding?**
Feature vector do mình viết công thức để tính (đếm màu, cộng gradient). Embedding là vector do mạng tự học ra, lấy ở một lớp ẩn. Trong đồ án: CCV, Hist H-S, vector cạnh, HOG là feature thủ công; đầu ra phần tích chập VGG16 (7 × 7 × 512, lấy trung bình còn 512 chiều) là embedding. Mở code: `src/features/`, và `src/experiments/khoa/grid_cnn.py`, hàm `luoi_embedding_X`.

**3. Histogram màu là đặc trưng toàn cục hay cục bộ? HOG thì sao?**
Histogram màu là toàn cục: đếm trên cả ảnh, không giữ vị trí. HOG tính histogram hướng gradient trên từng ô 8 × 8 rồi nối lại theo thứ tự ô, nên vẫn giữ vị trí; nó mô tả từng vùng nhỏ nhưng kết quả cuối là một vector cho cả ảnh.

**4. Vì sao dùng macro-F1 mà không dùng accuracy? Từ ma trận nhầm lẫn 4 × 4, tính macro-F1 thế nào?**
Dữ liệu lệch lớp: Champa 994 ảnh, Bangla 444 ảnh. Accuracy để lớp đông lấn át, macro-F1 coi 4 lớp ngang nhau. Cách tính: với lớp i, precision = ô chéo chia tổng cột i (số ảnh được đoán là i), recall = ô chéo chia tổng hàng i (số ảnh thật là i), F1 = 2PR / (P + R); macro-F1 là trung bình cộng 4 giá trị F1. Mở code: `src/core/metrics.py`, hàm `compute_metrics`. Thực nghiệm: `results/lech_lop/`.

**5. Tập test được dùng để làm gì, tập val để làm gì? Vì sao truyền thống dùng 5-fold còn CNN thì không?**
Test (371 ảnh) chỉ để báo cáo kết quả cuối, không dùng để chọn gì. Mô hình truyền thống học nhanh nên chọn cấu hình bằng 5-fold trên train + val (2100 ảnh), có trung bình và độ lệch chuẩn. CNN học lâu nên dùng một tập val cố định (371 ảnh) để chọn cấu hình và dừng sớm, mỗi cấu hình chạy 3 seed. Mở code: `src/experiments/chung/split_data.py` (`make_splits`), `src/core/cv.py` (`cv_eval`).

**6. Đúng 371/371 có nghĩa là mô hình hoàn hảo không?**
Không. Test chỉ có 371 ảnh, cùng nguồn chụp với train. Lúc chọn bằng 5-fold mô hình này đạt 0.9964 ± 0.0031, tức vẫn có ảnh sai. Nền ảnh cũng mang thông tin về giống: chỉ lấy 4 góc ảnh, gần như không có quả, HOG vẫn đạt 0.9679. Khi ảnh bị xoay, che, đổi sáng thì điểm giảm (bảng độ bền). Số liệu: `results/final/table.md`, `results/thien_lech_nen/table_corners.md`, `results/kiem_tra_kho/`.

### Thái Duy

**1. Histogram HSV (8, 8, 8) ra vector bao nhiêu chiều, vì sao? Vì sao kênh H của OpenCV chỉ tới 179?**
8 × 8 × 8 = 512 chiều, vì đây là histogram 3 chiều: mỗi tổ hợp (khoảng H, khoảng S, khoảng V) là một ô đếm. Ảnh 8 bit chỉ chứa được 0 đến 255, mà H là góc 0 đến 360 độ, nên OpenCV lưu H chia đôi: 0 đến 179. Mở code: `src/features/color.py`, hàm `hsv_hist`, dòng `cv2.calcHist(..., [0, 180, 0, 256, 0, 256])`.

**2. Xáo trộn các ô của ảnh thì histogram đổi thế nào? Điều đó nói gì về hạn chế của nó?**
Không đổi, vì histogram chỉ đếm có bao nhiêu điểm ảnh mỗi màu, không ghi chúng nằm ở đâu. Hạn chế: hai ảnh bố cục khác hẳn nhau có thể cho cùng một histogram; nó không biết gì về hình dạng. Mở code: `src/core/transforms.py`, hàm `shuffle_grid`; thí nghiệm `mau_xao_tron` trong `src/experiments/thaiduy/color.py`.

**3. CCV khác histogram chỗ nào? Ngưỡng 0.5% trên ảnh 256 × 256 là bao nhiêu điểm ảnh? Vì sao ra 1024 chiều?**
Histogram chỉ đếm số điểm ảnh mỗi màu. CCV tách mỗi màu thành hai số: điểm ảnh nằm trong vùng liền cùng màu đủ lớn (liên kết) và điểm ảnh rời rạc (không liên kết). Ảnh có 65 536 điểm ảnh, 0.5% là 327.68, nên vùng từ 328 điểm ảnh trở lên mới tính là liên kết. Mỗi kênh lượng tử 8 mức, có 8 × 8 × 8 = 512 màu, mỗi màu 2 số, thành 1024 chiều. Mở code: `src/features/color.py`, hàm `ccv`, dòng `coherent = sizes[lab] >= tau`. Thực nghiệm chọn 8 mức và 0.5%: `results/luoi_ccv/`.

**4. Viết mặt nạ Roberts. Nó khác Sobel chỗ nào? Roberts có chắc tốt hơn Sobel không?**
Roberts là hai mặt nạ 2 × 2 lấy hiệu theo đường chéo: [[1, 0], [0, −1]] và [[0, 1], [−1, 0]]. Sobel là 3 × 3, có trọng số 1-2-1 làm trơn nên ít nhạy nhiễu hơn. Trên dev Roberts đạt 0.9550 ± 0.0147, Sobel 0.9524 ± 0.0138: chênh 0.0026, nhỏ hơn độ lệch chuẩn, nên không nói chắc Roberts tốt hơn. Nhóm chốt Roberts vì trung bình cao nhất và mặt nạ nhỏ nhất. Mở code: `src/features/edge.py`, biến `KERNELS`. Số liệu: `results/luoi_chinh/table_single.md`.

**5. Vector cạnh 512 chiều lấy từ đâu? Mở code chỉ dòng cộng theo hàng, theo cột.**
Ảnh xám 256 × 256 cho ra ma trận độ lớn gradient 256 × 256. Cộng theo từng hàng được 256 số, cộng theo từng cột được 256 số, nối lại là 512. Mở code: `src/features/edge.py`, hàm `edge_vector`, dòng cuối `np.concatenate([mag.sum(1), mag.sum(0)])`: `sum(1)` là cộng theo hàng, `sum(0)` là cộng theo cột.

**6. Cấu hình chốt là "k = 1, ưu tiên điểm gần". Với k = 1, ưu tiên điểm gần khác gì bình chọn số đông?**
Không khác. k = 1 chỉ có một láng giềng nên hai cách cho cùng một nhãn; hai ô này trong lưới bằng điểm nhau và bảng in ra một trong hai. Hai cách chỉ khác nhau khi k từ 3 trở lên. Mở code: `src/models/traditional.py`, hàm `make_clf` (tham số `weights`). Thực nghiệm: `results/knn_binh_chon/`, `results/knn_chon_k/`.

**7. Thầy dạy chuẩn hóa về vector đơn vị rồi mới đo khoảng cách. Sao em dùng z-score?**
Nhóm có thử cả hai. Trong lưới chính, KNN chạy với z-score (Euclidean và Manhattan), với vector đơn vị (Euclidean) và với Hellinger cho histogram, rồi chọn theo macro-F1 trên dev. Ví dụ với Hist HSV, k = 5: Euclidean trên vector đơn vị 0.9364, trên z-score 0.9645. Vector cạnh có các chiều chênh nhau nhiều về độ lớn nên z-score đưa các chiều về cùng thang. Mở code: `src/models/traditional.py`, hàm `make_scaler`. Số liệu: `results/knn_khoang_cach/table.md`, `results/luoi_chinh/table_knn_scale.md`.

**8. Otsu chọn ngưỡng theo tiêu chí gì? Vì sao Otsu trên ảnh xám hỏng với chuối chín, và em chạy Otsu trên ảnh gì?**
Otsu thử mọi ngưỡng và chọn ngưỡng làm phương sai giữa hai lớp (nền và vật) lớn nhất. Chuối chín màu vàng sáng, nền cũng sáng, nên trên ảnh xám hai nhóm có độ sáng gần nhau và ngưỡng cắt sai. Nhóm lấy màu nền là trung vị của viền ảnh (8 điểm ảnh mỗi cạnh, hệ Lab), tính khoảng cách màu của từng điểm ảnh tới màu nền, rồi chạy Otsu trên ảnh khoảng cách đó. Sau đó dùng phép đóng, mở với phần tử ellipse 5 × 5 để lấp lỗ và bỏ đốm nhỏ. Mở code: `src/core/segmentation.py`, hàm `otsu_color_distance` và `clean`. Thực nghiệm: `results/tach_nen/`.

### Quốc Duy

**1. Con số 3780 từ đâu ra? Ảnh 128 × 128 thì bao nhiêu chiều?**
Ảnh 64 × 128, ô 8 × 8, được 8 × 16 ô. Khối 2 × 2 ô trượt mỗi lần 1 ô, được 7 × 15 = 105 khối. Mỗi khối có 4 ô × 9 hướng = 36 số. 105 × 36 = 3780. Ảnh 128 × 128: 16 × 16 ô, 15 × 15 = 225 khối, 225 × 36 = 8100 chiều. Mở code: `src/features/hog.py`, hàm `hog_dim`.

**2. Chuẩn hóa theo block để làm gì? Vì sao ảnh tối đi HOG gần như không đổi, còn tăng sáng mạnh lại hỏng?**
Chia vector của mỗi khối cho độ dài của nó, để đặc trưng không phụ thuộc độ tương phản của vùng đó. Ảnh tối đi tức mọi điểm ảnh nhân với một hệ số nhỏ hơn 1; gradient cũng nhân với hệ số đó, và phép chia khử nó đi. Tăng sáng mạnh thì nhiều điểm ảnh chạm 255 và bằng nhau, cạnh ở đó mất hẳn, chuẩn hóa không khôi phục được. Mở code: `src/features/hog.py`, hàm `hog_from_cells`. Thực nghiệm: `results/hog_do_sang/`.

**3. "9 hướng không dấu" nghĩa là gì?**
Hướng gradient chỉ tính trong 0 đến 180 độ, không phân biệt cạnh đi từ sáng sang tối hay ngược lại; khoảng đó chia thành 9 bin, mỗi bin 20 độ. Mở code: `src/features/hog.py`, hàm `hog_cells`, dòng `ori = ... % 180.0`.

**4. Logistic Regression với 4 lớp có mấy đầu ra? Vì sao softmax mà không sigmoid? C lớn thì sao?**
4 đầu ra, là 4 xác suất cộng lại bằng 1. Mỗi ảnh chỉ thuộc đúng một giống nên dùng softmax; sigmoid dành cho 2 lớp. C là nghịch đảo của mức phạt trọng số: C lớn thì phạt ít, mô hình bám dữ liệu train hơn và dễ overfit; C nhỏ thì trọng số bị ép nhỏ. Nhóm dò C từ 0.01 đến 100 trên dev. Mở code: `src/models/traditional.py`, hàm `make_clf`; `src/params.py`, `LOGREG_C`.

**5. Trung bình và độ lệch chuẩn của z-score tính trên phần nào? Vì sao không tính trên cả dữ liệu?**
Tính trên phần train của từng fold, rồi áp cho phần còn lại. Tính trên cả dữ liệu thì thông tin của phần kiểm tra lọt vào bước chuẩn hóa, điểm sẽ đẹp hơn thật. Mở code: `src/models/traditional.py`, hàm `make_clf`: `StandardScaler` nằm trong `make_pipeline`, nên mỗi lần `fit` trong `cv_eval` (`src/core/cv.py`) nó chỉ thấy phần train.

**6. Nối thẳng 64 chiều màu với 3780 chiều HOG thì chuyện gì xảy ra? Vì sao chia cho căn số chiều?**
HOG có số chiều gấp gần 60 lần nên gần như quyết định toàn bộ, phần màu không còn tiếng nói. Sau z-score mỗi chiều có phương sai 1, một phần d chiều có tổng phương sai là d. Chia cho căn d thì tổng phương sai của mỗi phần bằng 1, hai phần đóng góp ngang nhau. Mở code: `src/models/traditional.py`, lớp `BlockScaler`. Số liệu so hai cách ghép: `results/luoi_chinh/table_fusion.md`.

**7. Đếm thế nào ra 1925 cấu hình?**
11 đặc trưng đơn và 30 cặp ghép (6 màu × 5 hình dạng). Đặc trưng đơn: KNN có 5 giá trị k × 2 cách bình chọn × 3 cặp độ đo và chuẩn hóa = 30, cộng 5 giá trị C của Logistic Regression = 35 cấu hình; 4 đặc trưng dạng histogram có thêm Hellinger nên 45. Tổng 7 × 35 + 4 × 45 = 425. Cặp ghép: KNN 5 × 2 × 2 = 20, cộng 5 = 25, nhân 2 cách ghép = 50; 30 × 50 = 1500. 425 + 1500 = 1925. Mở code: `src/experiments/chung/grid.py`; con số nằm ở `results/luoi_chinh/summary.json`.

**8. Hai cấu hình chênh nhau ít hơn một độ lệch chuẩn thì em kết luận gì?**
Coi như ngang nhau, không nói cái nào tốt hơn. Khi đó nhóm chọn cấu hình đơn giản hơn (ít chiều hơn, C nhỏ hơn). Trong lưới chính có 9 cấu hình nằm trong một độ lệch chuẩn so với cấu hình cao nhất. Số liệu: `results/luoi_chinh/summary.json`, `results/select_traditional/table_selected.md`.

### Khoa

**1. Ảnh 128 × 128 qua lớp tích chập 5 × 5 đầu tiên ra kích thước bao nhiêu? Lớp này có bao nhiêu tham số?**
Không đệm nên 128 − 5 + 1 = 124, ra 124 × 124 × 6. Tham số: (5 × 5 × 3 + 1) × 6 = 456. Mở code: `src/models/cnn/models.py`, hàm `a_lenet`, dòng `Conv2D(6, 5, ...)`.

**2. LeNet của em có 1.628.216 tham số, lớp nào chiếm nhiều nhất và vì sao?**
Lớp Dense(120) đầu tiên: 1.614.840 tham số, hơn 99%. Kích thước đi qua mạng: 128 → 124 → 62 → 58 → 29, nên Flatten ra 29 × 29 × 16 = 13 456 số; nối đầy đủ với 120 nơ-ron là 13 456 × 120 + 120. Mở code: `src/models/cnn/models.py`, hàm `a_lenet` và `count_params`. Số liệu: `results/cnn_so_tham_so/`.

**3. "Đóng băng" là gì, dòng code nào làm việc đó? 25.954.564 tham số được học nằm ở những lớp nào?**
Đóng băng là giữ nguyên trọng số đã học trên ImageNet, không cập nhật khi huấn luyện. Dòng `m.trainable = False` trong hàm `vgg16_features`. Phần được học là 3 lớp Dense phía sau: 25 088 × 1024 + 1024 = 25.691.136; 1024 × 256 + 256 = 262.400; 256 × 4 + 4 = 1028. Cộng lại 25.954.564. Phần tích chập đóng băng có 14.714.688 tham số. Mở code: `src/models/cnn/models.py`, hàm `vgg16_features` và `a_vgg16_head`.

**4. Vì sao VGG16 không chia 255?**
Trọng số ImageNet của VGG16 được học với ảnh thang 0 đến 255, trừ trung bình từng kênh, thứ tự kênh BGR. Muốn dùng lại trọng số thì ảnh đưa vào phải được xử lý đúng như vậy; chia 255 thì giá trị nhỏ đi 255 lần so với lúc mạng được học, đặc trưng ra sẽ sai. Mở code: `src/models/cnn/models.py`, hàm `vgg16_features`: lớp `Normalization(mean=IMAGENET_MEAN_RGB)` và dòng đảo trục kênh `w[0][:, :, ::-1, :]`.

**5. 1729 ảnh, lô 16 thì một epoch có bao nhiêu bước?**
1729 / 16 = 108.06, nên 109 bước; bước cuối chỉ có 1 ảnh.

**6. Em chọn Adam hay SGD cho từng mạng, dựa vào số liệu nào? lr 1e-2 thì chuyện gì xảy ra?**
LeNet: SGD có momentum 0.9, lr 1e-3, lô 16, macro-F1 val trung bình 3 seed là 0.9689 ± 0.0027; Adam tốt nhất là 0.9633 ± 0.0035. VGG16: Adam, lr 1e-3, lô 16, đạt 0.9910 ± 0.0016. Với lr 1e-2 mạng không học được: LeNet 64 × 64 với Adam chỉ còn 0.1723, VGG16 với SGD khoảng 0.10 đến 0.15, tức đoán gần như một lớp. Momentum là cộng thêm một phần bước cập nhật trước vào bước hiện tại để đi đều hơn. Mở code: `src/models/cnn/train.py`, hàm `sgd` và `fit_loop`. Số liệu: `results/luoi_lenet_toi_uu/`, `results/luoi_vgg16_toi_uu/`, `results/luoi_lenet_anh_lr/`.

**7. Dừng sớm theo chỉ số nào? Vì sao theo val mà không theo test?**
Theo macro-F1 trên val: sau mỗi epoch tính macro-F1 val, lưu trọng số tốt nhất, và dừng khi 10 epoch liền (LeNet) hoặc 8 epoch (VGG16) không tăng. Nếu dừng theo test thì test đã tham gia vào việc chọn mô hình, con số báo cáo trên test không còn khách quan. Mở code: `src/models/cnn/train.py`, lớp `F1Checkpoint`, hàm `on_epoch_end`.

**8. Muốn đổi từ 4 lớp thành 2 lớp thì sửa gì trong code?**
Sửa danh sách `CLASS_NAMES` trong `src/config.py` còn 2 tên và để 2 thư mục ảnh tương ứng; lớp ra của mạng là `Dense(N_CLASSES, activation="softmax")` với `N_CLASSES` ở đầu `src/models/cnn/models.py`, đổi thành 2. Hàm mất mát `sparse_categorical_crossentropy` giữ nguyên. Phần độ đo tự theo vì `compute_metrics` lấy số lớp từ `CLASS_NAMES`.

## H. Câu hỏi bổ sung ngày 23/12 (đề tài, độ đo, kết quả 100%, demo)

**1. Vì sao cần xác định giống chuối?**
Mỗi giống chuối có thành phần dinh dưỡng khác nhau. Khảo sát bốn giống ở Bangladesh (có Sagor, Champa) cho thấy lượng đạm, chất béo, carbohydrate, tro và hoạt tính chống oxy hóa của thịt quả khác nhau giữa các giống [46]. Muốn chọn chuối đúng nhu cầu ăn uống hay chế biến thì trước hết phải biết quả thuộc giống nào.

**2. Bốn giống này tiếng Việt gọi là gì, ở Việt Nam có bán không?**
"Kola" trong tiếng Bengal nghĩa là "chuối", nên có thể đọc là chuối Sagor, chuối Sabri, chuối Champa, chuối Bangla. Đây là tên giống địa phương của Bangladesh, không có tên tiếng Việt chính thức, và nhóm không tìm thấy nguồn nào nói bốn giống này được bán ở Việt Nam. Theo bài báo mô tả bộ dữ liệu [12]: Sagor là *Musa acuminata*, quả vừa đến to, chín vàng tươi; Sabri (còn gọi Malbhog, Martaman) quả ngắn đến vừa, vỏ mỏng, ngọt; Champa (Chini Champa) quả ngắn, vàng óng, vị hơi chua; Bangla quả ngắn đến vừa, rất ngọt, hay có hạt. Xét về nhóm bộ gen thì Sagor cùng nhóm AAA với chuối tiêu (chuối già) ở Việt Nam, nhưng không phải cùng một giống.

**3. Ghép đặc trưng là gì? Bỏ đi được không?**
Ghép đặc trưng là nối vector màu (histogram H-S, 64 chiều) với vector HOG (3780 chiều) thành một vector 3844 chiều rồi mới đưa vào bộ phân lớp. Nó là một mô hình thứ tư trong nhóm truyền thống, chạy song song: ba mô hình đơn (màu, cạnh, HOG) vẫn được huấn luyện và chấm riêng. Lý do làm: màu không biết hình dáng, HOG không biết màu, và thực nghiệm cho thấy ghép tốt hơn từng phần (dev: 0.9964 so với 0.9854 của histogram H-S và 0.9861 của HOG). Bỏ đi thì đồ án vẫn đủ các phương pháp của môn học, chỉ mất mô hình có điểm cao nhất và mất câu trả lời cho câu hỏi "màu và hình dạng có bù nhau không".

**4. Macro-F1 là gì, có trong bài giảng không, vì sao dùng?**
Có trong bài giảng (bài Classification, phần độ đo macro-average). Tính F1 riêng cho từng lớp rồi lấy trung bình cộng, nên mỗi giống có trọng số bằng nhau. Nhóm dùng vì dữ liệu lệch lớp: Champa có 994 ảnh, Bangla chỉ 444. Mô hình luôn đoán Champa vẫn có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Slide và báo cáo vẫn ghi cả accuracy, precision, recall, F1 và ma trận nhầm lẫn; macro-F1 là độ đo dùng để chọn mô hình.

**5. Mô hình ghép đúng 371/371 ảnh test, có đáng tin không?**
Kết quả tái lập được: tính lại đặc trưng từ ảnh gốc, học trên 2100 ảnh dev, vẫn đúng 371/371. Không thấy rò rỉ: tập test và dev không trùng file, bộ chuẩn hóa chỉ tính trên dev, và khi xáo ngẫu nhiên nhãn thì macro-F1 test rơi về mức đoán mò (khoảng 0.24). Nhưng 100% có phần may: chấm 5-fold trên dev vẫn sai 7/2100 ảnh, và khi chia lại ngẫu nhiên 20 lần thì số ảnh sai trên phần kiểm tra là từ 0 đến 3 (8 lần không sai ảnh nào). Bài toán dễ vì ảnh chụp trong điều kiện cố định và nền của mỗi giống khác nhau (chỉ nhìn bốn góc ảnh đã đạt 0.9679). Với 25 ảnh lấy từ kết quả tìm kiếm trên web (chụp cả nải, nền khác), mô hình ghép chỉ đúng 9 ảnh, LeNet đúng 5 ảnh. Vì vậy nhóm chỉ nói "đúng hết trên tập test của bộ dữ liệu", không nói mô hình hoàn hảo.

**6. Nhóm có tăng cường dữ liệu không?**
Không. Tác giả bộ dữ liệu có kèm bản đã tăng cường, nhưng nếu chia tập sau khi tăng cường thì bản biến đổi của ảnh test lọt vào train (thí nghiệm rò rỉ dữ liệu: accuracy tăng từ 0.9776 lên 0.9992 với histogram HSV + KNN). Khi huấn luyện CNN nhóm cũng không tăng cường, để mọi mô hình học trên cùng tập ảnh gốc và giữ cách huấn luyện như bài giảng.

**7. Có so với bài báo trên cùng bộ dữ liệu không?**
Có đối chiếu cách làm, không so trực tiếp con số. Bài [12] chỉ mô tả dữ liệu, không huấn luyện mô hình. Bài [13] (Ergün, 2025) dùng Vision Transformer để rút đặc trưng rồi SVM, chấm 5-fold trên bản đã tăng cường, công bố accuracy 99.70%. Cách chia đó để ảnh gốc và bản biến đổi của nó nằm ở hai phía, nên con số không so thẳng được với kết quả của nhóm (chia trên ảnh gốc).

**8. Demo chạy mô hình nào, xử lý ảnh ra sao?**
Demo có hai mô hình: LeNet và mô hình ghép (histogram H-S + HOG + Logistic Regression). Ảnh đưa vào được đổi sang RGB và resize về 256 × 256 (hàm `to_rgb256` trong `app/core.py`). Với mô hình ghép: tính histogram H-S và HOG, chuẩn hóa từng phần bằng số liệu đã lưu lúc huấn luyện, Logistic Regression cho xác suất bốn lớp. Với LeNet: resize về 128 × 128, mạng tự chia 255 rồi qua hai lần tích chập, pooling và các lớp Dense, lớp softmax cho xác suất bốn lớp. Chương trình hiện giống có xác suất cao nhất, thời gian dự đoán, và cảnh báo khi xác suất cao nhất dưới 0.6.

