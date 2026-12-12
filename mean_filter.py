from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte


def mean_filter(image, zero_padding=True):
    """Apply a 3-by-3 neighborhood filter to a grayscale image."""
    height, width = image.shape
    if zero_padding:
        source = np.pad(image, 1, mode="constant")
    else:
        if height < 3 or width < 3:
            raise ValueError("The image must be at least 3 by 3 without padding.")
        source = image
        height -= 2
        width -= 2

    result = np.zeros((height, width), dtype=image.dtype)
    for row in range(height):
        for column in range(width):
            neighborhood = source[row:row + 3, column:column + 3]
            result[row, column] = sum(map(int, neighborhood.flat)) // 9

    return result

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = mean_filter(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Mean Filter")
    axes[1].axis("off")
    plt.show()
