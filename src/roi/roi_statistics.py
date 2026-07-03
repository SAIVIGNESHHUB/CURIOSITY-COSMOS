"""
roi_statistics.py

Compute statistics for a Region of Interest.
"""

import numpy as np


def compute_roi_statistics(image, roi):
    """
    Compute statistics inside a ROI.
    """

    roi_image = roi.extract(image)

    valid = roi_image[np.isfinite(roi_image)]

    if valid.size == 0:
        return {}

    return {

        "pixels": int(valid.size),

        "minimum": float(np.min(valid)),

        "maximum": float(np.max(valid)),

        "mean": float(np.mean(valid)),

        "median": float(np.median(valid)),

        "std": float(np.std(valid)),

        "variance": float(np.var(valid))

    }