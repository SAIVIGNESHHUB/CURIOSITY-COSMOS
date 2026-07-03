import matplotlib.pyplot as plt

from src.morphology.lola_loader import LOLALoader
from src.morphology.terrain_features import TerrainFeatures

from src.morphology.slope_filter import create_slope_mask
from src.morphology.roughness_filter import create_roughness_mask

from src.morphology.safety_map import (
    create_safety_map,
    safety_statistics,
)

# -----------------------------------------
# Load DEM
# -----------------------------------------

DEM_PATH = r"data\lola\Haworth_final_adj_5mpp_surf.tif"

loader = LOLALoader(DEM_PATH)
loader.load()

dem = loader.get_array()

# -----------------------------------------
# Terrain Features
# -----------------------------------------

terrain = TerrainFeatures(dem)

slope = terrain.slope()
roughness = terrain.roughness()

# -----------------------------------------
# Individual Masks
# -----------------------------------------

slope_mask = create_slope_mask(slope, max_slope=10)

roughness_mask = create_roughness_mask(
    roughness,
    max_roughness=2.0,
)

# -----------------------------------------
# Combined Safety Map
# -----------------------------------------

safety = create_safety_map(
    slope_mask,
    roughness_mask,
)

stats = safety_statistics(safety)

print("\n========== Terrain Safety ==========\n")

for k, v in stats.items():
    print(f"{k:<15}: {v}")

print("\n====================================\n")

# -----------------------------------------
# Display
# -----------------------------------------

plt.figure(figsize=(8,8))

plt.imshow(safety, cmap="gray")

plt.title("Terrain Safety Map")

plt.colorbar()

plt.tight_layout()

plt.show()