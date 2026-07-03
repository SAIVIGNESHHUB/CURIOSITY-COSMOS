from src.feature_extraction.feature_loader import load_features
from src.feature_engineering.decision_logic import potential_ice_map

FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar"
)

features = load_features(FOLDER)

ice_map = potential_ice_map(features)

print("Shape :", ice_map.shape)
print("Type :", ice_map.dtype)
print("Ice Pixels :", ice_map.sum())
print("Total Pixels :", ice_map.size)
print("Ice Percentage :", 100 * ice_map.sum() / ice_map.size)
