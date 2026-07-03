"""
Slope Filtering
---------------

Filters terrain based on slope threshold.

Used for:
- Landing site selection
- Rover path planning
- Terrain masking
"""

import numpy as np


def create_slope_mask(slope, max_slope=10):
    """
    Create a binary mask of safe terrain.

    Parameters
    ----------
    slope : ndarray
        Slope map in degrees.
    max_slope : float
        Maximum allowable slope.

    Returns
    -------
    ndarray
        Boolean mask (True = safe)
    """
    return slope <= max_slope


def filter_slope(slope, max_slope=10):
    """
    Mask steep terrain.

    Parameters
    ----------
    slope : ndarray
        Slope map.
    max_slope : float

    Returns
    -------
    ndarray
        Filtered slope map.
    """
    mask = create_slope_mask(slope, max_slope)
    return np.where(mask, slope, np.nan)


def slope_statistics(slope):
    """
    Compute slope statistics.
    """

    valid = slope[~np.isnan(slope)]

    return {
        "min": float(np.min(valid)),
        "max": float(np.max(valid)),
        "mean": float(np.mean(valid)),
        "median": float(np.median(valid)),
        "std": float(np.std(valid)),
    }