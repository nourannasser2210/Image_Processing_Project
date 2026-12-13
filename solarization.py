from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import data, io
from skimage.util import img_as_ubyte


def solarization(image, threshold=100, invert_bright=False):
    """Invert selected pixels in an 8-bit grayscale image."""
    if not 0 <= threshold <= 255:
        raise ValueError("threshold must be between 0 and 255.")

    result = np.zeros_like(image)
    height, width = image.shape

    for row in range(height):
        for column in range(width):
            pixel = int(image[row, column])
            selected = pixel > threshold if invert_bright else pixel < threshold
            result[row, column] = 255 - pixel if selected else pixel

    return result


if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    if image_path.is_file():
        image = img_as_ubyte(io.imread(image_path, as_gray=True))
    else:
        image = data.camera()

    threshold = 100
    dark_result = solarization(image, threshold)
    bright_result = solarization(image, threshold, invert_bright=True)

    fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="tight")
    for axis, shown_image, title in zip(
        axes,
        (image, dark_result, bright_result),
        ("Original", "Invert below 100", "Invert above 100"),
    ):
        axis.imshow(shown_image, cmap="gray", vmin=0, vmax=255)
        axis.set_title(title)
        axis.axis("off")

    plt.show()
