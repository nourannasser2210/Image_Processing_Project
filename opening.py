from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io, morphology
from skimage.util import img_as_ubyte


def opening(image):
    """Remove small bright spots by eroding and then dilating."""
    footprint = np.ones((5, 5), dtype=bool)
    return morphology.opening(image, footprint=footprint)

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = opening(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Opening (5 x 5)")
    axes[1].axis("off")
    plt.show()
