import matplotlib.pyplot as plt
import numpy as np


def show_image(
    image,
    title="Image",
    cmap="gray",
    percentile=(2, 98),
):
    """
    Display a raster using percentile stretch.
    """

    img = image.astype(np.float32)

    valid = img[np.isfinite(img)]

    low = np.percentile(valid, percentile[0])
    high = np.percentile(valid, percentile[1])

    img = np.clip(img, low, high)

    img = (img - low) / (high - low + 1e-8)

    plt.figure(figsize=(6, 10))

    plt.imshow(
        img,
        cmap=cmap,
        aspect="auto",
    )

    plt.title(title)

    plt.axis("off")

    plt.tight_layout()

    plt.show()


def save_image(
    image,
    output_path,
    title="Image",
    cmap="gray",
    percentile=(2, 98),
):
    """
    Save a raster after percentile stretch.
    """

    img = image.astype(np.float32)

    valid = img[np.isfinite(img)]

    low = np.percentile(valid, percentile[0])
    high = np.percentile(valid, percentile[1])

    img = np.clip(img, low, high)

    img = (img - low) / (high - low + 1e-8)

    plt.figure(figsize=(6, 10))

    plt.imshow(
        img,
        cmap=cmap,
        aspect="auto",
    )

    plt.title(title)

    plt.axis("off")

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()