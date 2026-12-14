from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from skimage import data, io
from skimage.util import img_as_ubyte


def apply_kernel(image, kernel):
    """Apply a centered 3-by-3 kernel with the lab's zero padding."""
    height, width = image.shape
    padded = np.pad(image, 1, mode="constant")
    result = np.zeros((height, width), dtype=float)

    for row in range(3):
        for column in range(3):
            window = padded[row:row + height, column:column + width]
            result += kernel[row, column] * window

    return result


def gradient_calculation(smoothed_image):
    """Calculate Sobel gradient magnitude and direction in degrees."""
    sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
    gradient_x = apply_kernel(smoothed_image, sobel_x)
    gradient_y = apply_kernel(smoothed_image, sobel_y)

    magnitude = np.hypot(gradient_x, gradient_y)
    direction = np.degrees(np.arctan2(gradient_y, gradient_x))
    return magnitude, direction


def non_maximum_suppression(magnitude, direction):
    """Thin edges by comparing each pixel with its two gradient neighbors."""
    height, width = magnitude.shape
    padded = np.pad(magnitude, 1, mode="constant")
    angle = direction % 180
    suppressed = np.zeros_like(magnitude)

    for row in range(height):
        for column in range(width):
            degrees = angle[row, column]
            if degrees < 22.5 or degrees >= 157.5:
                row_step, column_step = 0, 1
            elif degrees < 67.5:
                row_step, column_step = 1, 1
            elif degrees < 112.5:
                row_step, column_step = 1, 0
            else:
                row_step, column_step = 1, -1

            before = padded[row + 1 - row_step, column + 1 - column_step]
            after = padded[row + 1 + row_step, column + 1 + column_step]
            value = magnitude[row, column]
            if value >= before and value >= after:
                suppressed[row, column] = value

    return suppressed


def double_threshold(suppressed, low_threshold, high_threshold):
    """Mark strong and weak edges while excluding zero-gradient pixels."""
    positive = suppressed > 0
    strong = positive & (suppressed >= high_threshold)
    weak = positive & (suppressed >= low_threshold) & (suppressed < high_threshold)
    return strong, weak


def hysteresis(strong, weak):
    """Keep weak edges linked to a strong edge through their eight neighbors."""
    edges = strong.copy()
    height, width = edges.shape
    pending = list(zip(*np.nonzero(edges)))

    while pending:
        row, column = pending.pop()
        for near_row in range(max(0, row - 1), min(height, row + 2)):
            for near_column in range(max(0, column - 1), min(width, column + 2)):
                if weak[near_row, near_column] and not edges[near_row, near_column]:
                    edges[near_row, near_column] = True
                    pending.append((near_row, near_column))

    return edges


def canny_edge_detector(image, low_threshold=None, high_threshold=None):
    """Detect edges in an 8-bit grayscale image using the Lab 9 pipeline."""
    if low_threshold is None and high_threshold is None:
        median = float(np.median(image))
        low_threshold = max(0, 0.67 * median)
        high_threshold = min(255, 1.33 * median)
    elif low_threshold is None or high_threshold is None:
        raise ValueError("Provide both thresholds or leave both automatic.")

    if not np.isfinite(high_threshold) or not 0 <= low_threshold <= high_threshold:
        raise ValueError("Thresholds must be finite and 0 <= low <= high.")

    gaussian_kernel = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]]) / 16
    smoothed = apply_kernel(image, gaussian_kernel)
    magnitude, direction = gradient_calculation(smoothed)
    suppressed = non_maximum_suppression(magnitude, direction)
    strong, weak = double_threshold(suppressed, low_threshold, high_threshold)
    return hysteresis(strong, weak)


if __name__ == "__main__":
    image_path = Path(__file__).resolve().with_name("cow.jpeg")
    if image_path.is_file():
        image = img_as_ubyte(io.imread(image_path, as_gray=True))
    else:
        image = data.camera()

    edges = canny_edge_detector(image)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="tight")
    axes[0].imshow(image, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("Original")
    axes[0].axis("off")
    axes[1].imshow(edges, cmap="gray", vmin=0, vmax=1)
    axes[1].set_title("Canny Edges")
    axes[1].axis("off")
    plt.show()
