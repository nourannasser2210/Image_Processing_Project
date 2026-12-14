from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import data, io
from skimage.color import gray2rgb, rgba2rgb
from skimage.transform import resize
from skimage.util import img_as_ubyte


def match_image_size(image, reference):
    """Resize the image to the spatial dimensions of the reference."""
    if image.shape[:2] == reference.shape[:2]:
        return image

    return img_as_ubyte(resize(image, reference.shape[:2], anti_aliasing=True))


def subtract_images(first_image, second_image):
    """Subtract two uint8 images, flooring negative differences at zero."""
    if first_image.ndim != second_image.ndim or first_image.shape[2:] != second_image.shape[2:]:
        raise ValueError("Both images must have the same number of channels.")

    second_image = match_image_size(second_image, first_image)
    result = np.zeros_like(first_image)

    for index in np.ndindex(first_image.shape):
        difference = int(first_image[index]) - int(second_image[index])
        result[index] = max(difference, 0)

    return result


def load_rgb(path):
    """Read an image as an 8-bit RGB array for the demo."""
    image = io.imread(path)
    if image.ndim == 2:
        image = gray2rgb(image)
    elif image.shape[2] == 4:
        image = rgba2rgb(image)

    return img_as_ubyte(image)


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    first_path = folder / "cow.jpeg"
    second_path = folder / "other.jpeg"

    first_image = load_rgb(first_path) if first_path.is_file() else data.coffee()
    second_image = load_rgb(second_path) if second_path.is_file() else data.astronaut()
    second_image = match_image_size(second_image, first_image)

    first_minus_second = subtract_images(first_image, second_image)
    second_minus_first = subtract_images(second_image, first_image)

    fig, axes = plt.subplots(2, 2, figsize=(9, 8), layout="tight")
    for axis, shown_image, title in zip(
        axes.flat,
        (first_image, second_image, first_minus_second, second_minus_first),
        ("Image 1", "Image 2", "Image 1 - Image 2", "Image 2 - Image 1"),
    ):
        axis.imshow(shown_image)
        axis.set_title(title)
        axis.axis("off")

    plt.show()
