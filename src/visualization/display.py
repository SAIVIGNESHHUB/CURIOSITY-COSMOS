"""
display.py

Display raster images.
"""

import matplotlib.pyplot as plt


def display(image, title="Raster", cmap="gray"):

    plt.figure(figsize=(8, 8))

    plt.imshow(image, cmap=cmap)

    plt.title(title)

    plt.colorbar()

    plt.tight_layout()

    plt.show()