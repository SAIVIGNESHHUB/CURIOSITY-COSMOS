import matplotlib.pyplot as plt

from src.morphology.lola_loader import LOLALoader
from src.morphology.terrain_features import TerrainFeatures
from src.morphology.slope_filter import (
    create_slope_mask,
    filter_slope,
    slope_statistics,
)

# ---------------------------------------------------
# LOLA DEM
# ---------------------------------------------------

DEM_PATH = r"data\lola\Haworth_final_adj_5mpp_surf.tif"

loader = LOLALoader(DEM_PATH)

loader.load()

dem = loader.get_array()

# ---------------------------------------------------
# Compute Terrain Features
# ---------------------------------------------------

terrain = TerrainFeatures(dem)

slope = terrain.slope()

# ---------------------------------------------------
# Apply Slope Filter
# ---------------------------------------------------

mask = create_slope_mask(slope, max_slope=10)

filtered = filter_slope(slope, max_slope=10)

stats = slope_statistics(filtered)

print("\n========== Slope Statistics ==========")

for key, value in stats.items():
    print(f"{key:<8}: {value:.3f}")

print("======================================\n")

# ---------------------------------------------------
# Safe Terrain Mask
# ---------------------------------------------------

plt.figure(figsize=(8, 8))

plt.imshow(mask, cmap="gray")

plt.title("Safe Terrain Mask (Slope ≤ 10°)")

plt.colorbar()

plt.tight_layout()

plt.show()

# ---------------------------------------------------
# Filtered Slope
# ---------------------------------------------------

plt.figure(figsize=(8, 8))

plt.imshow(filtered, cmap="terrain")

plt.title("Filtered Slope")

plt.colorbar()

plt.tight_layout()

plt.show()