### Bộ phân lớp không được chọn của mỗi đặc trưng, chấm trên test để đối chiếu

| Mô hình | Đặc trưng | Bộ phân lớp | Tham số | Macro-F1 test | Accuracy test | Số ảnh sai / 371 |
|---|---|---|---|---|---|---|
| trad_color | CCV | KNN | k=1, Manhattan | 0.9976 | 0.9973 | 1 |
| trad_edge | Cạnh Roberts | Logistic Regression | C=0.1 | 0.9505 | 0.9569 | 16 |
| trad_hog | HOG | KNN | k=1, Manhattan | 0.9777 | 0.9811 | 7 |
| trad_fusion | Hist H-S + HOG | KNN | k=1, Manhattan | 0.9906 | 0.9919 | 3 |
