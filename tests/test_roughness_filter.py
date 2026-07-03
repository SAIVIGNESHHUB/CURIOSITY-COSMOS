import matplotlib.pyplot as plt

from src.morphology.lola_loader import LOLALoader
from src.morphology.terrain_features import TerrainFeatures
from src.morphology.roughness_filter import (
    create_roughness_mask,
    filter_roughness,
    roughness_statistics,
)

# ---------------------------------------------------
# Load DEM
# ---------------------------------------------------

DEM_PATH = r"data\lola\Haworth_final_adj_5mpp_surf.tif"

loader = LOLALoader(DEM_PATH)
loader.load()

dem = loader.get_array()

# ---------------------------------------------------
# Compute Terrain Features
# ---------------------------------------------------

terrain = TerrainFeatures(dem)

roughness = terrain.roughness()

# ---------------------------------------------------
# Apply Roughness Filter
# ---------------------------------------------------

mask = create_roughness_mask(roughness, max_roughness=2.0)

filtered = filter_roughness(roughness, max_roughness=2.0)

stats = roughness_statistics(filtered)

print("\n========== Roughness Statistics ==========")

for key, value in stats.items():
    print(f"{key:<8}: {value:.3f}")

print("==========================================\n")

# ---------------------------------------------------
# Safe Terrain Mask
# ---------------------------------------------------

plt.figure(figsize=(8, 8))

plt.imshow(mask, cmap="gray")

plt.title("Safe Terrain Mask (Roughness ≤ 2 m)")

plt.colorbar()

plt.tight_layout()

plt.show()

# ---------------------------------------------------
# Filtered Roughness
# ---------------------------------------------------

plt.figure(figsize=(8, 8))

plt.imshow(filtered, cmap="terrain")

plt.title("Filtered Roughness")

plt.colorbar()

plt.tight_layout()

plt.show()