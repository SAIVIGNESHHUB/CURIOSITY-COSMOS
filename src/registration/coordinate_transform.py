"""
coordinate_transform.py

Generate DFSAR latitude/longitude grids from XML geometry.
"""

import numpy as np


def interpolate_corners(ul, ur, ll, lr, rows, cols):
    """
    Bilinear interpolation using the four image corners.

    Parameters
    ----------
    ul, ur, ll, lr : float
        Corner values.
    rows, cols : int

    Returns
    -------
    ndarray
    """

    top = np.linspace(ul, ur, cols, dtype=np.float64)
    bottom = np.linspace(ll, lr, cols, dtype=np.float64)

    grid = np.empty((rows, cols), dtype=np.float64)

    for r in range(rows):

        t = r / (rows - 1)

        grid[r] = (1.0 - t) * top + t * bottom

    return grid


def build_latlon_grid(metadata, image_shape):
    """
    Build latitude and longitude grids.

    Parameters
    ----------
    metadata : dict
        Parsed XML metadata.
    image_shape : tuple
        (rows, cols)

    Returns
    -------
    latitude_grid
    longitude_grid
    """

    rows, cols = image_shape

    latitude = interpolate_corners(
        float(metadata["upper_left_latitude"]),
        float(metadata["upper_right_latitude"]),
        float(metadata["lower_left_latitude"]),
        float(metadata["lower_right_latitude"]),
        rows,
        cols,
    )

    longitude = interpolate_corners(
        float(metadata["upper_left_longitude"]),
        float(metadata["upper_right_longitude"]),
        float(metadata["lower_left_longitude"]),
        float(metadata["lower_right_longitude"]),
        rows,
        cols,
    )

    return latitude, longitude


def coordinate_summary(latitude, longitude):

    print("\n========== DFSAR Coordinate Grid ==========\n")

    print("Shape :", latitude.shape)

    print()

    print("Latitude")
    print("Minimum :", latitude.min())
    print("Maximum :", latitude.max())

    print()

    print("Longitude")
    print("Minimum :", longitude.min())
    print("Maximum :", longitude.max())

    print("\n===========================================\n")