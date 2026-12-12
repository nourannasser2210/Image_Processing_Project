from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import data, io
from skimage.color import gray2rgb
from skimage.transform import resize
from skimage.util import img_as_ubyte


def blend_images(first_image, second_image):
    """Blend two uint8 RGB images after matching their sizes."""
    if second_image.shape != first_image.shape:
        second_image = img_as_ubyte(resize(second_image, first_image.shape))

    result = np.zeros_like(first_image)
    height, width, channels = first_image.shape

    for row in range(height):
        for column in range(width):
            for channel in range(channels):
                first_value = int(first_image[row, column, channel])
                second_value = int(second_image[row, column, channel])
                result[row, column, channel] = min(first_value + second_value, 255)

    return result


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    first_image = img_as_ubyte(io.imread(folder / "cow.jpeg"))[..., :3]
    second_path = folder / "other.jpeg"
    if second_path.is_file():
        second_image = img_as_ubyte(io.imread(second_path))
        if second_image.ndim == 2:
            second_image = gray2rgb(second_image)
        second_image = second_image[..., :3]
    else:
        second_image = data.astronaut()

    result = blend_images(first_image, second_image)

    fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="tight")
    axes[0].imshow(first_image)
    axes[0].set_title("Image 1")
    axes[1].imshow(second_image)
    axes[1].set_title("Image 2")
    axes[2].imshow(result)
    axes[2].set_title("Blending (clipped sum)")

    for axis in axes:
        axis.axis("off")

    plt.show()
