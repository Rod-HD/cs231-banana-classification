"""Tài liệu tham khảo in ở góc dưới bên phải mỗi slide (trường links): bảng tài liệu REFS; slide khai khóa ở trường refs
(slide phụ lục tự sinh lấy khóa từ APPENDIX, xem appendix._exp_slides).

Số [k] đọc từ mục 7.1 của report/report_template.md (helpers.ref) nên slide và báo cáo luôn cùng số.
"""
from __future__ import annotations

from .helpers import ref

# khóa: (chữ để tìm mục trong 7.1, nhãn trên slide, link).
# Link kiểm bằng trình duyệt ngày 23/12/2026 (nutrition, d2l: kiểm cùng ngày, đợt sau): mọi link mở đúng tài liệu, trừ marr, kdtree (trang xác minh bảo mật), roberts (máy chủ quá tải); slide chính không dùng 3 khóa này.
# Link trỏ thẳng tới trang của bản đọc được miễn phí khi bản chính thức bị khóa; mục 7.1 của báo cáo ghi cả DOI chính thức.
REFS = {
    "data": ("ptfscwtnyz.2", "Ferdaus và cộng sự (2024), BananaImageBD V2", "https://data.mendeley.com/datasets/ptfscwtnyz/2"),
    "data-v1": ("ptfscwtnyz.1", "BananaImageBD V1", "https://data.mendeley.com/datasets/ptfscwtnyz/1"),
    "data-paper": ("Data in Brief", "Ferdaus và cộng sự (2025), Data in Brief", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11742353/"),
    "nutrition": ("Sad, A. A.", "Sad và cộng sự (2018), thành phần dinh dưỡng của các giống chuối", "https://doi.org/10.7455/ijfs/7.2.2018.a8"),
    "d2l": ("Zhang, A.", "hình: Zhang và cộng sự (2023), Dive into Deep Learning, CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:LeNet-5_architecture.svg"),
    "ergun": ("Ergün", "Ergün (2025), Scientific Reports", "https://www.nature.com/articles/s41598-025-95466-0"),
    "swain": ("Swain", "Swain, Ballard (1991), histogram màu", "https://doi.org/10.1007/BF00130487"),
    "stricker": ("Stricker", "Stricker, Orengo (1995), moment màu", "https://doi.org/10.1117/12.205308"),
    "moments": ("Stricker", "công thức 3 moment (Keen, 2005)", "https://homepages.inf.ed.ac.uk/rbf/CVonline/LOCAL_COPIES/AV0405/KEEN/av_as2_nkeen.pdf"),
    "ccv": ("Pass, G.", "Pass và cộng sự (1996), CCV, tr. 2-3", "https://www.cs.cornell.edu/~rdz/Papers/PZM-MM96.pdf#page=2"),
    "hsv": ("Smith, A. R.", "Smith (1978), HSV, tr. 3", "https://alvyray.com/Papers/CG/color78.pdf#page=3"),
    "cv-hsv": ("Bradski", "OpenCV: đổi RGB sang HSV", "https://github.com/opencv/opencv/blob/4.x/modules/imgproc/doc/colors.markdown"),
    "kmeans": ("MacQueen", "MacQueen (1967), k-means", "https://digicoll.lib.berkeley.edu/record/113015"),
    "kmeans++": ("Arthur, D.", "Arthur, Vassilvitskii (2007), k-means++, mục 2.2", "https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf#page=3"),
    "cv-kmeans": ("Bradski", "OpenCV: cv2.kmeans", "https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_ml/py_kmeans/py_kmeans_opencv/py_kmeans_opencv.markdown"),
    "roberts": ("Roberts, L. G.", "Roberts (1963)", "https://dspace.mit.edu/handle/1721.1/11589"),
    "hipr-roberts": ("Roberts, L. G.", "mặt nạ Roberts, theo HIPR2", "https://homepages.inf.ed.ac.uk/rbf/HIPR2/roberts.htm"),
    "prewitt": ("Prewitt", "Prewitt (1970), tr. 75", "https://archive.org/details/pictureprocessin0000unse/page/75/mode/1up"),
    "sobel": ("Sobel, I.", "Sobel, Feldman (1968), theo HIPR2", "https://homepages.inf.ed.ac.uk/rbf/HIPR2/sobel.htm"),
    "marr": ("Marr, D.", "Marr, Hildreth (1980), Laplacian", "https://doi.org/10.1098/rspb.1980.0020"),
    "knn": ("Cover, T.", "Cover, Hart (1967), KNN", "https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf"),
    "sk-knn": ("Pedregosa", "scikit-learn: KNeighborsClassifier", "https://scikit-learn.org/1.9/modules/generated/sklearn.neighbors.KNeighborsClassifier.html"),
    "hellinger": ("Arandjelović", "Arandjelović, Zisserman (2012), Hellinger, mục 3", "https://www.robots.ox.ac.uk/~vgg/publications/2012/Arandjelovic12/arandjelovic12.pdf#page=2"),
    "kdtree": ("Bentley", "Bentley (1975), K-D Tree", "https://doi.org/10.1145/361002.361007"),
    "balltree": ("Omohundro", "Omohundro (1989), Ball Tree, theo scikit-learn mục 1.6.4.3", "https://scikit-learn.org/1.9/modules/neighbors.html#ball-tree"),
    "otsu": ("Otsu", "Otsu (1979), mục II", "https://engineering.purdue.edu/kak/computervision/ECE661.08/OTSU_paper.pdf#page=2"),
    "cv-thresh": ("Bradski", "OpenCV: ngưỡng cố định, Otsu, thích nghi", "https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_imgproc/py_thresholding/py_thresholding.markdown"),
    "cv-morph": ("Bradski", "OpenCV: phép mở, đóng", "https://github.com/opencv/opencv/blob/4.x/doc/py_tutorials/py_imgproc/py_morphological_ops/py_morphological_ops.markdown"),
    "dip": ("Gonzalez", "Gonzalez, Woods (2018), Digital Image Processing", "https://www.imageprocessingplace.com/DIP-4E/dip4e_main_page.htm"),
    "hog": ("Dalal", "Dalal, Triggs (2005), HOG, mục 3", "https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf#page=2"),
    "hog-block": ("Dalal", "Dalal, Triggs (2005), HOG, mục 6.4", "https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf#page=6"),
    "skimage": ("van der Walt", "scikit-image: skimage.feature.hog", "https://scikit-image.org/docs/stable/api/skimage.feature.html#skimage.feature.hog"),
    "bishop": ("Bishop", "Bishop (2006), PRML, mục 4.3.4", "https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf#page=229"),
    "sk-logreg": ("Pedregosa", "scikit-learn: LogisticRegression", "https://scikit-learn.org/1.9/modules/generated/sklearn.linear_model.LogisticRegression.html"),
    "sk-scaler": ("Pedregosa", "scikit-learn: StandardScaler", "https://scikit-learn.org/1.9/modules/generated/sklearn.preprocessing.StandardScaler.html"),
    "kohavi": ("Kohavi", "Kohavi (1995), cross-validation, mục 2.2", "https://ijcai.org/proceedings/1995/0147.pdf#page=3"),
    "sk-cv": ("Pedregosa", "scikit-learn: Stratified K-fold", "https://scikit-learn.org/1.9/modules/cross_validation.html#stratified-k-fold"),
    "metrics": ("Sokolova", "Sokolova, Lapalme (2009), độ đo phân lớp", "https://doi.org/10.1016/j.ipm.2009.03.002"),
    "sk-macro": ("Pedregosa", "scikit-learn: trung bình macro", "https://scikit-learn.org/1.9/modules/model_evaluation.html#from-binary-to-multiclass-and-multilabel"),
    "macro-f1": ("Opitz", "Opitz, Burst (2019), hai công thức macro-F1, tr. 1-2", "https://arxiv.org/pdf/1911.03347#page=1"),
    "phash": ("Zauner", "Zauner (2010), pHash, mục 3.2.1", "https://www.phash.org/docs/pubs/thesis_zauner.pdf#page=43"),
    "imagehash": ("ImageHash", "ImageHash", "https://github.com/JohannesBuchner/imagehash"),
    "lenet": ("LeCun", "LeCun và cộng sự (1998), LeNet-5, mục II.B", "https://leon.bottou.org/publications/pdf/ieee-1998.pdf#page=7"),
    "vgg": ("Simonyan", "Simonyan, Zisserman (2015), VGG, bảng 1", "https://arxiv.org/pdf/1409.1556#page=3"),
    "imagenet": ("Deng, J.", "Deng và cộng sự (2009), ImageNet", "https://wordnet.cs.princeton.edu/papers/imagenet_cvpr09.pdf"),
    "transfer": ("Yosinski", "Yosinski và cộng sự (2014), transfer learning, mục 1", "https://arxiv.org/pdf/1411.1792#page=2"),
    "adam": ("Kingma", "Kingma, Ba (2015), Adam, thuật toán 1", "https://arxiv.org/pdf/1412.6980#page=2"),
    "momentum": ("Polyak", "Polyak (1964), momentum, công thức (9)", "https://hengshuaiyao.github.io/papers/polyak64.pdf#page=13"),
    "keras-sgd": ("Keras Applications", "Keras: SGD", "https://keras.io/api/optimizers/sgd/"),
    "earlystop": ("Prechelt", "Prechelt (1998), dừng sớm", "https://link.springer.com/chapter/10.1007/3-540-49430-8_3"),
    "gradcam": ("Selvaraju", "Selvaraju và cộng sự (2017), Grad-CAM, mục 3", "https://arxiv.org/pdf/1610.02391#page=4"),
    "gradio": ("Gradio", "Abid và cộng sự (2019), Gradio", "https://arxiv.org/abs/1906.02569"),
    "keras-vgg": ("Keras Applications", "Keras: tiền xử lý VGG16", "https://keras.io/api/applications/vgg/vgg_preprocessing/"),
    "keras-transfer": ("Keras Applications", "Keras: transfer learning", "https://keras.io/guides/transfer_learning/"),
}

# phụ lục tự sinh: mã thí nghiệm → khóa tài liệu
APPENDIX = {
    "ro_ri_du_lieu": "phash imagehash", "mau_xao_tron": "swain", "mau_do_sang": "swain hsv", "mau_so_bin": "swain",
    "mau_so_sanh": "swain stricker ccv kmeans", "mau_ccv": "ccv", "mau_anh_xam": "swain", "canh_nhieu": "hipr-roberts prewitt sobel marr", "hog_do_sang": "hog-block skimage", "hog_tham_so": "hog-block", "hog_che_khuat": "hog", "ghep_mau_hog": "hog",
    "knn_binh_chon": "knn", "thoi_gian_phan_lop": "sk-scaler", "logreg_so_knn": "bishop knn", "lech_lop": "metrics",
    "tach_nen": "otsu cv-thresh kmeans", "thien_lech_nen": "otsu",
    "luoi_hog": "hog-block", "luoi_embedding": "vgg imagenet", "luoi_lenet_anh_lr": "lenet adam", "luoi_vgg16_lr": "vgg adam", "luoi_lenet_toi_uu": "adam momentum", "luoi_vgg16_toi_uu": "adam momentum",
}


def link(key: str) -> tuple:
    """(nhãn "[k] Tác giả (năm), nội dung", link)."""
    word, label, url = REFS[key]
    return f"{ref(word)} {label}", url


def add_refs(slides: list) -> list:
    """Gắn trường links cho mọi slide có trường refs (các khóa của REFS cách nhau bằng dấu cách)."""
    for s in slides:
        if s.get("refs"):
            s["links"] = [link(k) for k in s["refs"].split()]
    return slides
