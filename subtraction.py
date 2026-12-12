from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte


def subtract_constant(image, amount=50):
    """Apply the point operation to a grayscale uint8 image."""
    if amount < 0:
        raise ValueError("amount must be nonnegative.")

    height, width = image.shape
    result = np.zeros_like(image)

    for row in range(height):
        for column in range(width):
            pixel = int(image[row, column])
            changed = pixel - amount
            result[row, column] = max(changed, 0)

    return result

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = subtract_constant(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Subtraction (-50)")
    axes[1].axis("off")
    plt.show()
