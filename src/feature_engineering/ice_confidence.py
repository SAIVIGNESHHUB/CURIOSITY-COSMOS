"""
ice_confidence.py

Weighted ice confidence score.
"""

import numpy as np


def normalize(image):
    """
    Normalize an image to the range [0, 1].
    Handles NaN and Inf safely.
    """

    image = image.astype(np.float32)

    image = np.nan_to_num(
        image,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    )

    mn = np.min(image)
    mx = np.max(image)

    if (mx - mn) < 1e-8:
        return np.zeros_like(image, dtype=np.float32)

    image = (image - mn) / (mx - mn)

    return np.clip(image, 0.0, 1.0)


def compute_ice_confidence(features):
    """
    Compute weighted ice confidence map.
    """

    cpr = normalize(features["C2_mDelmChi_cpr"])
    dop = normalize(features["C2_mDelmChi_dop"])
    entropy = normalize(features["T3_H_A_ALPHA_entropy"])
    alpha = normalize(features["T3_H_A_ALPHA_mean_alpha"])
    anisotropy = normalize(features["T3_H_A_ALPHA_anisotropy"])

    confidence = (
        0.35 * cpr +
        0.20 * (1.0 - dop) +
        0.20 * entropy +
        0.15 * alpha +
        0.10 * anisotropy
    )

    confidence = np.nan_to_num(
        confidence,
        nan=0.0,
        posinf=1.0,
        neginf=0.0
    )

    confidence = np.clip(confidence, 0.0, 1.0)

    return confidence