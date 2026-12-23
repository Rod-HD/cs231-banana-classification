"""Bộ kiểm tra khó: 5 phiên bản biến đổi của tập chấm, áp lên ảnh thô 256×256."""
from __future__ import annotations

import numpy as np

from ..config import CACHE_DIR
from .data import load_all_images, load_split
from .transforms import apply_transform

STRESS = ["v0.6", "v1.4", "noise10", "rot30", "occlude25"]
STRESS_LABEL = {"clean": "Ảnh gốc", "v0.6": "V×0.6", "v1.4": "V×1.4", "noise10": "Nhiễu σ=10",
                "rot30": "Xoay +30°", "occlude25": "Che 25%"}


def stress_sets(split: str = "test") -> dict:
    """{tên phép: mảng ảnh uint8} cho tập val hoặc test; cache vào data/cache/."""
    f = CACHE_DIR / f"stress_{split}.npz"
    if f.exists():
        z = np.load(f)
        return {k: z[k] for k in STRESS}
    ids = load_split(split)["idx"].values
    raw = np.stack([load_all_images(256)[i] for i in ids])
    out = {name: apply_transform(name, raw, ids) for name in STRESS}
    np.savez(f, **out)
    return out


def fig_examples():
    """Hình minh họa bộ kiểm tra khó: mỗi lớp một ảnh test, ảnh gốc và 5 phiên bản biến đổi."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from ..config import CLASS_NAMES, FIG_DIR
    df = load_split("test"); ids, y = df["idx"].values, df["label_id"].values
    st = stress_sets("test"); raw = load_all_images(256)
    pick = [int(np.where(y == c)[0][7]) for c in range(4)]
    names = ["clean"] + STRESS
    fig, axes = plt.subplots(4, len(names), figsize=(1.9 * len(names), 7.8))
    for r, k in enumerate(pick):
        for c, n in enumerate(names):
            axes[r, c].imshow(raw[ids[k]] if n == "clean" else st[n][k])
            axes[r, c].set_xticks([])
            axes[r, c].set_yticks([])
            if r == 0:
                axes[r, c].set_title(STRESS_LABEL[n], fontsize=9)
        axes[r, 0].set_ylabel(CLASS_NAMES[r], fontsize=9)
    fig.suptitle("Bộ kiểm tra khó: ảnh test gốc và 5 phiên bản biến đổi", fontsize=10)
    fig.tight_layout(); fig.savefig(FIG_DIR / "kiem_tra_kho_examples.png", dpi=110); plt.close(fig)


if __name__ == "__main__":
    fig_examples()
    print("đã ghi results/figures/kiem_tra_kho_examples.png")
