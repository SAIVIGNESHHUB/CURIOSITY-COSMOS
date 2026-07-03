"""
feature_stack.py

Create a feature stack from selected features.
"""

import numpy as np


def build_feature_stack(features, feature_names):
    """
    Build a multi-channel feature stack.

    Parameters
    ----------
    features : dict
        Dictionary from feature_loader.py

    feature_names : list
        Features to include

    Returns
    -------
    numpy.ndarray
        Shape: (rows, cols, channels)
    """

    stack = []

    for name in feature_names:

        if name not in features:
            raise KeyError(f"{name} not found.")

        stack.append(features[name])

    return np.dstack(stack)