import numpy as np


def compute_statistics(features):
    """
    Compute statistics for all loaded features.

    Parameters
    ----------
    features : dict
        Dictionary returned by feature_loader.py

    Returns
    -------
    dict
        Statistics for every feature.
    """

    statistics = {}

    for name, image in features.items():

        valid = image[np.isfinite(image)]

        if valid.size == 0:
            continue

        statistics[name] = {

            "shape": image.shape,

            "dtype": str(image.dtype),

            "minimum": float(np.min(valid)),

            "maximum": float(np.max(valid)),

            "mean": float(np.mean(valid)),

            "median": float(np.median(valid)),

            "std": float(np.std(valid)),

            "variance": float(np.var(valid)),

            "nan_pixels": int(np.isnan(image).sum()),

            "inf_pixels": int(np.isinf(image).sum())

        }

    return statistics