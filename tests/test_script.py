"""Kiểm tra kịch bản thuyết trình docs/kich-ban-thuyet-trinh.md: python -m tests.test_script

1. File trong docs/ trùng với bản sinh lại từ danh sách slide (đã dựng lại bằng python -m src.reporting.slides.build).
2. Đủ N_MAIN_PAGES trang chính, đúng thứ tự và tiêu đề của slide; người nói (theo trường speaker, kể cả slide chung) và số giây mỗi trang khớp slide.
3. Tổng giây theo phần khớp script.PLAN_SEC (bảng đầu file và danh sách slide); số giây mỗi trang = số tiếng ÷ 3.5 (trừ demo);
   ba phần riêng lệch ≤ 10% cả theo giây lẫn theo số tiếng; bảng đầu file ghi đúng người nói của phần chung.
4. Lời nói mỗi trang không quá số giây × 3.5 × 1.15 tiếng, và không ngắn hơn 0.75 lần (trừ trang demo có thao tác).
5. Trang nào có why thì có mục "Nếu thầy hỏi" chứa đủ các câu hỏi; các câu khó (bảng F2) nằm dưới đúng trang.
6. Câu chuyển người đúng ở các trang đổi người nói (theo speaker từng slide, CHANGES chỗ).
7. Số 4 chữ số thập phân trong lời nói có trong file nguồn của slide (trường src) hoặc là hiệu của hai số có nguồn cùng câu; không số 3 chữ số thập phân.
8. Phần cố định: mọi placeholder đã thế (không còn "{{"); hỏi đáp mỗi người ít nhất 8 câu; mọi chỗ `file:dòng` (`đoạn code`) trỏ tới dòng có thật
   chứa đoạn code; bảng thang giá trị đủ dòng; cả file không có tên phương pháp ngoài đồ án (trừ câu trích bài báo ViT + SVM)
9. Mục "Nếu thầy cắt giờ": mỗi người một đoạn 60-90 giây; lời nói mọi trang và ba đoạn này không có đường dẫn code, mã thí nghiệm.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "kich-ban-thuyet-trinh.md"
# câu khó: khóa slide → các cụm phải có trong mục "Nếu thầy hỏi" của trang đó
F2 = {"td-color-apply": ["8 × 8 × 8", "kênh V"], "td-edge-apply": ["Roberts"], "td-knn-apply": ["k = 1", "z-score", "K-D Tree"],
      "td-segment-apply": ["phép đóng", "Lab"], "td-color-dev": ["CCV", "một độ lệch chuẩn"], "td-background": ["HSV", "tách nền"],
      "qd-hog-apply": ["64 × 128", "scikit-image"], "qd-fusion-apply": ["√d"], "qd-fusion-dev": ["C = 100", "cạnh và HOG"],
      "qd-select-apply": ["trước khi chạy", "theo test"],
      "k-lenet-apply": ["ảnh màu"], "k-vgg16-apply": ["không chia 255"], "k-cnn-dev": ["đặt trước khi chạy", "3 seed"],
      "k-lenet-opt": ["Cấu hình này trên test"], "chung-data": ["Version 2", "rò rỉ"], "chung-split": ["70 / 15 / 15", "theo quả"],
      "chung-metric": ["Macro-F1"], "chung-compare": ["1.0000"]}
CHANGES = 8              # số chỗ đổi người nói trong phần chính (người nói đặt ở từng slide chung)
REF = re.compile(r"`([\w./-]+\.py):(\d+)` \(`(.+?)`\)")
NUM4 = re.compile(r"(?<![\d.])\d+\.\d{4}(?![\d])")
NUM3 = re.compile(r"(?<![\d.])\d+\.\d{3}(?![\d])")


def blocks(md: str) -> dict:
    """{số trang: đoạn markdown của trang đó} trong mục 2."""
    body = md.split("## 2. Lời thuyết trình theo từng trang", 1)[1].split("\n## 3.", 1)[0]
    return {int(m.group(1)): m.group(2) for m in re.finditer(r'<a id="trang-(\d+)"></a>\n(.*?)(?=<a id="trang-|\Z)', body, re.S)}


def main():
    """Kiểm tra kịch bản thuyết trình khớp bộ slide, số liệu, thời lượng và từ ngữ."""
    from src import params as P
    from src.reporting import script
    from src.reporting.slides.build import N_MAIN_PAGES, all_slides
    from src.reporting.slides.helpers import PRESENTERS, WORDS_PER_SEC
    from tests.test_slides import DROPPED_I, INTERNAL, REMOVED, unsourced
    main_s, extra = all_slides()
    pages = script.pages_of(main_s)
    own_keys = list(PRESENTERS)
    # 1
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "kb.md"
        script.write_script(main_s, out, extra)
        fresh = out.read_text(encoding="utf-8")
    md = DOC.read_text(encoding="utf-8")
    assert md == fresh, "docs/kich-ban-thuyet-trinh.md chưa cập nhật: chạy lại python -m src.reporting.slides.build"
    # 2
    B = blocks(md)
    assert sorted(B) == list(range(1, N_MAIN_PAGES + 1)) == list(B), sorted(B)[:5]
    by_page = dict(zip(pages, main_s))
    for p, txt in B.items():
        head = txt.split("\n", 1)[0]
        x = by_page.get(p)
        if x is None:                                    # trang tiêu đề phần: slide kế tiếp mở phần đó
            nx = by_page[p + 1]
            assert head == f"### Trang {p}. Tiêu đề phần: {nx['section']}", head
            assert f"*Người nói: {PRESENTERS[nx['speaker']]}." in txt, p
            continue
        assert head == f"### Trang {p}. {x['title']}", (head, x["title"])
        m = re.search(r"\*Người nói: (.+?) \((phần chung|phần riêng)\)\. (\d+) giây; lời nói (\d+) tiếng \(giới hạn (\d+)\)\.\*", txt)
        assert m, p
        assert m.group(1) == PRESENTERS[x["speaker"]] and int(m.group(3)) == x["sec"], (p, m.groups())
        assert (m.group(2) == "phần chung") == (x["who"] == "chung"), p
        assert x["notes"] in txt, p
    # 3
    plan = script.PLAN_SEC
    sec = {k: sum(x["sec"] for x in main_s if x["who"] == k) for k in plan}
    assert sec == plan, sec
    table = {}
    for r in re.findall(r"^\| (Phần chung|Phần riêng) \| (.+?) \| [\d, ]+ \| \d+ \| (\d+) \|", md, re.M):
        if r[0] == "Phần chung":
            assert r[1] == ", ".join(dict.fromkeys(PRESENTERS[x["speaker"]] for x in main_s if x["who"] == "chung")), r[1]
            table["chung"] = int(r[2])
        else:
            table[next(k for k, v in PRESENTERS.items() if v == r[1])] = int(r[2])
    assert table == plan, table
    own_sec = [sec[k] for k in own_keys]
    own_tieng = [sum(script.n_tieng(script.spoken(x)) for x in main_s if x["who"] == k) for k in own_keys]
    for v in (own_sec, own_tieng):
        assert (max(v) - min(v)) / (sum(v) / 3) <= 0.10, ("ba phần riêng lệch quá 10%", own_sec, own_tieng)
    for x in main_s:
        say = script.spoken(x)
        assert x["key"] == "chung-demo" or abs(x["sec"] - script.n_tieng(say) / WORDS_PER_SEC) <= 1, (x["key"], x["sec"], script.n_tieng(say))
    # 4
    for p, x in zip(pages, main_s):
        n, lim = script.n_tieng(script.spoken(x)), script.limit(x)
        assert n <= lim == int(x["sec"] * WORDS_PER_SEC * 1.15), (p, x["key"], n, lim)
        assert x["key"] == "chung-demo" or n >= 0.75 * x["sec"] * WORDS_PER_SEC, (p, x["key"], n, "lời nói quá ngắn so với số giây")
    # 5
    for p, x in zip(pages, main_s):
        if x.get("why"):
            ask = B[p].split("**Nếu thầy hỏi**", 1)
            assert len(ask) == 2, (p, x["key"])
            for q, _, _ in x["why"]:
                assert f"*Nếu thầy hỏi: {q}*" in ask[1], (p, q)
    keyed = {x["key"]: p for p, x in zip(pages, main_s)}
    for k, words in F2.items():
        ask = B[keyed[k]].split("**Nếu thầy hỏi**", 1)
        assert len(ask) == 2 and all(w in ask[1] for w in words), (k, [w for w in words if w not in ask[-1]])
    # 6
    change = [a["key"] for a, b in zip(main_s, main_s[1:]) if a["speaker"] != b["speaker"]]
    with_handoff = [x["key"] for x in main_s if x.get("handoff")]
    assert change == with_handoff and len(change) == CHANGES, (change, with_handoff)
    for p, x in zip(pages, main_s):
        assert ("**Chuyển người:**" in B[p]) == bool(x.get("handoff")), p
    # 7
    n_num = 0
    for x in main_s:
        t = script.spoken(x)
        assert not NUM3.findall(t), (x["key"], NUM3.findall(t))
        if NUM4.findall(t):
            assert x.get("src"), f"{x['key']}: lời nói có số 4 chữ số thập phân nhưng slide không khai báo src"
            miss = unsourced(re.split(r"(?<=[.!?;])\s+", t), x["src"])
            assert not miss, (x["key"], miss)
            n_num += len(NUM4.findall(t))
    # 8
    fixed = md.split("## 3. Kịch bản demo", 1)[1]
    assert "{{" not in fixed and "THIẾU" not in fixed, "phần cố định còn placeholder chưa thế"
    qa = md.split("## 5. Câu hỏi dự trù", 1)[1].split("\n## 6.", 1)[0]
    sections = re.split(r"\n### 5\.\d ", qa)
    count = {}
    for name in PRESENTERS.values():
        sec_txt = next(s for s in sections if s.startswith(name))
        count[name] = len(re.findall(r"^\*\*[QTK]\d+\. ", sec_txt, re.M))
        assert count[name] >= 8, (name, count[name])
    refs = REF.findall(md)
    assert len(refs) >= 60, len(refs)
    for f, line, needle in refs:
        lines = (ROOT / f).read_text(encoding="utf-8").splitlines()
        assert 1 <= int(line) <= len(lines) and needle in lines[int(line) - 1], (f, line, needle)
    scale = md.split("| Thành phần | Thang giá trị | Nơi trong code |", 1)[1].split("\n\n", 1)[0]
    assert all(f"| {k} |" in scale for k in P.INPUT_SCALE) and all(REF.search(r) for r in scale.strip().splitlines()[1:]), "bảng thang giá trị"
    whole = md.replace("ViT + SVM", "")                 # câu trích bài báo tham khảo
    bad = DROPPED_I.findall(whole)
    assert not bad, ("tên phương pháp ngoài phạm vi đồ án trong kịch bản", bad)
    # 9
    assert not REMOVED.findall(md), ("nội dung đã bỏ còn trong kịch bản", REMOVED.findall(md))
    cut_md = md.split("## 4. Nếu thầy cắt giờ", 1)[1].split("\n## 5.", 1)[0]
    cut = dict(re.findall(r"^\*\*(.+?)\*\* \(mở trang \d+\):\n\n> (.+)$", cut_md, re.M))
    assert set(cut) == set(PRESENTERS.values()), sorted(cut)
    cut_sec = {k: script.n_tieng(v) / WORDS_PER_SEC for k, v in cut.items()}
    assert all(60 <= s <= 90 for s in cut_sec.values()), cut_sec
    for who, t in [(x["key"], script.spoken(x)) for x in main_s] + list(cut.items()):
        assert not INTERNAL.findall(t), (who, "chữ nội bộ trong lời nói", INTERNAL.findall(t))
    print(f"ok ({len(B)} trang; giây {sec}, tổng {sum(sec.values())} s; tiếng ba phần riêng {own_tieng}; {n_num} số 4 chữ số trong lời nói khớp nguồn; "
          f"hỏi đáp {count}; {len(refs)} chỗ file:dòng đúng dòng; đoạn cắt giờ {[round(s) for s in cut_sec.values()]} s)")


if __name__ == "__main__":
    main()
