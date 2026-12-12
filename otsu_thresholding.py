from pathlib import Path

import matplotlib.pyplot as plt
from skimage import io
from skimage.filters import threshold_otsu
from skimage.util import img_as_ubyte


def otsu_thresholding(image):
    """Choose an automatic threshold and return a binary image."""
    threshold = threshold_otsu(image)
    return image > threshold

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = otsu_thresholding(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=1)
    axes[1].set_title("Otsu Thresholding")
    axes[1].axis("off")
    plt.show()
