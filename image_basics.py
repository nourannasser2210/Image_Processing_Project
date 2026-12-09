from skimage import io
import matplotlib.pyplot as plt

image = io.imread("cow.jpeg")
print(image.shape)
plt.imshow(image)
plt.show()