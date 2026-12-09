from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io


def to_grayscale(rgb_image):
    gray_image_weighted = (
        0.3 * rgb_image[..., 0]
        + 0.59 * rgb_image[..., 1]
        + 0.11 * rgb_image[..., 2]
    ).astype(np.uint8)

    return gray_image_weighted


if __name__ == "__main__":
    image_path = Path(__file__).resolve().parent / "cow.jpeg"
    rgb_image = io.imread(image_path)
    gray_image = to_grayscale(rgb_image)

    fig, ax = plt.subplots(1, 2, figsize=(12, 4))

    ax[0].imshow(rgb_image)
    ax[0].set_title("Original RGB Image")
    ax[0].axis("off")

    ax[1].imshow(gray_image, cmap="gray")
    ax[1].set_title("Grayscale Image")
    ax[1].axis("off")

    plt.show()