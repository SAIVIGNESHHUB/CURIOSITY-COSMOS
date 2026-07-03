"""
terrain_features.py

Extract terrain features from LOLA DEM.

Features:
- Slope
- Aspect
- Roughness
- Hillshade

Author : Bharat Antariksh Hackathon
"""

import numpy as np
import matplotlib.pyplot as plt


class TerrainFeatures:

    def __init__(self, dem):
        self.dem = dem.astype(np.float32)

    # -------------------------
    # Slope
    # -------------------------

    def slope(self):

        dx = np.gradient(self.dem, axis=1)
        dy = np.gradient(self.dem, axis=0)

        slope = np.degrees(
            np.arctan(
                np.sqrt(dx**2 + dy**2)
            )
        )

        return slope

    # -------------------------
    # Aspect
    # -------------------------

    def aspect(self):

        dx = np.gradient(self.dem, axis=1)
        dy = np.gradient(self.dem, axis=0)

        aspect = np.degrees(np.arctan2(-dx, dy))

        aspect = np.where(aspect < 0, aspect + 360, aspect)

        return aspect

    # -------------------------
    # Roughness
    # -------------------------

    def roughness(self):

        dx = np.gradient(self.dem, axis=1)
        dy = np.gradient(self.dem, axis=0)

        roughness = np.sqrt(dx**2 + dy**2)

        return roughness

    # -------------------------
    # Hillshade
    # -------------------------

    def hillshade(self,
                  azimuth=315,
                  altitude=45):

        dx = np.gradient(self.dem, axis=1)
        dy = np.gradient(self.dem, axis=0)

        slope = np.arctan(np.sqrt(dx**2 + dy**2))

        aspect = np.arctan2(-dx, dy)

        azimuth = np.radians(azimuth)
        altitude = np.radians(altitude)

        shaded = (
            np.sin(altitude) * np.cos(slope)
            +
            np.cos(altitude)
            * np.sin(slope)
            * np.cos(azimuth - aspect)
        )

        hillshade = 255 * (shaded + 1) / 2

        return hillshade

    # -------------------------
    # Visualization
    # -------------------------

    def show(self, image, title, cmap):

        plt.figure(figsize=(8, 8))

        plt.imshow(image, cmap=cmap)

        plt.title(title)

        plt.colorbar()

        plt.tight_layout()

        plt.show()