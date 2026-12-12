from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte

from convolution import convolve


def average_smoothing(image, filter_size=3):
    """Smooth a grayscale image with a normalized box kernel."""
    if filter_size < 1 or filter_size % 2 == 0:
        raise ValueError("filter_size must be positive and odd.")

    kernel = np.ones((filter_size, filter_size), dtype=float)
    kernel /= kernel.size
    return np.clip(convolve(image, kernel), 0, 255).astype(np.uint8)

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = average_smoothing(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Average Smoothing (3 x 3)")
    axes[1].axis("off")
    plt.show()
