# Đối chiếu tài liệu tham khảo

File này trả lời ba câu cho từng tài liệu: tài liệu nói gì, nhóm lấy gì từ đó, và nó nằm ở dòng code nào.

## Cách dùng

1. Bấm link. Link PDF có sẵn số trang nên mở đúng trang; nếu trình duyệt không nhảy trang thì tự tới trang ghi trong bảng (số trang của file PDF).
2. Nhấn Ctrl+F và dán cụm chữ ở cột “Ctrl+F”. Trong file PDF, một cụm có thể bị ngắt ở cuối dòng; nếu không thấy thì tìm từ đầu tiên của cụm.
3. Bấm vào dòng code để xem phần tương ứng.

Số trong ngoặc vuông là số tài liệu ở mục 7.1 của báo cáo. Trang slide: “nộp” là `slides/bao-cao-do-an-nop.pdf` (67 trang), “đầy đủ” là `slides/bao-cao-do-an.pdf`.

## Những chỗ cần lưu ý khi kiểm

- [3] Swain, Ballard (1991), histogram màu: Link mở ra trang của Springer; phần đọc miễn phí là tóm tắt, hai cụm trên nằm trong đó.
- [4] Stricker, Orengo (1995), moment màu: Link mở ra trang của SPIE; phần đọc miễn phí là tóm tắt. Công thức xem ở tài liệu Keen ngay dưới.
- [31] Roberts (1963): Lúc kiểm (22/12/2026) máy chủ MIT báo quá tải (lỗi 429) nên chưa đọc được bản gốc. Đây là bản quét nên có thể không Ctrl+F được.
- [32] Prewitt (1970), tr. 75: Sách quét: dùng ô tìm của archive.org (biểu tượng kính lúp trong trình đọc), Ctrl+F của trình duyệt không tìm trong ảnh quét. Link mở đúng trang 75.
- [34] Marr, Hildreth (1980), Laplacian: Link mở ra trang của Royal Society; phần đọc miễn phí là tóm tắt.
- [47] Bentley (1975), K-D Tree: Mở được trên ACM; bấm vào PDF để tìm trong toàn văn.
- [48] Omohundro (1989), Ball Tree, theo scikit-learn mục 1.6.4.3: Báo cáo gốc của Omohundro ở ICSI không phản hồi lúc kiểm (22/12/2026), nên link chính trỏ tới tài liệu scikit-learn.
- [17] Bishop (2006), PRML, mục 4.3.4: Trang 229 là số trang của file PDF, số in trên sách là 209.
- [16] Gonzalez, Woods (2018), Digital Image Processing: Link là trang giới thiệu sách, không có toàn văn, nên không kiểm được bằng Ctrl+F.
- [9] LeCun và cộng sự (1998), LeNet-5, mục II.B: Lớp chữ của PDF bị lỗi phông: Ctrl+F chỉ tìm được chữ nằm trong Hình 2. Phần II.B phải đọc bằng mắt ở trang 7.
- [46] Prechelt (1998), dừng sớm, mục 2: Lớp chữ của PDF bị vỡ (nhiều từ bị tách chữ), Ctrl+F gần như không dùng được. Đọc bằng mắt mục 2 ở trang 2-3.
- [39] Sokolova, Lapalme (2009), độ đo phân lớp: ScienceDirect có thể đòi CAPTCHA. Đã mở và đọc phần miễn phí (22/12/2026): tóm tắt và định nghĩa tp, tn, fp, fn. Bảng công thức macro nằm trong bản trả phí. Công thức của bài này được kiểm qua hai bài đọc được toàn văn có trích nó: Opitz, Burst (2019), chú thích 2 ở trang 2 (mục [49] bên dưới) và Opitz (2024), mục 4.5, https://arxiv.org/pdf/2404.16958. Cả hai nói bài này tính macro-F1 bằng trung bình điều hòa của macro-precision và macro-recall, khác cách của đồ án.
- [40] Spearman (1904), tr. 79: Bản quét: dùng ô tìm của archive.org.

## Bảng tra nhanh

