from src.morphology.lola_loader import LOLALoader
from src.morphology.terrain_features import TerrainFeatures

DEM_PATH = r"data\lola\Haworth_final_adj_5mpp_surf.tif"

loader = LOLALoader(DEM_PATH)

loader.load()

dem = loader.get_array()

terrain = TerrainFeatures(dem)

slope = terrain.slope()
aspect = terrain.aspect()
roughness = terrain.roughness()
hillshade = terrain.hillshade()

print("Slope Shape :", slope.shape)
print("Aspect Shape :", aspect.shape)
print("Roughness Shape :", roughness.shape)
print("Hillshade Shape :", hillshade.shape)

terrain.show(slope, "Slope", "terrain")
terrain.show(aspect, "Aspect", "hsv")
terrain.show(roughness, "Terrain Roughness", "gray")
terrain.show(hillshade, "Hillshade", "gray")