from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte

def add_constant(gray_image, bright_constant=100):
    """Add a nonnegative constant to each 8-bit grayscale pixel."""
    bright_image = np.zeros_like(gray_image)
    height, width = gray_image.shape

    for row in range(height):
        for column in range(width):
            pixel = int(gray_image[row, column])
            bright_value = pixel + bright_constant
            bright_image[row, column] = min(bright_value, 255)

    return bright_image


if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    gray_image = img_as_ubyte(io.imread(image_path, as_gray=True))
    bright_constant = 100
    bright_image = add_constant(gray_image, bright_constant)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4))
    axes[0].imshow(gray_image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Grayscale")
    axes[0].axis("off")

    axes[1].imshow(bright_image, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title(f"Addition (+{bright_constant})")
    axes[1].axis("off")
    plt.show()
