### Bộ kiểm tra khó: 6 mô hình chốt (ảnh gốc resize 256×256; CNN học trên 1729 ảnh train, val 371 ảnh để dừng sớm; 4 mô hình truyền thống học lại trên train+val = 2100 ảnh; chấm trên 371 ảnh test)

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | Accuracy test | Số ảnh sai / 371 | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% |
|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 1.0000 | 0.9965 | 0.9973 | 1 | 0.1413 | 0.4690 | 0.7642 | 0.9930 | 0.2994 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9570 | 0.9641 | 0.9677 | 12 | 0.6907 | 0.9012 | 0.0850 | 0.7301 | 0.7548 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9834 | 0.9899 | 0.9919 | 3 | 0.9867 | 0.7755 | 0.4842 | 0.5051 | 0.8047 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9976 | 1.0000 | 1.0000 | 0 | 0.9973 | 0.8562 | 0.1716 | 0.9716 | 0.9587 |
| CNN | a_lenet | 0.9695 | 0.9583 | 0.9623 | 14 | 0.8834 | 0.9298 | 0.9546 | 0.8487 | 0.3890 |
| CNN | a_vgg16 | 0.9933 | 0.9933 | 0.9946 | 2 | 0.9846 | 0.9753 | 0.9815 | 0.8986 | 0.8550 |
