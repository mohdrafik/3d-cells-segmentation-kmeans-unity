"""
Make a small synthetic tomogram, so the workflow can run without the real data.

run:  python make_synthetic_input.py
"""
from pathlib import Path

import numpy as np
from scipy.io import savemat

PROJECT_ROOT = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_ROOT / "data" / "input" / "Tomogramma_BuddingYeastCell.mat"


def main():
    if INPUT_FILE.exists():
        raise SystemExit(f"{INPUT_FILE.name} already exists in data/input, nothing was changed.")

    size = 64
    z, y, x = np.mgrid[:size, :size, :size] - size / 2

    def sphere(centre, radius):
        return (z - centre[0]) ** 2 + (y - centre[1]) ** 2 + (x - centre[2]) ** 2 < radius ** 2

    cell = sphere((0, 0, 0), 24)
    tomri = np.full((size, size, size), 1.334)                    # background
    tomri[cell] = 1.385                                           # cell
    tomri[sphere((8, 0, 0), 10)] = 1.362                          # vacuole
    tomri[sphere((-12, 4, 0), 6)] = 1.425                         # nucleus
    tomri[cell] += np.random.default_rng(0).normal(0, 0.004, cell.sum())

    INPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    savemat(INPUT_FILE, {"Tom_RI": tomri}, do_compression=True)
    print("saved", INPUT_FILE.relative_to(PROJECT_ROOT))


if __name__ == "__main__":
    main()
