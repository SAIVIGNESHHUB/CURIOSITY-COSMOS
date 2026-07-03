import numpy as np


def create_safety_map(slope_mask, roughness_mask):
    """
    Combine slope and roughness masks.

    1 = Safe
    0 = Unsafe
    """

    return np.logical_and(slope_mask, roughness_mask).astype(np.uint8)


def safety_statistics(safety_map):
    """
    Compute safety statistics.
    """

    total = safety_map.size
    safe = np.sum(safety_map)
    unsafe = total - safe

    return {
        "safe_pixels": safe,
        "unsafe_pixels": unsafe,
        "safe_percent": (safe / total) * 100,
        "unsafe_percent": (unsafe / total) * 100,
    }