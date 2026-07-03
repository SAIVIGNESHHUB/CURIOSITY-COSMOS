"""
lola_loader.py

Loads LOLA DEM (.tif) for terrain analysis.

Author : Bharat Antariksh Hackathon
Project: Lunar Ice Detection Framework
"""

import rasterio
import matplotlib.pyplot as plt
import numpy as np


class LOLALoader:
    """
    Load and inspect a LOLA DEM.
    """

    def __init__(self, dem_path):
        self.dem_path = dem_path
        self.dataset = None
        self.dem = None

    def load(self):
        """
        Load DEM from GeoTIFF.
        """
        self.dataset = rasterio.open(self.dem_path)
        self.dem = self.dataset.read(1)

        return {
            "array": self.dem,
            "transform": self.dataset.transform,
            "crs": self.dataset.crs,
            "width": self.dataset.width,
            "height": self.dataset.height,
            "bounds": self.dataset.bounds,
            "resolution": self.dataset.res,
        }

    def metadata(self):
        """
        Print DEM metadata.
        """
        if self.dataset is None:
            raise ValueError("Load DEM first.")

        print("========== LOLA DEM ==========")
        print("CRS          :", self.dataset.crs)
        print("Width        :", self.dataset.width)
        print("Height       :", self.dataset.height)
        print("Resolution   :", self.dataset.res)
        print("Bounds       :", self.dataset.bounds)
        print("Transform    :", self.dataset.transform)
        print("==============================")

    def show(self):
        """
        Display DEM.
        """
        if self.dem is None:
            raise ValueError("Load DEM first.")

        plt.figure(figsize=(8, 8))
        plt.imshow(self.dem, cmap="terrain")
        plt.colorbar(label="Elevation (m)")
        plt.title("LOLA Digital Elevation Model")
        plt.xlabel("Column")
        plt.ylabel("Row")
        plt.tight_layout()
        plt.show()

    def get_array(self):
        """
        Return DEM as NumPy array.
        """
        return self.dem


if __name__ == "__main__":

    DEM_PATH = r"data\lola\lola_dem.tif"

    loader = LOLALoader(DEM_PATH)

    info = loader.load()

    loader.metadata()

    loader.show()

    dem = loader.get_array()

    print("DEM Shape :", dem.shape)