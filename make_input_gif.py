"""
Make a rotating 3D GIF of the raw input tomogram, before any clustering.

run:  python make_input_gif.py
"""
from pathlib import Path

import numpy as np
import scipy.io as sio
from PIL import Image
from scipy import ndimage

PROJECT_ROOT = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_ROOT / "data" / "input" / "Tomogramma_BuddingYeastCell.mat"
OUTPUT_FILE = PROJECT_ROOT / "docs" / "images" / "raw-input.gif"

SCALE = 3          # output pixels per voxel
STEP_DEGREES = 10  # rotation between two frames


def crop_around_cell(volume, margin=6):
    """Cut the volume to the cell, leaving enough room for it to rotate."""
    cell = np.argwhere(volume > 0)
    centre = (cell.min(axis=0) + cell.max(axis=0)) // 2
    half = (cell.max(axis=0) - cell.min(axis=0)) // 2 + margin
    half[0] = half[2] = int(np.hypot(half[0], half[2]))
    padded = np.pad(volume, [(h, h) for h in half])
    return padded[tuple(slice(c, c + 2 * h) for c, h in zip(centre, half))]


def main():
    tomri = sio.loadmat(INPUT_FILE)["Tom_RI"]
    volume = crop_around_cell(tomri - tomri.min())  # background becomes 0

    frames = []
    for angle in range(0, 360, STEP_DEGREES):
        rotated = ndimage.rotate(volume, angle, axes=(0, 2), reshape=False, order=1)
        frames.append(rotated.sum(axis=2).T)        # look through the whole cell

    brightest = max(frame.max() for frame in frames)
    images = []
    for frame in frames:
        pixels = (255 * np.clip(frame / brightest, 0, 1) ** 0.8).astype(np.uint8)
        image = Image.fromarray(pixels)
        images.append(image.resize((image.width * SCALE, image.height * SCALE), Image.BICUBIC))

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    images[0].save(OUTPUT_FILE, save_all=True, append_images=images[1:], duration=100, loop=0, optimize=True)
    print("saved", OUTPUT_FILE.relative_to(PROJECT_ROOT))


if __name__ == "__main__":
    main()
