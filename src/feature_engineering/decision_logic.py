"""
decision_logic.py

Rule-based potential ice detection.
"""

import numpy as np

from src.feature_engineering.thresholds import ICE_THRESHOLDS


def potential_ice_map(features):
    """
    Generate a binary potential ice map.

    Required Features
    -----------------
    C2_mDelmChi_cpr
    C2_mDelmChi_dop
    T3_H_A_ALPHA_entropy
    T3_H_A_ALPHA_mean_alpha
    T3_H_A_ALPHA_anisotropy
    """

    cpr = features["C2_mDelmChi_cpr"]

    dop = features["C2_mDelmChi_dop"]

    entropy = features["T3_H_A_ALPHA_entropy"]

    alpha = features["T3_H_A_ALPHA_mean_alpha"]

    anisotropy = features["T3_H_A_ALPHA_anisotropy"]

    mask = (

        (cpr >= ICE_THRESHOLDS["cpr_min"]) &

        (dop <= ICE_THRESHOLDS["dop_max"]) &

        (entropy >= ICE_THRESHOLDS["entropy_min"]) &

        (alpha >= ICE_THRESHOLDS["alpha_min"]) &

        (anisotropy >= ICE_THRESHOLDS["anisotropy_min"])

    )

    return mask.astype(np.uint8)