| Tài liệu | Phần trong đồ án | Code chính |
|---|---|---|
| [1] [Ferdaus và cộng sự (2024), BananaImageBD V2](https://data.mendeley.com/datasets/ptfscwtnyz/2) | Dữ liệu | [src/core/data.py:14](../src/core/data.py#L14) |
| [44] [BananaImageBD V1](https://data.mendeley.com/datasets/ptfscwtnyz/1) | Dữ liệu | [src/experiments/chung/data_d2.py:40](../src/experiments/chung/data_d2.py#L40) |
| [13] [Ferdaus và cộng sự (2025), Data in Brief](https://pmc.ncbi.nlm.nih.gov/articles/PMC11742353/) | Dữ liệu | [src/core/stress.py:30](../src/core/stress.py#L30) |
| [14] [Ergün (2025), Scientific Reports](https://www.nature.com/articles/s41598-025-95466-0) | Dữ liệu | [src/experiments/chung/data_d1.py:37](../src/experiments/chung/data_d1.py#L37) |
| [3] [Swain, Ballard (1991), histogram màu](https://doi.org/10.1007/BF00130487) | Đặc trưng màu | [src/features/color.py:12](../src/features/color.py#L12) |
| [4] [Stricker, Orengo (1995), moment màu](https://doi.org/10.1117/12.205308) | Đặc trưng màu | [src/features/color.py:35](../src/features/color.py#L35) |
| [4] [công thức 3 moment (Keen, 2005)](https://homepages.inf.ed.ac.uk/rbf/CVonline/LOCAL_COPIES/AV0405/KEEN/av_as2_nkeen.pdf) | Đặc trưng màu | [src/features/color.py:43](../src/features/color.py#L43) |
| [5] [Pass và cộng sự (1996), CCV, tr. 2-3](https://www.cs.cornell.edu/~rdz/Papers/PZM-MM96.pdf#page=2) | Đặc trưng màu | [src/features/color.py:77](../src/features/color.py#L77) |
| [35] [Smith (1978), HSV, tr. 3](https://alvyray.com/Papers/CG/color78.pdf#page=3) | Đặc trưng màu | [src/features/color.py:28](../src/features/color.py#L28) |
| [26] [OpenCV: đổi RGB sang HSV](https://github.com/opencv/opencv/blob/4.x/modules/imgproc/doc/colors.markdown) | Đặc trưng màu | [src/features/color.py:24](../src/features/color.py#L24) |
| [15] [MacQueen (1967), k-means](https://digicoll.lib.berkeley.edu/record/113015) | Đặc trưng màu | [src/features/color.py:50](../src/features/color.py#L50) |
| [36] [Arthur, Vassilvitskii (2007), k-means++, mục 2.2](https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf#page=3) | Đặc trưng màu | [src/features/color.py:57](../src/features/color.py#L57) |
| [26] [OpenCV: cv2.kmeans](https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_ml/py_kmeans/py_kmeans_opencv/py_kmeans_opencv.markdown) | Đặc trưng màu | [src/features/color.py:54](../src/features/color.py#L54) |
| [31] [Roberts (1963)](https://dspace.mit.edu/handle/1721.1/11589) | Đặc trưng cạnh và HOG | [src/features/edge.py:11](../src/features/edge.py#L11) |
| [31] [mặt nạ Roberts, theo HIPR2](https://homepages.inf.ed.ac.uk/rbf/HIPR2/roberts.htm) | Đặc trưng cạnh và HOG | [src/features/edge.py:11](../src/features/edge.py#L11) |
| [32] [Prewitt (1970), tr. 75](https://archive.org/details/pictureprocessin0000unse/page/75/mode/1up) | Đặc trưng cạnh và HOG | [src/features/edge.py:12](../src/features/edge.py#L12) |
| [33] [Sobel, Feldman (1968), theo HIPR2](https://homepages.inf.ed.ac.uk/rbf/HIPR2/sobel.htm) | Đặc trưng cạnh và HOG | [src/features/edge.py:13](../src/features/edge.py#L13) |
| [34] [Marr, Hildreth (1980), Laplacian](https://doi.org/10.1098/rspb.1980.0020) | Đặc trưng cạnh và HOG | [src/features/edge.py:15](../src/features/edge.py#L15) |
| [6] [Dalal, Triggs (2005), HOG, mục 3](https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf#page=2) | Đặc trưng cạnh và HOG | [src/features/hog.py:31](../src/features/hog.py#L31) |
| [6] [Dalal, Triggs (2005), HOG, mục 6.4](https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf#page=6) | Đặc trưng cạnh và HOG | [src/features/hog.py:67](../src/features/hog.py#L67) |
| [22] [scikit-image: skimage.feature.hog](https://scikit-image.org/docs/stable/api/skimage.feature.html#skimage.feature.hog) | Đặc trưng cạnh và HOG | [src/features/hog.py:91](../src/features/hog.py#L91) |
| [12] [scikit-learn: StandardScaler](https://scikit-learn.org/1.9/modules/generated/sklearn.preprocessing.StandardScaler.html) | Chuẩn hóa, KNN, Logistic Regression | [src/models/traditional.py:30](../src/models/traditional.py#L30) |
| [8] [Cover, Hart (1967), KNN](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf) | Chuẩn hóa, KNN, Logistic Regression | [src/models/traditional.py:62](../src/models/traditional.py#L62) |
| [12] [scikit-learn: KNeighborsClassifier](https://scikit-learn.org/1.9/modules/generated/sklearn.neighbors.KNeighborsClassifier.html) | Chuẩn hóa, KNN, Logistic Regression | [src/params.py:38](../src/params.py#L38) |
| [37] [Arandjelović, Zisserman (2012), Hellinger, mục 3](https://www.robots.ox.ac.uk/~vgg/publications/2012/Arandjelovic12/arandjelovic12.pdf#page=2) | Chuẩn hóa, KNN, Logistic Regression | [src/models/traditional.py:22](../src/models/traditional.py#L22) |
| [47] [Bentley (1975), K-D Tree](https://doi.org/10.1145/361002.361007) | Chuẩn hóa, KNN, Logistic Regression | [src/experiments/thaiduy/knn.py:171](../src/experiments/thaiduy/knn.py#L171) |
| [48] [Omohundro (1989), Ball Tree, theo scikit-learn mục 1.6.4.3](https://scikit-learn.org/1.9/modules/neighbors.html#ball-tree) | Chuẩn hóa, KNN, Logistic Regression | [src/experiments/thaiduy/knn.py:171](../src/experiments/thaiduy/knn.py#L171) |
| [17] [Bishop (2006), PRML, mục 4.3.4](https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf#page=229) | Chuẩn hóa, KNN, Logistic Regression | [src/models/traditional.py:66](../src/models/traditional.py#L66) |
| [12] [scikit-learn: LogisticRegression](https://scikit-learn.org/1.9/modules/generated/sklearn.linear_model.LogisticRegression.html) | Chuẩn hóa, KNN, Logistic Regression | [src/params.py:39](../src/params.py#L39) |
| [7] [Otsu (1979), mục II](https://engineering.purdue.edu/kak/computervision/ECE661.08/OTSU_paper.pdf#page=2) | Phân đoạn và thay nền | [src/core/segmentation.py:29](../src/core/segmentation.py#L29) |
| [26] [OpenCV: ngưỡng cố định, Otsu, thích nghi](https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_imgproc/py_thresholding/py_thresholding.markdown) | Phân đoạn và thay nền | [src/core/segmentation.py:22](../src/core/segmentation.py#L22) |
| [26] [OpenCV: phép mở, đóng](https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_imgproc/py_morphological_ops/py_morphological_ops.markdown) | Phân đoạn và thay nền | [src/core/segmentation.py:113](../src/core/segmentation.py#L113) |
| [16] [Gonzalez, Woods (2018), Digital Image Processing](https://www.imageprocessingplace.com/DIP-4E/dip4e_main_page.htm) | Phân đoạn và thay nền | [src/core/segmentation.py:125](../src/core/segmentation.py#L125) |
| [11] [Telea (2004), inpainting, mục 2](https://webspace.science.uu.nl/~telea001/uploads/PAPERS/JGT04/paper.pdf#page=3) | Phân đoạn và thay nền | [src/core/stress.py:18](../src/core/stress.py#L18) |
| [9] [LeCun và cộng sự (1998), LeNet-5, mục II.B](https://leon.bottou.org/publications/pdf/ieee-1998.pdf#page=7) | CNN và học chuyển giao | [src/models/cnn/models.py:21](../src/models/cnn/models.py#L21) |
| [46] [Prechelt (1998), dừng sớm, mục 2](https://page.mi.fu-berlin.de/prechelt/Biblio/stop_tricks1997.pdf#page=3) | CNN và học chuyển giao | [src/models/cnn/train.py:89](../src/models/cnn/train.py#L89) |
| [10] [Simonyan, Zisserman (2015), VGG, bảng 1](https://arxiv.org/pdf/1409.1556#page=3) | CNN và học chuyển giao | [src/models/cnn/models.py:41](../src/models/cnn/models.py#L41) |
| [19] [Deng và cộng sự (2009), ImageNet](https://wordnet.cs.princeton.edu/papers/imagenet_cvpr09.pdf) | CNN và học chuyển giao | [src/models/cnn/models.py:41](../src/models/cnn/models.py#L41) |
| [41] [Yosinski và cộng sự (2014), transfer learning, mục 1](https://arxiv.org/pdf/1411.1792#page=2) | CNN và học chuyển giao | [src/models/cnn/models.py:49](../src/models/cnn/models.py#L49) |
| [21] [Keras: tiền xử lý VGG16](https://keras.io/api/applications/vgg/vgg_preprocessing/) | CNN và học chuyển giao | [src/models/cnn/models.py:44](../src/models/cnn/models.py#L44) |
| [21] [Keras: transfer learning](https://keras.io/guides/transfer_learning/) | CNN và học chuyển giao | [src/models/cnn/models.py:49](../src/models/cnn/models.py#L49) |
| [18] [Kingma, Ba (2015), Adam, thuật toán 1](https://arxiv.org/pdf/1412.6980#page=2) | CNN và học chuyển giao | [src/models/cnn/train.py:146](../src/models/cnn/train.py#L146) |
| [45] [Polyak (1964), momentum, công thức (9)](https://hengshuaiyao.github.io/papers/polyak64.pdf#page=13) | CNN và học chuyển giao | [src/models/cnn/train.py:143](../src/models/cnn/train.py#L143) |
| [21] [Keras: SGD](https://keras.io/api/optimizers/sgd/) | CNN và học chuyển giao | [src/models/cnn/train.py:143](../src/models/cnn/train.py#L143) |
| [29] [Selvaraju và cộng sự (2017), Grad-CAM, mục 3](https://arxiv.org/pdf/1610.02391#page=4) | CNN và học chuyển giao | [app/core.py:85](../app/core.py#L85) |
| [38] [Kohavi (1995), cross-validation, mục 2.2](https://ijcai.org/proceedings/1995/0147.pdf#page=3) | Cách đánh giá | [src/core/cv.py:17](../src/core/cv.py#L17) |
| [12] [scikit-learn: Stratified K-fold](https://scikit-learn.org/1.9/modules/cross_validation.html#stratified-k-fold) | Cách đánh giá | [src/core/cv.py:19](../src/core/cv.py#L19) |
| [39] [Sokolova, Lapalme (2009), độ đo phân lớp](https://doi.org/10.1016/j.ipm.2009.03.002) | Cách đánh giá | [src/core/metrics.py:19](../src/core/metrics.py#L19) |
| [12] [scikit-learn: trung bình macro](https://scikit-learn.org/1.9/modules/model_evaluation.html#from-binary-to-multiclass-and-multilabel) | Cách đánh giá | [src/core/metrics.py:24](../src/core/metrics.py#L24) |
| [49] [Opitz, Burst (2019), hai công thức macro-F1, tr. 1-2](https://arxiv.org/pdf/1911.03347#page=1) | Cách đánh giá | [src/core/metrics.py:24](../src/core/metrics.py#L24) |
| [25] [Efron (1979), bootstrap, mục 2](https://sites.stat.washington.edu/courses/stat527/s13/readings/ann_stat1979.pdf#page=4) | Cách đánh giá | [src/experiments/chung/final_eval.py:121](../src/experiments/chung/final_eval.py#L121) |
| [40] [Spearman (1904), tr. 79](https://archive.org/details/jstor-1412159/page/79/mode/1up) | Cách đánh giá | [src/experiments/quocduy/grid.py:31](../src/experiments/quocduy/grid.py#L31) |
| [42] [SciPy: spearmanr](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html) | Cách đánh giá | [src/experiments/quocduy/grid.py:31](../src/experiments/quocduy/grid.py#L31) |
| [23] [Zauner (2010), pHash, mục 3.2.1](https://www.phash.org/docs/pubs/thesis_zauner.pdf#page=43) | Cách đánh giá | [src/experiments/chung/split_data.py:38](../src/experiments/chung/split_data.py#L38) |
| [24] [ImageHash](https://github.com/JohannesBuchner/imagehash) | Cách đánh giá | [src/experiments/chung/split_data.py:42](../src/experiments/chung/split_data.py#L42) |
| [28] [Abid và cộng sự (2019), Gradio](https://arxiv.org/abs/1906.02569) | Demo | [app/app.py:297](../app/app.py#L297) |

## Dữ liệu

### [1] Ferdaus và cộng sự (2024), BananaImageBD V2

Link: <https://data.mendeley.com/datasets/ptfscwtnyz/2>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Bangla Kola = 444` |
| cả trang web | `2,471` |
| cả trang web | `256x256` |
| cả trang web | `CC BY 4.0` |

- **Tài liệu nói:** Trang tải bộ dữ liệu bản 2: 4 giống, 2471 ảnh gốc, số ảnh từng giống, ảnh JPEG 256×256, giấy phép.
- **Nhóm dùng:** Toàn bộ ảnh của đồ án. Nhóm chỉ dùng ảnh gốc, không dùng ảnh đã tăng cường có sẵn.
- **Trong code:**
  - [src/core/data.py:14](../src/core/data.py#L14): liệt kê 2471 ảnh trong data/raw
  - [src/experiments/chung/split_data.py:26](../src/experiments/chung/split_data.py#L26): chia 1729/371/371
- **Slide:** nộp trang 4, 7, 8, 32; bản đầy đủ có thêm trang 69
- **Báo cáo:** mục 2.1, 2.3, 3.3, 5.1, 5.4, 7.2

### [44] BananaImageBD V1

Link: <https://data.mendeley.com/datasets/ptfscwtnyz/1>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `2512` |

- **Tài liệu nói:** Bản 1 của cùng bộ dữ liệu, có nhiều ảnh gốc hơn bản 2.
- **Nhóm dùng:** Thí nghiệm D2: so hai bản, tìm các ảnh chỉ có ở bản 1 và xem chúng có gần trùng ảnh bản 2 không.
- **Trong code:**
  - [src/experiments/chung/data_d2.py:40](../src/experiments/chung/data_d2.py#L40): tải bản 1 và kiểm mã băm
  - [src/experiments/chung/data_d2.py:60](../src/experiments/chung/data_d2.py#L60): so hai bản
- **Slide:** nộp trang 32; bản đầy đủ có thêm trang 69
- **Báo cáo:** mục 5.1, 5.4

### [13] Ferdaus và cộng sự (2025), Data in Brief

Link: <https://pmc.ncbi.nlm.nih.gov/articles/PMC11742353/>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `white page` |
| cả trang web | `smartphone` |
| cả trang web | `wholesale markets` |
| cả trang web | `7413 images` |

- **Tài liệu nói:** Bài báo mô tả cách chụp: cắt chuối khỏi cuống, đặt lên trang giấy trắng, dưới đèn LED trắng, chụp bằng điện thoại. Bản tăng cường có 7413 ảnh.
- **Nhóm dùng:** Căn cứ để nói ảnh có nền đơn giản, nên phải kiểm tra mô hình có dựa vào nền không (S2) và kết quả không suy rộng được ra ảnh ngoài chợ.
- **Trong code:**
  - [src/core/stress.py:30](../src/core/stress.py#L30): thay nền để kiểm tra mô hình có dựa vào nền
- **Slide:** nộp trang 32
- **Báo cáo:** mục 2.1, 2.3, 5.1, 5.5.3, 5.11, 6.3, 7.2

### [14] Ergün (2025), Scientific Reports

Link: <https://www.nature.com/articles/s41598-025-95466-0>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `5-fold cross-validation` |
| cả trang web | `augmented dataset` |
| cả trang web | `99.70%` |

- **Tài liệu nói:** Một bài báo khác trên cùng bộ dữ liệu: đặc trưng Vision Transformer và bộ phân lớp, báo 99,70%, kiểm định chéo 5 phần, trên bộ đã tăng cường.
- **Nhóm dùng:** Đem ra so sánh, và làm thí nghiệm D1 để đo ảnh tăng cường rơi vào cả hai phía thì điểm tăng bao nhiêu. Nhóm không dùng lại phương pháp của bài.
- **Trong code:**
  - [src/experiments/chung/data_d1.py:37](../src/experiments/chung/data_d1.py#L37): tạo ảnh tăng cường
  - [src/experiments/chung/data_d1.py:49](../src/experiments/chung/data_d1.py#L49): so chia theo ảnh và chia theo nhóm ảnh gốc
- **Slide:** nộp trang 4, 61
- **Báo cáo:** mục 2.3, 5.11

## Đặc trưng màu

### [3] Swain, Ballard (1991), histogram màu

Link: <https://doi.org/10.1007/BF00130487>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `color histograms of multicolored objects` |
| cả trang web | `stable object representations` |

Lưu ý khi kiểm: Link mở ra trang của Springer; phần đọc miễn phí là tóm tắt, hai cụm trên nằm trong đó.

- **Tài liệu nói:** Histogram màu là cách biểu diễn vật thể ổn định, đủ để nhận ra vật trong một tập lớn.
- **Nhóm dùng:** Ý tưởng đếm điểm ảnh theo màu rồi dùng dãy số đếm làm vector đặc trưng. Bài gốc so bằng histogram intersection; nhóm đưa histogram vào KNN và Logistic Regression.
- **Trong code:**
  - [src/features/color.py:12](../src/features/color.py#L12): mỗi kênh 32 bin, 96 chiều
  - [src/features/color.py:21](../src/features/color.py#L21): 8×8×8 = 512 chiều
  - [src/features/color.py:28](../src/features/color.py#L28): 8×8 = 64 chiều
  - [src/params.py:21](../src/params.py#L21): số bin
- **Slide:** nộp trang 11; bản đầy đủ có thêm trang 88, 89, 90, 91, 92, 93, 94, 95, 98, 99
- **Báo cáo:** mục 4.2.1

### [4] Stricker, Orengo (1995), moment màu

Link: <https://doi.org/10.1117/12.205308>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `first three moments of each color channel` |
| cả trang web | `9 floating point numbers` |

Lưu ý khi kiểm: Link mở ra trang của SPIE; phần đọc miễn phí là tóm tắt. Công thức xem ở tài liệu Keen ngay dưới.

- **Tài liệu nói:** Thay cả histogram bằng 3 moment đầu (trung bình, độ lệch chuẩn, độ lệch) của mỗi kênh: 3×3 = 9 số.
- **Nhóm dùng:** Vector 9 chiều. Nhóm tính trên HSV và dùng bộ phân lớp, không dùng hàm khoảng cách có trọng số của bài.
- **Trong code:**
  - [src/features/color.py:35](../src/features/color.py#L35): trả về 9 số
  - [src/features/color.py:43](../src/features/color.py#L43): moment 1
  - [src/features/color.py:45](../src/features/color.py#L45): moment 2
  - [src/features/color.py:46](../src/features/color.py#L46): moment 3, căn bậc ba
- **Slide:** nộp trang 11; bản đầy đủ có thêm trang 94, 95
- **Báo cáo:** mục 4.2.2, 7.2

### [4] công thức 3 moment (Keen, 2005)

Link: <https://homepages.inf.ed.ac.uk/rbf/CVonline/LOCAL_COPIES/AV0405/KEEN/av_as2_nkeen.pdf>

| Trang | Ctrl+F |
|---|---|
| 1 | `three central moments` |
| 2 | `third moments` |
| cả trang web | `Skewness` |

- **Tài liệu nói:** Viết rõ ba công thức moment màu của Stricker và Orengo.
- **Nhóm dùng:** Đúng ba công thức trong color_moments: chia cho N, và lấy căn bậc ba ở moment thứ ba.
- **Trong code:**
  - [src/features/color.py:43](../src/features/color.py#L43): trung bình
  - [src/features/color.py:45](../src/features/color.py#L45): căn bậc hai của trung bình bình phương
  - [src/features/color.py:46](../src/features/color.py#L46): căn bậc ba của trung bình lập phương
- **Slide:** nộp trang 11
- **Báo cáo:** mục 4.2.2, 7.2

### [5] Pass và cộng sự (1996), CCV, tr. 2-3

Link: <https://www.cs.cornell.edu/~rdz/Papers/PZM-MM96.pdf#page=2>

| Trang | Ctrl+F |
|---|---|
| 3 | `coherent or incoherent` |
| 3 | `local neighborhood` |
| 3 | `connected component` |
| 4 | `exceeds a` |
| 4 | `1% of the` |

- **Tài liệu nói:** Làm mờ nhẹ, gộp màu còn n mức, tìm vùng liên thông; vùng đủ lớn (hơn τ) là gắn kết, còn lại là không gắn kết. Bài dùng 64 màu và τ khoảng 1% diện tích ảnh.
- **Nhóm dùng:** Làm theo từng bước đó. Mặc định 4 mức mỗi kênh = 64 màu, τ = 1%. Sau khi dò ở L10, cấu hình cuối là 8 mức = 512 màu, τ = 0,5%, vector 1024 chiều.
- **Trong code:**
  - [src/features/color.py:77](../src/features/color.py#L77): cả thuật toán
  - [src/features/color.py:65](../src/features/color.py#L65): làm mờ 3×3
  - [src/features/color.py:66](../src/features/color.py#L66): gộp màu
  - [src/features/color.py:82](../src/features/color.py#L82): vùng liên thông 8 hướng
  - [src/features/color.py:85](../src/features/color.py#L85): so với τ
  - [src/params.py:27](../src/params.py#L27): số mức
  - [src/params.py:28](../src/params.py#L28): τ
  - [src/params.py:89](../src/params.py#L89): các mức đã dò ở L10
- **Slide:** nộp trang 11, 12; bản đầy đủ có thêm trang 94, 95, 96, 97, 168, 169
- **Báo cáo:** mục 4.2.4, 7.2

### [35] Smith (1978), HSV, tr. 3

Link: <https://alvyray.com/Papers/CG/color78.pdf#page=3>

| Trang | Ctrl+F |
|---|---|
| 3 | `hexcone model` |
| 3 | `hue, saturation, and value` |

- **Tài liệu nói:** Bài đề xuất mô hình HSV: tách sắc màu (H), độ đậm (S) và độ sáng (V).
- **Nhóm dùng:** Lý do dùng HSV: đổi độ sáng chủ yếu làm đổi V, nên có thể bỏ V (histogram H-S).
- **Trong code:**
  - [src/features/color.py:28](../src/features/color.py#L28): bỏ kênh V
  - [src/features/color.py:23](../src/features/color.py#L23): đổi sang HSV
- **Slide:** nộp trang 12; bản đầy đủ có thêm trang 90, 91
- **Báo cáo:** mục 4.2.1

### [26] OpenCV: đổi RGB sang HSV

Link: <https://github.com/opencv/opencv/blob/4.x/modules/imgproc/doc/colors.markdown>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `RGB <-> HSV` |
| cả trang web | `to fit to 0 to 255` |
| cả trang web | `H/2` |

- **Tài liệu nói:** Công thức OpenCV dùng để đổi RGB sang HSV, và lý do H được chia đôi để vừa 8 bit.
- **Nhóm dùng:** Vì thế histogram của nhóm đặt miền H là [0, 180), S và V là [0, 256).
- **Trong code:**
  - [src/features/color.py:24](../src/features/color.py#L24): miền giá trị H, S, V
  - [src/features/color.py:42](../src/features/color.py#L42): đưa H về 0-1 trước khi tính moment
- **Slide:** nộp trang 12
- **Báo cáo:** mục 4.2.7, 5.3, 5.9, 7.2

### [15] MacQueen (1967), k-means

Link: <https://digicoll.lib.berkeley.edu/record/113015>

| Trang | Ctrl+F |
|---|---|
| 1 | `k-means` |

- **Tài liệu nói:** Bài đặt tên k-means: chia N điểm thành k nhóm quanh trung bình của nhóm.
- **Nhóm dùng:** Hai chỗ: gom màu thành 3 màu chủ đạo, và gom điểm ảnh thành 2 cụm quả và nền.
- **Trong code:**
  - [src/features/color.py:50](../src/features/color.py#L50): k = 3 màu, vector 12 chiều
  - [src/core/segmentation.py:42](../src/core/segmentation.py#L42): k = 2, trên màu Lab
- **Slide:** nộp trang 17; bản đầy đủ có thêm trang 94, 95, 132, 133, 168, 169
- **Báo cáo:** mục 4.2.3, 4.4

### [36] Arthur, Vassilvitskii (2007), k-means++, mục 2.2

Link: <https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf#page=3>

| Trang | Ctrl+F |
|---|---|
| 3 | `uniformly at random` |
| cả trang web | `weighting` |

- **Tài liệu nói:** Chọn tâm đầu ngẫu nhiên, các tâm sau với xác suất tỉ lệ bình phương khoảng cách tới tâm gần nhất, để tránh khởi tạo xấu.
- **Nhóm dùng:** Dùng bản có sẵn trong OpenCV, chạy 3 lần khởi tạo và lấy lần tốt nhất.
- **Trong code:**
  - [src/features/color.py:57](../src/features/color.py#L57): cờ chọn k-means++
  - [src/core/segmentation.py:47](../src/core/segmentation.py#L47): cũng cờ đó khi phân đoạn
- **Slide:** nộp trang 12
- **Báo cáo:** mục 4.2.3

### [26] OpenCV: cv2.kmeans

Link: <https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_ml/py_kmeans/py_kmeans_opencv/py_kmeans_opencv.markdown>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `KMEANS_PP_CENTERS` |
| cả trang web | `Color Quantization` |

- **Tài liệu nói:** Cách gọi cv2.kmeans và ví dụ gộp màu của một ảnh.
- **Nhóm dùng:** Cách gọi hàm: duỗi ảnh thành (số điểm)×3, kiểu float32, rồi đọc nhãn và tâm cụm.
- **Trong code:**
  - [src/features/color.py:54](../src/features/color.py#L54): duỗi ảnh 64×64 thành 4096×3
  - [src/features/color.py:57](../src/features/color.py#L57): lời gọi
- **Slide:** nộp trang 12
- **Báo cáo:** mục 4.2.7, 5.3, 5.9, 7.2

## Đặc trưng cạnh và HOG

### [31] Roberts (1963)

Link: <https://dspace.mit.edu/handle/1721.1/11589>

Lưu ý khi kiểm: Lúc kiểm (22/12/2026) máy chủ MIT báo quá tải (lỗi 429) nên chưa đọc được bản gốc. Đây là bản quét nên có thể không Ctrl+F được.

- **Tài liệu nói:** Luận án gốc của Roberts, nơi mặt nạ 2×2 xuất hiện.
- **Nhóm dùng:** Ghi nguồn gốc của mặt nạ Roberts; số liệu của mặt nạ lấy theo HIPR2 ngay dưới.
- **Trong code:**
  - [src/features/edge.py:11](../src/features/edge.py#L11): hai mặt nạ 2×2
- **Slide:** nộp trang 13; bản đầy đủ có thêm trang 100, 101, 102
- **Báo cáo:** mục 4.2.5

### [31] mặt nạ Roberts, theo HIPR2

Link: <https://homepages.inf.ed.ac.uk/rbf/HIPR2/roberts.htm>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Roberts Cross` |
| cả trang web | `2×2 convolution kernels` |

- **Tài liệu nói:** Trình bày hai mặt nạ 2×2 xoay nhau 90° và cách tính độ lớn gradient.
- **Nhóm dùng:** Đúng hai mặt nạ đó (dấu có thể ngược, độ lớn không đổi).
- **Trong code:**
  - [src/features/edge.py:11](../src/features/edge.py#L11): hai mặt nạ
  - [src/features/edge.py:27](../src/features/edge.py#L27): độ lớn gradient
- **Slide:** nộp trang 14
- **Báo cáo:** mục 4.2.5

### [32] Prewitt (1970), tr. 75

Link: <https://archive.org/details/pictureprocessin0000unse/page/75/mode/1up>

| Trang | Ctrl+F |
|---|---|
| 75 | `Prewitt` |

Lưu ý khi kiểm: Sách quét: dùng ô tìm của archive.org (biểu tượng kính lúp trong trình đọc), Ctrl+F của trình duyệt không tìm trong ảnh quét. Link mở đúng trang 75.

- **Tài liệu nói:** Chương “Object Enhancement and Extraction”, bắt đầu ở trang 75 của sách.
- **Nhóm dùng:** Mặt nạ Prewitt 3×3.
- **Trong code:**
  - [src/features/edge.py:12](../src/features/edge.py#L12): mặt nạ
- **Slide:** nộp trang 13, 14; bản đầy đủ có thêm trang 100, 101, 102
- **Báo cáo:** mục 4.2.5, 7.3

### [33] Sobel, Feldman (1968), theo HIPR2

Link: <https://homepages.inf.ed.ac.uk/rbf/HIPR2/sobel.htm>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `3×3 convolution kernels` |

- **Tài liệu nói:** Hai mặt nạ Sobel 3×3 với trọng số 1-2-1 và công thức độ lớn, hướng gradient.
- **Nhóm dùng:** Đúng mặt nạ đó. Bài gốc 1968 là bài nói, không xuất bản, nên trỏ tới HIPR2.
- **Trong code:**
  - [src/features/edge.py:13](../src/features/edge.py#L13): mặt nạ
  - [src/params.py:33](../src/params.py#L33): toán tử mặc định
- **Slide:** nộp trang 13, 14; bản đầy đủ có thêm trang 100, 101, 102
- **Báo cáo:** mục 4.2.5, 7.3

### [34] Marr, Hildreth (1980), Laplacian

Link: <https://doi.org/10.1098/rspb.1980.0020>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `zero-crossing` |
| cả trang web | `Laplacian` |

Lưu ý khi kiểm: Link mở ra trang của Royal Society; phần đọc miễn phí là tóm tắt.

- **Tài liệu nói:** Tìm cạnh bằng đạo hàm bậc hai (Laplacian của Gauss) và điểm đổi dấu.
- **Nhóm dùng:** Chỉ lấy mặt nạ Laplacian 3×3 và trị tuyệt đối của kết quả. Nhóm không làm trơn Gauss trước và không tìm điểm đổi dấu.
- **Trong code:**
  - [src/features/edge.py:15](../src/features/edge.py#L15): mặt nạ
  - [src/features/edge.py:25](../src/features/edge.py#L25): trị tuyệt đối
- **Slide:** nộp trang 13, 14; bản đầy đủ có thêm trang 100, 101, 102
- **Báo cáo:** mục 4.2.5

### [6] Dalal, Triggs (2005), HOG, mục 3

Link: <https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf#page=2>

| Trang | Ctrl+F |
|---|---|
| 2 | `dense grid` |
| 2 | `contrast-normalize` |
| 4 | `9 orientation bins` |
| 4 | `largest norm` |
| 4 | `interpolated bilinearly` |

- **Tài liệu nói:** Mô tả hình dạng bằng histogram hướng gradient trong từng ô nhỏ, đặt trên lưới dày. Cấu hình mặc định: mặt nạ [-1, 0, 1], cell 8×8, 9 hướng 0-180°, block 2×2 cell, cửa sổ 64×128.
- **Nhóm dùng:** Giữ cấu hình đó, vector 3780 chiều. Khác bài: chỉ nội suy theo hướng, không nội suy theo vị trí; không nhân cửa sổ Gauss trong block; dùng chuẩn L2 thay cho L2-Hys; tính trên ảnh xám.
- **Trong code:**
  - [src/features/hog.py:31](../src/features/hog.py#L31): mặt nạ [-1, 0, 1]
  - [src/features/hog.py:38](../src/features/hog.py#L38): hướng không dấu 0-180°
  - [src/features/hog.py:48](../src/features/hog.py#L48): chia phiếu cho hai bin
  - [src/features/hog.py:86](../src/features/hog.py#L86): công thức số chiều: 7×15×4×9 = 3780
  - [src/params.py:34](../src/params.py#L34): tham số
- **Slide:** nộp trang 19; bản đầy đủ có thêm trang 110, 111, 112, 113, 114
- **Báo cáo:** mục 4.2.6, 7.2

### [6] Dalal, Triggs (2005), HOG, mục 6.4

Link: <https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf#page=6>

| Trang | Ctrl+F |
|---|---|
| 6 | `L2-norm` |
| 6 | `Block Normalization schemes` |

- **Tài liệu nói:** So sánh các cách chuẩn hóa block: L2, L2-Hys, L1, L1-sqrt.
- **Nhóm dùng:** Chọn L2: v / √(‖v‖² + ε²). Thí nghiệm C2 so có và không có bước này khi đổi độ sáng.
- **Trong code:**
  - [src/features/hog.py:67](../src/features/hog.py#L67): chuẩn hóa L2
  - [src/features/hog.py:61](../src/features/hog.py#L61): ghép block
- **Slide:** nộp trang 20; bản đầy đủ có thêm trang 103, 104, 105, 106, 107, 108, 109, 159, 160
- **Báo cáo:** mục 4.2.6, 7.2

### [22] scikit-image: skimage.feature.hog

Link: <https://scikit-image.org/docs/stable/api/skimage.feature.html#skimage.feature.hog>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `block_norm` |
| cả trang web | `Histogram of Oriented Gradients` |

- **Tài liệu nói:** Hàm HOG có sẵn của scikit-image.
- **Nhóm dùng:** Dùng để kiểm bản tự viết: khi tắt nội suy, hai bản cho cùng kết quả.
- **Trong code:**
  - [src/features/hog.py:91](../src/features/hog.py#L91): đoạn đối chiếu, chạy python -m src.features.hog
- **Slide:** nộp trang 20; bản đầy đủ có thêm trang 103, 104, 105, 106
- **Báo cáo:** mục 4.2.6, 5.3

## Chuẩn hóa, KNN, Logistic Regression

### [12] scikit-learn: StandardScaler

Link: <https://scikit-learn.org/1.9/modules/generated/sklearn.preprocessing.StandardScaler.html>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `removing the mean and scaling to unit variance` |

- **Tài liệu nói:** z = (x − trung bình) / độ lệch chuẩn, tính riêng từng cột đặc trưng.
- **Nhóm dùng:** Chuẩn hóa trước bộ phân lớp. Với đặc trưng ghép, chia thêm cho căn số chiều của mỗi khối.
- **Trong code:**
  - [src/models/traditional.py:30](../src/models/traditional.py#L30): đặc trưng đơn
  - [src/models/traditional.py:40](../src/models/traditional.py#L40): đặc trưng ghép
  - [src/models/traditional.py:49](../src/models/traditional.py#L49): trọng số 1/√d mỗi khối
- **Slide:** nộp trang 22; bản đầy đủ có thêm trang 126, 127
- **Báo cáo:** mục 4.2.8, 4.2.9, 4.6, 5.2, 5.3, 7.2

### [8] Cover, Hart (1967), KNN

Link: <https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf>

| Trang | Ctrl+F |
|---|---|
| 1 | `Nearest Neighbor Pattern Classification` |
| 2 | `majority` |

- **Tài liệu nói:** Gán nhãn theo hàng xóm gần nhất, hoặc theo đa số trong k hàng xóm.
- **Nhóm dùng:** Bộ phân lớp KNN, dò k = 1, 3, 5, 7, 9.
- **Trong code:**
  - [src/models/traditional.py:62](../src/models/traditional.py#L62): tạo bộ phân lớp
  - [src/params.py:37](../src/params.py#L37): các k đã dò
- **Slide:** nộp trang 15; bản đầy đủ có thêm trang 115, 116, 117, 118, 119, 120, 121, 122, 128, 129
- **Báo cáo:** mục 4.2.8

### [12] scikit-learn: KNeighborsClassifier

Link: <https://scikit-learn.org/1.9/modules/generated/sklearn.neighbors.KNeighborsClassifier.html>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `inverse of their distance` |

- **Tài liệu nói:** Ý nghĩa của weights="uniform" và weights="distance", metric, algorithm.
- **Nhóm dùng:** Hai cách bỏ phiếu và hai độ đo dùng trong lưới.
- **Trong code:**
  - [src/params.py:38](../src/params.py#L38): cách bỏ phiếu
  - [src/params.py:48](../src/params.py#L48): độ đo và chuẩn hóa
  - [src/models/traditional.py:60](../src/models/traditional.py#L60): giá trị mặc định
- **Slide:** nộp trang 16
- **Báo cáo:** mục 4.2.8, 4.2.9, 4.6, 5.2, 5.3, 7.2

### [37] Arandjelović, Zisserman (2012), Hellinger, mục 3

Link: <https://www.robots.ox.ac.uk/~vgg/publications/2012/Arandjelovic12/arandjelovic12.pdf#page=2>

| Trang | Ctrl+F |
|---|---|
| 2 | `Hellinger kernel` |
| 3 | `square root each element` |

- **Tài liệu nói:** Lấy căn từng phần tử của vector đã chia tổng, rồi dùng Euclid: kết quả tương đương so bằng Hellinger. Bài làm việc này với SIFT.
- **Nhóm dùng:** Cùng thủ thuật, áp cho histogram màu.
- **Trong code:**
  - [src/models/traditional.py:22](../src/models/traditional.py#L22): chia tổng rồi lấy căn
  - [src/models/traditional.py:34](../src/models/traditional.py#L34): đưa vào pipeline
- **Slide:** nộp trang 16; bản đầy đủ có thêm trang 118, 119, 120
- **Báo cáo:** mục 4.1, 4.2.7, 5.6.1

### [47] Bentley (1975), K-D Tree

Link: <https://doi.org/10.1145/361002.361007>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `k-d tree` |
| cả trang web | `nearest neighbor queries` |

Lưu ý khi kiểm: Mở được trên ACM; bấm vào PDF để tìm trong toàn văn.

- **Tài liệu nói:** Cây chia không gian theo từng trục để tìm láng giềng nhanh hơn vét cạn.
- **Nhóm dùng:** Thí nghiệm P4 so thời gian: vét cạn, K-D tree, Ball tree.
- **Trong code:**
  - [src/experiments/thaiduy/knn.py:171](../src/experiments/thaiduy/knn.py#L171): chọn thuật toán
- **Slide:** nộp trang 16; bản đầy đủ có thêm trang 123, 124, 125
- **Báo cáo:** mục 4.1, 4.2.8

### [48] Omohundro (1989), Ball Tree, theo scikit-learn mục 1.6.4.3

Link: <https://scikit-learn.org/1.9/modules/neighbors.html#ball-tree>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Ball Tree` |
| cả trang web | `ball tree` |

Lưu ý khi kiểm: Báo cáo gốc của Omohundro ở ICSI không phản hồi lúc kiểm (22/12/2026), nên link chính trỏ tới tài liệu scikit-learn.

- **Tài liệu nói:** Mô tả Ball tree: chia dữ liệu thành các quả cầu lồng nhau.
- **Nhóm dùng:** Cùng thí nghiệm P4.
- **Trong code:**
  - [src/experiments/thaiduy/knn.py:171](../src/experiments/thaiduy/knn.py#L171): chọn thuật toán
- **Slide:** nộp trang 16; bản đầy đủ có thêm trang 123, 124, 125
- **Báo cáo:** mục 4.1, 4.2.8

### [17] Bishop (2006), PRML, mục 4.3.4

Link: <https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf#page=229>

| Trang | Ctrl+F |
|---|---|
| 229 | `softmax transformation` |
| 229 | `Multiclass logistic regression` |

Lưu ý khi kiểm: Trang 229 là số trang của file PDF, số in trên sách là 209.

- **Tài liệu nói:** Hồi quy logistic nhiều lớp: điểm tuyến tính cho mỗi lớp, qua softmax thành xác suất.
- **Nhóm dùng:** Bộ phân lớp tuyến tính thứ hai của đồ án.
- **Trong code:**
  - [src/models/traditional.py:66](../src/models/traditional.py#L66): tạo bộ phân lớp
- **Slide:** nộp trang 21; bản đầy đủ có thêm trang 128, 129
- **Báo cáo:** mục 4.2.9, 4.6

### [12] scikit-learn: LogisticRegression

Link: <https://scikit-learn.org/1.9/modules/generated/sklearn.linear_model.LogisticRegression.html>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Inverse of regularization strength` |
| cả trang web | `multinomial loss` |

- **Tài liệu nói:** C là nghịch đảo của độ mạnh điều chuẩn: C nhỏ thì phạt mạnh.
- **Nhóm dùng:** Dò C từ 0,01 đến 100, mở rộng tới 10000 ở L4a.
- **Trong code:**
  - [src/params.py:39](../src/params.py#L39): các C đã dò
  - [src/params.py:78](../src/params.py#L78): phần mở rộng
  - [src/models/traditional.py:64](../src/models/traditional.py#L64): mặc định
- **Slide:** nộp trang 22
- **Báo cáo:** mục 4.2.8, 4.2.9, 4.6, 5.2, 5.3, 7.2

## Phân đoạn và thay nền

### [7] Otsu (1979), mục II

Link: <https://engineering.purdue.edu/kak/computervision/ECE661.08/OTSU_paper.pdf#page=2>

| Trang | Ctrl+F |
|---|---|
| 1 | `discriminant criterion` |
| 2 | `between-class variance` |

- **Tài liệu nói:** Tự chọn ngưỡng sao cho phương sai giữa hai lớp lớn nhất.
- **Nhóm dùng:** Tách quả khỏi nền. Bản được chọn chạy Otsu trên khoảng cách màu tới nền, không chạy thẳng trên ảnh xám.
- **Trong code:**
  - [src/core/segmentation.py:29](../src/core/segmentation.py#L29): Otsu trên ảnh xám
  - [src/core/segmentation.py:54](../src/core/segmentation.py#L54): Otsu trên khoảng cách màu, bản được chọn
- **Slide:** nộp trang 17, 18, 40; bản đầy đủ có thêm trang 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142
- **Báo cáo:** mục 4.1, 4.4

### [26] OpenCV: ngưỡng cố định, Otsu, thích nghi

Link: <https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_imgproc/py_thresholding/py_thresholding.markdown>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Otsu's Binarization` |
| cả trang web | `Adaptive Thresholding` |
| cả trang web | `bimodal` |

- **Tài liệu nói:** Cách gọi ngưỡng cố định, ngưỡng thích nghi, Otsu trong OpenCV.
- **Nhóm dùng:** Ba phương pháp so ở S1.
- **Trong code:**
  - [src/core/segmentation.py:22](../src/core/segmentation.py#L22): T = 127
  - [src/core/segmentation.py:36](../src/core/segmentation.py#L36): cửa sổ 51×51, trừ 5
  - [src/params.py:66](../src/params.py#L66): tham số
- **Slide:** nộp trang 17, 18; bản đầy đủ có thêm trang 132, 133
- **Báo cáo:** mục 4.2.7, 5.3, 5.9, 7.2

### [26] OpenCV: phép mở, đóng

Link: <https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_imgproc/py_morphological_ops/py_morphological_ops.markdown>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `dilation followed by erosion` |
| cả trang web | `Closing` |

- **Tài liệu nói:** Phép đóng lấp lỗ nhỏ, phép mở bỏ đốm nhỏ.
- **Nhóm dùng:** Làm sạch mặt nạ sau khi tách ngưỡng.
- **Trong code:**
  - [src/core/segmentation.py:113](../src/core/segmentation.py#L113): đóng rồi mở
  - [src/core/segmentation.py:110](../src/core/segmentation.py#L110): cả bước làm sạch
- **Slide:** nộp trang 18
- **Báo cáo:** mục 4.2.7, 5.3, 5.9, 7.2

### [16] Gonzalez, Woods (2018), Digital Image Processing

Link: <https://www.imageprocessingplace.com/DIP-4E/dip4e_main_page.htm>

Lưu ý khi kiểm: Link là trang giới thiệu sách, không có toàn văn, nên không kiểm được bằng Ctrl+F.

- **Tài liệu nói:** Sách giáo khoa: chương phân đoạn ảnh.
- **Nhóm dùng:** Khái niệm chung về phân đoạn và ngưỡng; không lấy công thức riêng.
- **Trong code:**
  - [src/core/segmentation.py:125](../src/core/segmentation.py#L125): danh sách phương pháp
- **Slide:** nộp trang 17
- **Báo cáo:** mục 4.2.5

### [11] Telea (2004), inpainting, mục 2

Link: <https://webspace.science.uu.nl/~telea001/uploads/PAPERS/JGT04/paper.pdf#page=3>

| Trang | Ctrl+F |
|---|---|
| 1 | `Fast Marching Method` |
| 2 | `weighted average` |

- **Tài liệu nói:** Lấp vùng thiếu của ảnh từ mép vào trong, mỗi điểm là trung bình có trọng số của các điểm đã biết gần đó.
- **Nhóm dùng:** Xóa quả chuối để lấy riêng phần nền, rồi ghép nền này sang ảnh khác.
- **Trong code:**
  - [src/core/stress.py:18](../src/core/stress.py#L18): xóa quả, bán kính 7
  - [src/core/stress.py:30](../src/core/stress.py#L30): ghép nền của ảnh khác lớp
  - [src/experiments/khoa/segment_cnn.py:43](../src/experiments/khoa/segment_cnn.py#L43): ảnh chỉ còn nền, dùng ở S2
- **Slide:** nộp trang 40, 57, 60; bản đầy đủ có thêm trang 134, 135, 136, 137, 138, 139, 140, 141, 142
- **Báo cáo:** mục 4.1, 5.5.4, 5.7.7, 5.9

## CNN và học chuyển giao

### [9] LeCun và cộng sự (1998), LeNet-5, mục II.B

Link: <https://leon.bottou.org/publications/pdf/ieee-1998.pdf#page=7>

| Trang | Ctrl+F |
|---|---|
| 7 | `Subsampling` |
| 7 | `6@28x28` |
| 7 | `layer 120` |

Lưu ý khi kiểm: Lớp chữ của PDF bị lỗi phông: Ctrl+F chỉ tìm được chữ nằm trong Hình 2. Phần II.B phải đọc bằng mắt ở trang 7.

- **Tài liệu nói:** Kiến trúc LeNet-5: hai lần tích chập 5×5 và giảm cỡ, rồi các lớp 120, 84 và lớp ra.
- **Nhóm dùng:** Giữ số bộ lọc 6, 16 và các lớp 120, 84. Khác bài: ảnh màu 128×128×3 thay cho 32×32×1, ReLU thay cho tanh, max pooling thay cho lấy mẫu giảm, softmax 4 lớp. Tổng 1.628.216 tham số.
- **Trong code:**
  - [src/models/cnn/models.py:21](../src/models/cnn/models.py#L21): cả mạng
  - [src/models/cnn/models.py:26](../src/models/cnn/models.py#L26): 6 bộ lọc 5×5
  - [src/models/cnn/models.py:28](../src/models/cnn/models.py#L28): 16 bộ lọc 5×5
  - [src/models/cnn/models.py:31](../src/models/cnn/models.py#L31): lớp 120
- **Slide:** nộp trang 26, 27; bản đầy đủ có thêm trang 143, 144, 145, 148, 149, 170
- **Báo cáo:** mục 4.3.1

### [46] Prechelt (1998), dừng sớm, mục 2

Link: <https://page.mi.fu-berlin.de/prechelt/Biblio/stop_tricks1997.pdf#page=3>

Lưu ý khi kiểm: Lớp chữ của PDF bị vỡ (nhiều từ bị tách chữ), Ctrl+F gần như không dùng được. Đọc bằng mắt mục 2 ở trang 2-3.

- **Tài liệu nói:** Dừng huấn luyện khi sai số trên tập kiểm định không giảm nữa, và so các tiêu chuẩn dừng.
- **Nhóm dùng:** Dừng khi macro-F1 trên val không tăng sau `patience` epoch, giữ trọng số tốt nhất. Quy tắc patience đơn giản hơn các tiêu chuẩn trong bài.
- **Trong code:**
  - [src/models/cnn/train.py:89](../src/models/cnn/train.py#L89): theo dõi macro-F1
  - [src/models/cnn/train.py:122](../src/models/cnn/train.py#L122): điều kiện dừng
  - [src/params.py:54](../src/params.py#L54): patience 10 và 8
- **Slide:** nộp trang 27, 52
- **Báo cáo:** mục 4.1, 4.3.3

### [10] Simonyan, Zisserman (2015), VGG, bảng 1

Link: <https://arxiv.org/pdf/1409.1556#page=3>

| Trang | Ctrl+F |
|---|---|
| 2 | `224 × 224` |
| 2 | `subtracting the mean RGB value` |
| 3 | `maxpool` |

- **Tài liệu nói:** Mạng sâu chỉ dùng bộ lọc 3×3. Bảng 1, cột D là VGG16. Tiền xử lý duy nhất là trừ trung bình RGB.
- **Nhóm dùng:** Dùng phần tích chập của VGG16, bỏ các lớp cuối 1000 lớp, thay bằng Dense 1024, 256, 4.
- **Trong code:**
  - [src/models/cnn/models.py:41](../src/models/cnn/models.py#L41): nạp phần tích chập
  - [src/models/cnn/models.py:53](../src/models/cnn/models.py#L53): đầu phân lớp mới
- **Slide:** nộp trang 28, 29, 55; bản đầy đủ có thêm trang 143, 144, 145, 148, 149, 166, 167, 171
- **Báo cáo:** mục 4.3.2

### [19] Deng và cộng sự (2009), ImageNet

Link: <https://wordnet.cs.princeton.edu/papers/imagenet_cvpr09.pdf>

| Trang | Ctrl+F |
|---|---|
| 1 | `3.2 million images` |
| 1 | `WordNet` |

- **Tài liệu nói:** Bộ ảnh lớn dùng để huấn luyện sẵn các mạng.
- **Nhóm dùng:** Trọng số huấn luyện sẵn của VGG16. Trọng số đó học trên tập con 1000 lớp của cuộc thi ILSVRC, không phải trên cả 3,2 triệu ảnh nêu trong bài 2009.
- **Trong code:**
  - [src/models/cnn/models.py:41](../src/models/cnn/models.py#L41): nạp trọng số
- **Slide:** nộp trang 28, 55; bản đầy đủ có thêm trang 148, 149, 166, 167
- **Báo cáo:** mục 4.3.2

### [41] Yosinski và cộng sự (2014), transfer learning, mục 1

Link: <https://arxiv.org/pdf/1411.1792#page=2>

| Trang | Ctrl+F |
|---|---|
| 2 | `left frozen` |
| 1 | `general` |

- **Tài liệu nói:** Lớp đầu học đặc trưng chung, lớp sau chuyên biệt dần. Tập đích nhỏ thì nên giữ nguyên (đóng băng) các lớp chuyển sang.
- **Nhóm dùng:** Lý do đóng băng toàn bộ phần tích chập: nhóm chỉ có 1729 ảnh huấn luyện.
- **Trong code:**
  - [src/models/cnn/models.py:49](../src/models/cnn/models.py#L49): đóng băng
  - [src/models/cnn/train.py:65](../src/models/cnn/train.py#L65): tính đặc trưng một lần rồi chỉ huấn luyện phần đầu
- **Slide:** nộp trang 28
- **Báo cáo:** mục 4.3.2

### [21] Keras: tiền xử lý VGG16

Link: <https://keras.io/api/applications/vgg/vgg_preprocessing/>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `RGB to BGR` |
| cả trang web | `zero-centered` |
| cả trang web | `without scaling` |

- **Tài liệu nói:** Tiền xử lý cho VGG16: đổi RGB sang BGR, trừ trung bình ImageNet, không chia 255.
- **Nhóm dùng:** Cùng kết quả bằng cách khác: đảo kênh của bộ lọc đầu tiên thay vì đảo kênh của ảnh.
- **Trong code:**
  - [src/models/cnn/models.py:44](../src/models/cnn/models.py#L44): đảo kênh bộ lọc đầu
  - [src/models/cnn/models.py:47](../src/models/cnn/models.py#L47): trừ trung bình
  - [src/params.py:58](../src/params.py#L58): 123,68; 116,779; 103,939
- **Slide:** nộp trang 29
- **Báo cáo:** mục 4.3.2, 4.3.3, 5.3, 7.2

### [21] Keras: transfer learning

Link: <https://keras.io/guides/transfer_learning/>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Freeze` |
| cả trang web | `trainable = False` |

- **Tài liệu nói:** Quy trình học chuyển giao của Keras: lấy lớp có sẵn, đóng băng, thêm lớp mới, huấn luyện lớp mới.
- **Nhóm dùng:** Đúng quy trình đó, dừng trước bước tinh chỉnh (fine-tuning).
- **Trong code:**
  - [src/models/cnn/models.py:49](../src/models/cnn/models.py#L49): đóng băng
  - [src/models/cnn/models.py:53](../src/models/cnn/models.py#L53): lớp mới
- **Slide:** nộp trang 29
- **Báo cáo:** mục 4.3.2, 4.3.3, 5.3, 7.2

### [18] Kingma, Ba (2015), Adam, thuật toán 1

Link: <https://arxiv.org/pdf/1412.6980#page=2>

| Trang | Ctrl+F |
|---|---|
| 1 | `adaptive estimates` |
| 2 | `Algorithm 1` |
| 2 | `0.999` |

- **Tài liệu nói:** Thuật toán Adam và các giá trị mặc định α = 0,001; β₁ = 0,9; β₂ = 0,999.
- **Nhóm dùng:** Bộ tối ưu cho a_vgg16, và là một phía so sánh ở L13, L14.
- **Trong code:**
  - [src/models/cnn/train.py:146](../src/models/cnn/train.py#L146): chọn bộ tối ưu
  - [src/params.py:91](../src/params.py#L91): các bộ tối ưu đã so
- **Slide:** nộp trang 49, 50, 51; bản đầy đủ có thêm trang 170, 171, 172, 173
- **Báo cáo:** mục 4.1, 4.3.3

### [45] Polyak (1964), momentum, công thức (9)

Link: <https://hengshuaiyao.github.io/papers/polyak64.pdf#page=13>

| Trang | Ctrl+F |
|---|---|
| 13 | `two-step methods` |

- **Tài liệu nói:** Thêm quán tính vào bước cập nhật: công thức (9).
- **Nhóm dùng:** SGD momentum 0,9, là bộ tối ưu được chọn cho a_lenet.
- **Trong code:**
  - [src/models/cnn/train.py:143](../src/models/cnn/train.py#L143): momentum 0,9
  - [src/params.py:63](../src/params.py#L63): biến thể cuối
- **Slide:** nộp trang 50, 51; bản đầy đủ có thêm trang 172, 173
- **Báo cáo:** mục 4.1, 4.3.3

### [21] Keras: SGD

Link: <https://keras.io/api/optimizers/sgd/>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `velocity = momentum * velocity` |

- **Tài liệu nói:** Công thức cập nhật mà Keras dùng thật.
- **Nhóm dùng:** Cách tính chính xác trong code khi chọn SGD.
- **Trong code:**
  - [src/models/cnn/train.py:143](../src/models/cnn/train.py#L143): lời gọi
- **Slide:** nộp trang 50
- **Báo cáo:** mục 4.3.2, 4.3.3, 5.3, 7.2

### [29] Selvaraju và cộng sự (2017), Grad-CAM, mục 3

Link: <https://arxiv.org/pdf/1610.02391#page=4>

| Trang | Ctrl+F |
|---|---|
| 4 | `before the softmax` |
| 4 | `last convolutional` |
| 5 | `linear combination` |

- **Tài liệu nói:** Trọng số mỗi kênh là trung bình gradient của điểm lớp; cộng các kênh theo trọng số rồi qua ReLU.
- **Nhóm dùng:** Tự cài đúng ba bước đó, tính trên lớp tích chập cuối của a_lenet, dùng điểm trước softmax.
- **Trong code:**
  - [app/core.py:85](../app/core.py#L85): cả thuật toán
  - [app/core.py:109](../app/core.py#L109): điểm trước softmax
  - [app/core.py:111](../app/core.py#L111): trọng số α, công thức (1)
  - [app/core.py:112](../app/core.py#L112): tổng có trọng số rồi ReLU, công thức (2)
- **Slide:** nộp trang 57, 62
- **Báo cáo:** mục 4.1, 4.3.4, 5.10, 7.2

## Cách đánh giá

### [38] Kohavi (1995), cross-validation, mục 2.2

Link: <https://ijcai.org/proceedings/1995/0147.pdf#page=3>

| Trang | Ctrl+F |
|---|---|
| 1 | `ten-fold` |
| 2 | `2.2 Cross-Validation` |
| 3 | `folds are stratified` |

- **Tài liệu nói:** Định nghĩa kiểm định chéo k phần, có và không phân tầng. Bài khuyên dùng 10 phần phân tầng để chọn mô hình.
- **Nhóm dùng:** Nhóm dùng phân tầng nhưng 5 phần, để bớt thời gian chạy lưới. Đây là chỗ khác khuyến nghị của bài.
- **Trong code:**
  - [src/core/cv.py:17](../src/core/cv.py#L17): chia 5 phần phân tầng
  - [src/params.py:17](../src/params.py#L17): số phần
- **Slide:** nộp trang 25, 33
- **Báo cáo:** mục 4.6

### [12] scikit-learn: Stratified K-fold

Link: <https://scikit-learn.org/1.9/modules/cross_validation.html#stratified-k-fold>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Stratified K-fold` |

- **Tài liệu nói:** StratifiedKFold giữ tỉ lệ lớp trong mỗi phần.
- **Nhóm dùng:** Hàm được gọi.
- **Trong code:**
  - [src/core/cv.py:19](../src/core/cv.py#L19): lời gọi
  - [src/core/cv.py:39](../src/core/cv.py#L39): mỗi lượt tạo và học lại cả bước chuẩn hóa
- **Slide:** nộp trang 25, 33
- **Báo cáo:** mục 4.2.8, 4.2.9, 4.6, 5.2, 5.3, 7.2

### [39] Sokolova, Lapalme (2009), độ đo phân lớp

Link: <https://doi.org/10.1016/j.ipm.2009.03.002>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `twenty four performance measures` |
| cả trang web | `number of correctly recognized class examples (true positives)` |

Lưu ý khi kiểm: ScienceDirect có thể đòi CAPTCHA. Đã mở và đọc phần miễn phí (22/12/2026): tóm tắt và định nghĩa tp, tn, fp, fn. Bảng công thức macro nằm trong bản trả phí. Công thức của bài này được kiểm qua hai bài đọc được toàn văn có trích nó: Opitz, Burst (2019), chú thích 2 ở trang 2 (mục [49] bên dưới) và Opitz (2024), mục 4.5, https://arxiv.org/pdf/2404.16958. Cả hai nói bài này tính macro-F1 bằng trung bình điều hòa của macro-precision và macro-recall, khác cách của đồ án.

- **Tài liệu nói:** Phân tích 24 độ đo cho phân lớp nhị phân, nhiều lớp, đa nhãn và phân cấp, tính từ số đếm tp, tn, fp, fn.
- **Nhóm dùng:** Tổng quan các độ đo. Riêng macro-F1, đồ án tính theo scikit-learn (trung bình cộng F1 từng lớp), không theo công thức của bài này.
- **Trong code:**
  - [src/core/metrics.py:19](../src/core/metrics.py#L19): mọi độ đo
- **Slide:** nộp trang 34; bản đầy đủ có thêm trang 130, 131
- **Báo cáo:** mục 5.2

### [12] scikit-learn: trung bình macro

Link: <https://scikit-learn.org/1.9/modules/model_evaluation.html#from-binary-to-multiclass-and-multilabel>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `giving equal weight to each class` |

- **Tài liệu nói:** macro: tính riêng từng lớp rồi lấy trung bình, mỗi lớp nặng như nhau.
- **Nhóm dùng:** Độ đo chính của đồ án là macro-F1, vì Champa nhiều ảnh hơn hẳn các giống khác.
- **Trong code:**
  - [src/core/metrics.py:24](../src/core/metrics.py#L24): tính macro-F1
- **Slide:** nộp trang 34
- **Báo cáo:** mục 4.2.8, 4.2.9, 4.6, 5.2, 5.3, 7.2

### [49] Opitz, Burst (2019), hai công thức macro-F1, tr. 1-2

Link: <https://arxiv.org/pdf/1911.03347#page=1>

| Trang | Ctrl+F |
|---|---|
| 1 | `Averaged F1: arithmetic mean over harmonic means` |
| 2 | `F1 of averages: harmonic mean over arithmetic means` |
| 5 | `we recommend evaluating classifiers` |

- **Tài liệu nói:** Có hai công thức cùng tên macro-F1: (1) trung bình cộng của F1 từng lớp; (2) trung bình điều hòa của macro-precision và macro-recall. Hai cách có thể lệch nhau và đổi thứ hạng; bài khuyên dùng cách (1).
- **Nhóm dùng:** Dùng cách (1). Trên 6 mô hình cuối, hai cách chênh nhiều nhất 0.0013 và cho cùng thứ hạng.
- **Trong code:**
  - [src/core/metrics.py:24](../src/core/metrics.py#L24): cách (1): average="macro"
  - [src/core/metrics.py:25](../src/core/metrics.py#L25): macro-precision, macro-recall để tính cách (2) khi cần
- **Slide:** nộp trang 34
- **Báo cáo:** mục 5.2

### [25] Efron (1979), bootstrap, mục 2

Link: <https://sites.stat.washington.edu/courses/stat527/s13/readings/ann_stat1979.pdf#page=4>

| Trang | Ctrl+F |
|---|---|
| 4 | `bootstrap sample` |
| 4 | `with replacement` |

- **Tài liệu nói:** Lấy mẫu lại có hoàn lại từ chính mẫu đang có để ước lượng độ dao động của một thống kê.
- **Nhóm dùng:** Khoảng tin cậy 95% của điểm test: 2000 lần lấy lại, lấy phân vị 2,5% và 97,5%. Cách lấy phân vị không nằm trong mục 2 của bài.
- **Trong code:**
  - [src/experiments/chung/final_eval.py:121](../src/experiments/chung/final_eval.py#L121): cả thuật toán
  - [src/experiments/chung/final_eval.py:125](../src/experiments/chung/final_eval.py#L125): lấy mẫu có hoàn lại
  - [src/params.py:74](../src/params.py#L74): 2000 lần
- **Slide:** nộp trang 34
- **Báo cáo:** mục 4.1, 5.2, 5.8

### [40] Spearman (1904), tr. 79

Link: <https://archive.org/details/jstor-1412159/page/79/mode/1up>

| Trang | Ctrl+F |
|---|---|
| 79 | `Comparison by rank` |

Lưu ý khi kiểm: Bản quét: dùng ô tìm của archive.org.

- **Tài liệu nói:** Đo mức liên quan giữa hai dãy bằng thứ hạng.
- **Nhóm dùng:** L3: xếp hạng cấu hình theo kiểm định chéo và theo test có giống nhau không.
- **Trong code:**
  - [src/experiments/quocduy/grid.py:31](../src/experiments/quocduy/grid.py#L31): tính ρ
- **Slide:** nộp trang 45; bản đầy đủ có thêm trang 79, 80
- **Báo cáo:** mục 5.6.5

### [42] SciPy: spearmanr

Link: <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Spearman correlation coefficient` |
| cả trang web | `nonparametric measure` |

- **Tài liệu nói:** Hàm spearmanr.
- **Nhóm dùng:** Hàm được gọi.
- **Trong code:**
  - [src/experiments/quocduy/grid.py:31](../src/experiments/quocduy/grid.py#L31): lời gọi
- **Slide:** nộp trang 45; bản đầy đủ có thêm trang 79, 80
- **Báo cáo:** mục 5.3, 5.6.5

### [23] Zauner (2010), pHash, mục 3.2.1

Link: <https://www.phash.org/docs/pubs/thesis_zauner.pdf#page=43>

| Trang | Ctrl+F |
|---|---|
| 42 | `DCT Based Hash` |
| 43 | `32x32` |
| 43 | `median` |
| 43 | `hamming distance` |

- **Tài liệu nói:** Mã băm cảm nhận: thu nhỏ 32×32, biến đổi DCT, giữ 8×8 hệ số tần số thấp, so với trung vị để được 64 bit.
- **Nhóm dùng:** D1, D2: tìm ảnh gần trùng bằng số bit khác nhau.
- **Trong code:**
  - [src/experiments/chung/split_data.py:38](../src/experiments/chung/split_data.py#L38): 64 bit mỗi ảnh
  - [src/experiments/chung/split_data.py:46](../src/experiments/chung/split_data.py#L46): đếm số bit khác nhau
- **Slide:** nộp trang không có; bản đầy đủ có thêm trang 85, 86, 87
- **Báo cáo:** mục 5.1, 5.8

### [24] ImageHash

Link: <https://github.com/JohannesBuchner/imagehash>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `phash` |
| cả trang web | `perceptual hashing` |

- **Tài liệu nói:** Thư viện Python tính pHash.
- **Nhóm dùng:** Hàm được gọi, hash_size = 8.
- **Trong code:**
  - [src/experiments/chung/split_data.py:42](../src/experiments/chung/split_data.py#L42): lời gọi
- **Slide:** nộp trang không có; bản đầy đủ có thêm trang 69, 85, 86, 87
- **Báo cáo:** mục 5.1, 5.8

## Demo

### [28] Abid và cộng sự (2019), Gradio

Link: <https://arxiv.org/abs/1906.02569>

| Trang | Ctrl+F |
|---|---|
| cả trang web | `Gradio` |

- **Tài liệu nói:** Thư viện làm giao diện web cho mô hình học máy.
- **Nhóm dùng:** Trang demo.
- **Trong code:**
  - [app/app.py:297](../app/app.py#L297): dựng giao diện
- **Slide:** nộp trang 62
- **Báo cáo:** mục 5.3, 5.10, 7.2

## Tài liệu chỉ có trong báo cáo

Đây là công cụ và bài giảng, không có một đoạn riêng để đối chiếu.

- [2] Bài giảng CS231: khung kiến thức của mọi phương pháp. Tài liệu nội bộ của môn, không có link công khai. Báo cáo: mục 2.3, 4.1, 4.2.1, 4.2.2, 4.2.3, 4.2.4, 4.2.5, 4.2.6, 4.2.8, 4.2.9, 4.3.1, 4.3.2, 4.3.3, 4.4, 5.2, 5.7.1, 7.2.
- [20] TensorFlow: thư viện chạy CNN. Code: `src/models/cnn/train.py`. Link: <https://www.usenix.org/conference/osdi16/technical-sessions/presentation/abadi>. Báo cáo: mục 4.3.3, 5.3.
- [27] Matplotlib: vẽ mọi biểu đồ. Code: `src/core/report_utils.py`. Link: <https://matplotlib.org/stable/project/citing.html>. Báo cáo: mục 5.3.
- [30] NumPy: tính toán mảng, dùng ở mọi file đặc trưng. Link: <https://www.nature.com/articles/s41586-020-2649-2>. Báo cáo: mục 5.3.
- [43] pandas: đọc và ghi bảng. Code: `src/core/data.py`. Link: <https://proceedings.scipy.org/articles/Majora-92bf1922-00a>. Báo cáo: mục 5.3.
