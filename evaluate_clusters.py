"""
Compare the K-means clusters with the reference masks stored in the tomogram,
and draw the result.

The cluster ranges come from matdata/cluster_Data_Information.json, which
do_process() writes.

run:  python evaluate_clusters.py            (print the scores)
      python evaluate_clusters.py --figure   (print the scores and save the figure)
"""
import json
import sys
from pathlib import Path

import numpy as np
import scipy.io as sio
from scipy import ndimage

PROJECT_ROOT = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_ROOT / "data" / "input" / "Tomogramma_BuddingYeastCell.mat"
CLUSTER_FILE = PROJECT_ROOT / "matdata" / "cluster_Data_Information.json"
FIGURE_FILE = PROJECT_ROOT / "docs" / "images" / "segmentation-result.png"

MASKS = {
    "Nucleus": "Tom_nucleo",
    "Vacuole core": "Tom_vacuolo_core",
    "Vacuole membrane": "Tom_vacuolo_membrana",
}
COLORS = {"Nucleus": "#e76624", "Vacuole core": "#338ced"}
BACKGROUND, TEXT = "#191919", "#efefef"


def load_clusters(tomri):
    """Rebuild each cluster from its saved refractive-index range."""
    with open(CLUSTER_FILE) as f:
        results = json.load(f)["result"]
    tiny = 1e-12
    return {r["id"]: (tomri >= r["min_value"] - tiny) & (tomri <= r["max_value"] + tiny) for r in results}


def score(cluster, mask):
    overlap = (cluster & mask).sum()
    dice = 2 * overlap / (cluster.sum() + mask.sum())
    return dice, overlap / cluster.sum(), overlap / mask.sum()


def rotate(volume, zoom=3):
    """Smooth, enlarge and turn a mask, so it can be seen from an angle."""
    big = ndimage.zoom(ndimage.gaussian_filter(volume.astype(float), 1), zoom, order=1)
    big = ndimage.rotate(big, 35, axes=(1, 2), reshape=False, order=1)
    return ndimage.rotate(big, 20, axes=(0, 2), reshape=False, order=1)


def visible_surface(volume):
    """First surface hit when looking along the last axis: where it is, and how much it faces us."""
    inside = volume > 0.5
    hit = inside.any(axis=2)
    depth = inside.argmax(axis=2)
    rows, cols = np.indices(hit.shape)
    normal = np.stack([g[rows, cols, depth] for g in np.gradient(volume)])
    facing = np.abs(normal[2]) / (np.linalg.norm(normal, axis=0) + 1e-9)
    return hit, facing


def render_3d(cell, parts):
    """Glass-like cell with the solid clusters inside."""
    from matplotlib.colors import to_rgb

    box = tuple(slice(max(a - 12, 0), b + 13) for a, b in zip(*(f(np.argwhere(cell), axis=0) for f in (np.min, np.max))))
    hit, facing = visible_surface(rotate(cell[box]))
    image = np.ones(hit.shape + (3,)) * to_rgb(BACKGROUND)

    nearest = np.full(hit.shape, np.inf)
    for name, part in parts.items():
        volume = rotate(part[box])
        part_hit, part_facing = visible_surface(volume)
        depth = np.where(part_hit, (volume > 0.5).argmax(axis=2), np.inf)
        front = depth < nearest
        shade = (0.35 + 0.65 * part_facing)[..., None] * np.array(to_rgb(COLORS[name]))
        image[front] = shade[front]
        nearest = np.minimum(nearest, depth)

    glass = np.where(hit, 0.12 + 0.6 * (1 - facing) ** 2, 0)[..., None]
    return image * (1 - glass) + np.array([0.85, 0.92, 1.0]) * glass


def save_figure(tomri, cell, clusters, masks, best):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    shown = {name: clusters[best[name]] for name in COLORS}
    middle = 100
    rows, cols = np.where(cell[:, :, middle])
    view = dict(xlim=(cols.min() - 5, cols.max() + 5), ylim=(rows.max() + 5, rows.min() - 5))

    fig, axes = plt.subplots(1, 3, figsize=(9, 5.6), facecolor=BACKGROUND)
    for ax in axes[:2]:
        ax.imshow(tomri[:, :, middle], cmap="gray", vmin=1.334, vmax=1.43)
        ax.set(**view)
    for name, cluster in shown.items():
        overlay = np.ma.masked_where(~cluster[:, :, middle], np.ones(cell.shape[:2]))
        axes[1].imshow(overlay, cmap=matplotlib.colors.ListedColormap([COLORS[name]]), alpha=0.85)
        axes[1].contour(masks[name][:, :, middle], [0.5], colors="white", linewidths=1.6)

    # In 3D the thin outer rim of the vacuole cluster would hide everything else.
    deep_inside = ndimage.binary_erosion(cell, iterations=6)
    parts = {"Nucleus": shown["Nucleus"], "Vacuole core": shown["Vacuole core"] & deep_inside}
    axes[2].imshow(render_3d(cell, parts))

    for ax, title in zip(axes, ("Input slice", "K-means clusters", "3D rendering")):
        ax.set_title(title, color=TEXT, fontsize=13)
        ax.axis("off")
    handles = [Patch(color=COLORS[name], label=f"{name} cluster") for name in COLORS]
    handles.append(Line2D([], [], color="white", label="Reference mask"))
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, labelcolor=TEXT, fontsize=11)
    fig.tight_layout(rect=(0, 0.07, 1, 0.96))
    FIGURE_FILE.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURE_FILE, dpi=110, facecolor=BACKGROUND)
    print("saved", FIGURE_FILE.relative_to(PROJECT_ROOT))


def main():
    data = sio.loadmat(INPUT_FILE)
    if any(key not in data for key in MASKS.values()):
        raise SystemExit("This tomogram has no reference masks, so there is nothing to compare with.")
    tomri = data["Tom_RI"]
    masks = {name: data[key] > 0 for name, key in MASKS.items()}
    clusters = load_clusters(tomri)

    best = {}
    print(f"{'structure':<18}{'cluster':>8}{'Dice':>8}{'precision':>11}{'recall':>8}")
    for name, mask in masks.items():
        best[name] = max(clusters, key=lambda i: score(clusters[i], mask)[0])
        dice, precision, recall = score(clusters[best[name]], mask)
        print(f"{name:<18}{best[name]:>8}{dice:>8.3f}{precision:>11.3f}{recall:>8.3f}")

    if "--figure" in sys.argv:
        save_figure(tomri, data["Tom_cellula"] > 0, clusters, masks, best)


if __name__ == "__main__":
    main()
