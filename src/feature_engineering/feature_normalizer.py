import numpy as np


def normalize(feature):

    feature = feature.astype(np.float32)

    valid = feature[np.isfinite(feature)]

    minimum = np.min(valid)

    maximum = np.max(valid)

    if maximum == minimum:

        return np.zeros_like(feature)

    return (feature - minimum) / (maximum - minimum)