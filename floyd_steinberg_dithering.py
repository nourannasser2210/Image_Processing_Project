from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte


def floyd_steinberg_dithering(image):
    """Convert a grayscale image to binary using error diffusion."""
    work = image.astype(float)
    height, width = work.shape
    result = np.zeros((height, width), dtype=bool)

    for row in range(height):
        for column in range(width):
            old_value = work[row, column]
            is_white = old_value >= 128
            result[row, column] = is_white
            error = old_value - (255 if is_white else 0)

            if column + 1 < width:
                work[row, column + 1] += error * 7 / 16

            if row + 1 < height:
                if column > 0:
                    work[row + 1, column - 1] += error * 3 / 16
                work[row + 1, column] += error * 5 / 16
                if column + 1 < width:
                    work[row + 1, column + 1] += error / 16

    return result

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = floyd_steinberg_dithering(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=1)
    axes[1].set_title("Floyd-Steinberg Dithering")
    axes[1].axis("off")
    plt.show()
