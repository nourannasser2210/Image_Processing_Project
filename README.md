# Image Studio — Nouran

Image Studio is a Python desktop app for exploring digital image processing. It brings **32 operations** into a searchable Tkinter interface so you can apply a filter, compare the result with the original, and save what you see. Each operation has its own Python module for easier review and experimentation.

## GUI preview

<img width="1917" height="1021" alt="image" src="https://github.com/user-attachments/assets/d986922d-ccdc-4ee9-ac55-bc9c4e59dc3c" />
<img width="1916" height="1020" alt="image" src="https://github.com/user-attachments/assets/bbaac5e1-deb1-402f-9e1a-a66c5ddce5db" />


*The original image appears on the left, and the Canny edge result appears on the right.*

## What you can do

- Open an image from your computer or select **Try sample** to use the included image.
- Browse eight filter groups, search by name, and change available settings such as thresholds, weights, and window sizes.
- Compare **Before** and **After** side by side. Enable **Use result** to apply the next operation to the displayed result.
- Choose a second image for blending and image subtraction.
- Inspect the Red, Green, and Blue outputs separately. Each output keeps its selected color channel and sets the other two to zero.
- Select **Reset** to return to the original or **Save result** to export the displayed output as PNG or JPEG.

## Getting started

Use Python 3.11 or newer with Tkinter available. From the folder containing `main.py`, run:

```bash
python -m pip install -r requirements.txt
python main.py
```

In **PyCharm**, open the project folder, select the Python interpreter where the dependencies are installed, and run [main.py](main.py).

### Apply your first filter

1. Select **Open image** or **Try sample**.
2. Choose a filter from the sidebar and adjust its settings if needed.
3. Select **Apply filter** and compare the two views.
4. Select **Save result** to export the current result, or **Reset** to start again from the original.

Shortcuts on Windows: `Ctrl+O` opens an image, `Ctrl+R` resets the view, and `Ctrl+S` saves the result.

## Filter reference

| Group | Operation | What it does |
| --- | --- | --- |
| Image basics | Grayscale | Converts RGB to one intensity channel using a weighted average. |
| Image basics | Binary | Splits pixels into black and white using a fixed threshold. |
| Image basics | RGB channels | Isolates the red, green, and blue components in three color outputs. |
| Point operations | Addition | Adds a constant to each grayscale pixel, capping values at 255. |
| Point operations | Subtraction | Subtracts a constant from each grayscale pixel, flooring values at 0. |
| Point operations | Multiplication | Scales pixel intensities by a factor and clips them to the valid range. |
| Point operations | Division | Divides pixel intensities by a positive constant. |
| Point operations | Complement | Inverts grayscale intensities using `255 - pixel`. |
| Point operations | Brightness | Shifts intensities up or down by a signed offset. |
| Point operations | Solarization | Inverts pixels above or below a chosen threshold. |
| Histogram and blending | Histogram | Plots the number of pixels at each grayscale intensity. |
| Histogram and blending | Histogram stretching | Expands the existing intensity range toward the full 0–255 range. |
| Histogram and blending | Image blending | Adds corresponding pixels from two images and clips the sum. |
| Histogram and blending | Weighted blending | Mixes two images according to the selected weight. |
| Histogram and blending | Image subtraction | Shows both directional differences between two images. |
| Neighborhood filters | Mean | Uses the average of the pixels in a local window. |
| Neighborhood filters | Median | Uses the middle value after sorting the local pixel values. |
| Neighborhood filters | Mode | Uses the most frequent local intensity, breaking ties with the lowest value. |
| Neighborhood filters | Minimum | Uses the darkest intensity in the local window. |
| Neighborhood filters | Maximum | Uses the brightest intensity in the local window. |
| Spatial filtering | Convolution | Applies a sharpening kernel to emphasize local differences. |
| Spatial filtering | Average smoothing | Blurs the image using equal weights across the selected window. |
| Spatial filtering | Gaussian smoothing | Blurs the image while giving more weight to pixels near the center. |
| Noise and restoration | Add salt & pepper | Introduces random white and black specks. |
| Noise and restoration | Remove salt & pepper | Reduces impulse noise using a median filter. |
| Morphology | Dilation | Expands bright regions. |
| Morphology | Erosion | Shrinks bright regions. |
| Morphology | Opening | Applies erosion followed by dilation to remove small bright spots. |
| Morphology | Closing | Applies dilation followed by erosion to fill small dark gaps. |
| Segmentation and edges | Otsu thresholding | Calculates a threshold from the image intensity distribution. |
| Segmentation and edges | Floyd–Steinberg | Produces a black-and-white image by distributing quantization error to nearby pixels. |
| Segmentation and edges | Canny edges | Detects edges using Gaussian smoothing, Sobel gradients, non-maximum suppression, and hysteresis. |

## Code layout

| File or folder | Role |
| --- | --- |
| [main.py](main.py) | Tkinter interface, image loading, previews, and saving. |
| [studio_filters.py](studio_filters.py) | Filter groups, parameter settings, and how each operation connects to the GUI. |
| Filter modules | Individual implementations such as [grayscale.py](grayscale.py), [rgb_channels.py](rgb_channels.py), and [canny_edge_detection.py](canny_edge_detection.py). |
| [requirements.txt](requirements.txt) | Python dependencies for the application. |
| [assets/](assets/) | Screenshot used in this README. |

The app uses **Tkinter** for the interface, **NumPy** and **scikit-image** for image operations, **Pillow** to load and display images, and **Matplotlib** for the histogram.
