import numpy as np


def create_roughness_mask(roughness, max_roughness=2.0):
    """
    Pixels with roughness <= threshold are considered safe.
    """
    return (roughness <= max_roughness).astype(np.uint8)


def filter_roughness(roughness, max_roughness=2.0):
    """
    Keep only safe roughness values.
    """
    mask = roughness <= max_roughness
    return np.where(mask, roughness, np.nan)


def roughness_statistics(filtered):
    """
    Statistics of filtered roughness.
    """
    valid = filtered[~np.isnan(filtered)]

    return {
        "min": np.min(valid),
        "max": np.max(valid),
        "mean": np.mean(valid),
        "median": np.median(valid),
        "std": np.std(valid),
    }