"""
normalize.py

Normalization utilities for raster visualization.
"""

import numpy as np


def min_max(image):
    """
    Normalize image to [0,1].
    """

    image = image.astype(np.float32)

    minimum = np.min(image)
    maximum = np.max(image)

    if maximum == minimum:
        return np.zeros_like(image)

    return (image - minimum) / (maximum - minimum)


def percentile(image, low=2, high=98):
    """
    Contrast stretch using percentiles.
    """

    p_low = np.percentile(image, low)
    p_high = np.percentile(image, high)

    image = np.clip(image, p_low, p_high)

    return (image - p_low) / (p_high - p_low)