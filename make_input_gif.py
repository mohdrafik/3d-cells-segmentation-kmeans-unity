"""
Plot the raw input tomogram as a rotating 3D GIF, before any clustering.

The data is plotted as it is: all voxels are drawn, with the same opacity and
one colour scale from the lowest to the highest value.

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

OPACITY = 0.01     # of every voxel
STEP_DEGREES = 10  # rotation between two frames
TILT_DEGREES = 30  # look at the volume slightly from above
DEPTH_STEP = 2     # voxels between two samples along the viewing direction

LOW_COLOR = np.array([206, 204, 204])   # lowest value in the data
HIGH_COLOR = np.array([90, 0, 0])       # highest value in the data


def view_matrix(angle):
    """Rows are the vertical, horizontal and viewing directions."""
    a, t = np.radians([angle, TILT_DEGREES])
    turn = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    tilt = np.array([[np.cos(t), 0, -np.sin(t)], [0, 1, 0], [np.sin(t), 0, np.cos(t)]])
    return tilt @ turn


def plot(tomri, angle):
    size = int(np.ceil(max(tomri.shape) * np.sqrt(3)))
    shape = (size, size, size // DEPTH_STEP)
    axes = view_matrix(angle).T * [1, 1, DEPTH_STEP]
    offset = (np.array(tomri.shape) - 1) / 2 - axes @ ((np.array(shape) - 1) / 2)
    values = ndimage.affine_transform(tomri, axes, offset, shape, order=1, cval=np.nan)

    low, high = tomri.min(), tomri.max()
    drawn = ~np.isnan(values)
    level = np.where(drawn, (values - low) / (high - low), 0)

    # Blend the voxels from front to back.
    opacity = 1 - (1 - OPACITY) ** DEPTH_STEP
    passed = (1 - opacity) ** np.cumsum(drawn, axis=2)
    weight = np.where(drawn, passed / (1 - opacity) * opacity, 0)
    total = weight.sum(axis=2)[..., None]
    high_part = (weight * level).sum(axis=2)[..., None]
    frame = LOW_COLOR * (total - high_part) + HIGH_COLOR * high_part + 255 * (1 - total)
    return Image.fromarray(frame.clip(0, 255).round().astype(np.uint8))


def main():
    tomri = sio.loadmat(INPUT_FILE)["Tom_RI"].transpose(1, 0, 2)  # lay the cell on its side
    images = [plot(tomri, angle).quantize(64, dither=Image.Dither.NONE) for angle in range(0, 360, STEP_DEGREES)]
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    images[0].save(OUTPUT_FILE, save_all=True, append_images=images[1:], duration=100, loop=0, optimize=True)
    print("saved", OUTPUT_FILE.relative_to(PROJECT_ROOT))


if __name__ == "__main__":
    main()
