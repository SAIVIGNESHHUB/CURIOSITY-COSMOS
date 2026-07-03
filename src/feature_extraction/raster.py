"""
raster.py

Raster object used throughout the Lunar Ice Detection Framework.
"""

import numpy as np


class Raster:
    """
    Represents a raster image together with its metadata.
    """

    def __init__(self, image, metadata):

        self.image = image
        self.metadata = metadata

        self.height = image.shape[0]
        self.width = image.shape[1]

        self.dtype = image.dtype

    @property
    def shape(self):
        return self.image.shape

    @property
    def size(self):
        return self.image.size

    def minimum(self):
        return float(np.min(self.image))

    def maximum(self):
        return float(np.max(self.image))

    def mean(self):
        return float(np.mean(self.image))

    def median(self):
        return float(np.median(self.image))

    def std(self):
        return float(np.std(self.image))

    def nan_count(self):
        return int(np.isnan(self.image).sum())

    def inf_count(self):
        return int(np.isinf(self.image).sum())

    def info(self):
        """
        Print raster information.
        """

        print("========== Raster Information ==========")
        print(f"Width       : {self.width}")
        print(f"Height      : {self.height}")
        print(f"Shape       : {self.shape}")
        print(f"Data Type   : {self.dtype}")
        print(f"Minimum     : {self.minimum()}")
        print(f"Maximum     : {self.maximum()}")
        print(f"Mean        : {self.mean()}")
        print(f"Median      : {self.median()}")
        print(f"Std         : {self.std()}")
        print(f"NaN Pixels  : {self.nan_count()}")
        print(f"Inf Pixels  : {self.inf_count()}")
        print("========================================")