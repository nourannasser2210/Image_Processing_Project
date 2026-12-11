from pathlib import Path

import matplotlib.pyplot as plt
from skimage import io


def extract_rgb_channels(rgb_image):
    """Return the red, green, and blue intensity arrays."""
    red = rgb_image[:, :, 0]
    green = rgb_image[:, :, 1]
    blue = rgb_image[:, :, 2]
    return red, green, blue


if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    rgb_image = io.imread(image_path)
    red, green, blue = extract_rgb_channels(rgb_image)

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    axes[0].imshow(red, cmap="Reds", vmin=0, vmax=255)
    axes[0].set_title("Red")
    axes[0].axis("off")

    axes[1].imshow(green, cmap="Greens", vmin=0, vmax=255)
    axes[1].set_title("Green")
    axes[1].axis("off")

    axes[2].imshow(blue, cmap="Blues", vmin=0, vmax=255)
    axes[2].set_title("Blue")
    axes[2].axis("off")
    plt.show()
