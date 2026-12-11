from pathlib import Path

import matplotlib.pyplot as plt
from skimage import io
from skimage.util import img_as_ubyte


def to_binary(gray_image, threshold=128):
    """Turn an 8-bit grayscale image into a boolean image."""
    return gray_image >= threshold


if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    gray_image = img_as_ubyte(io.imread(image_path, as_gray=True))
    threshold = 128
    binary_image = to_binary(gray_image, threshold)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4))
    axes[0].imshow(gray_image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Grayscale")
    axes[0].axis("off")

    axes[1].imshow(binary_image, cmap="gray", vmin=0, vmax=1)
    axes[1].set_title(f"Binary (threshold = {threshold})")
    axes[1].axis("off")
    plt.show()
