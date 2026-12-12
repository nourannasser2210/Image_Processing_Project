from pathlib import Path

import matplotlib.pyplot as plt
from skimage import io
from skimage.util import img_as_ubyte

from median_filter import median_filter
from salt_pepper_noise_generation import add_salt_pepper_noise


def remove_salt_pepper_noise(image):
    """Restore a noisy grayscale image with the 3-by-3 median filter."""
    return median_filter(image)

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    image = add_salt_pepper_noise(image, seed=42)
    result = remove_salt_pepper_noise(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Noisy Image")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("After Median Restoration")
    axes[1].axis("off")
    plt.show()
