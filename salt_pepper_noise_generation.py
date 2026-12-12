from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import io
from skimage.util import img_as_ubyte


def add_salt_pepper_noise(image, noise_ratio=0.2, seed=None):
    """Replace grayscale pixels with salt or pepper at random positions."""
    if not 0 <= noise_ratio <= 1:
        raise ValueError("noise_ratio must be between 0 and 1.")

    noisy_image = image.copy()
    random_generator = np.random.default_rng(seed)
    count = int(noise_ratio * noisy_image.size)
    positions = random_generator.choice(noisy_image.size, size=count, replace=False)
    split = (count + 1) // 2

    noisy_image.flat[positions[:split]] = 255
    noisy_image.flat[positions[split:]] = 0
    return noisy_image

if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    image = img_as_ubyte(io.imread(image_path, as_gray=True))
    result = add_salt_pepper_noise(image, seed=42)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Salt & Pepper Noise (20%)")
    axes[1].axis("off")
    plt.show()
