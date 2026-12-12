from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte

from convolution import convolve


def gaussian_kernel(filter_size, sigma):
    """Build a normalized Gaussian kernel."""
    if filter_size < 1 or filter_size % 2 == 0:
        raise ValueError("filter_size must be positive and odd.")
    if not np.isfinite(sigma) or sigma <= 0:
        raise ValueError("sigma must be finite and positive.")

    center = filter_size // 2
    kernel = np.zeros((filter_size, filter_size), dtype=float)
    for row in range(filter_size):
        for column in range(filter_size):
            distance_squared = (row - center) ** 2 + (column - center) ** 2
            kernel[row, column] = np.exp(-distance_squared / (2 * sigma ** 2))

    return kernel / kernel.sum()


def gaussian_smoothing(image, filter_size=3, sigma=None):
    """Apply the lab's 3-by-3 Gaussian kernel or a generated Gaussian."""
    if filter_size == 3 and sigma is None:
        kernel = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]]) / 16
    else:
        kernel = gaussian_kernel(filter_size, 2 if sigma is None else sigma)

    return np.clip(convolve(image, kernel), 0, 255).astype(np.uint8)

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = gaussian_smoothing(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Gaussian Smoothing (3 x 3)")
    axes[1].axis("off")
    plt.show()
