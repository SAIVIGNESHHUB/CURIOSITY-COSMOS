import numpy as np
import matplotlib.pyplot as plt

from src.feature_extraction.feature_loader import load_ice_features
from src.feature_engineering.ice_confidence import compute_ice_confidence

# -----------------------------
# DFSAR Feature Folder
# -----------------------------
FEATURE_FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data\dfsar"
)

# -----------------------------
# Load only required features
# -----------------------------
features = load_ice_features(FEATURE_FOLDER)

# -----------------------------
# Individual Threshold Check
# -----------------------------
cpr = features["C2_mDelmChi_cpr"]
dop = features["C2_mDelmChi_dop"]
entropy = features["T3_H_A_ALPHA_entropy"]
alpha = features["T3_H_A_ALPHA_mean_alpha"]
anisotropy = features["T3_H_A_ALPHA_anisotropy"]

print("\n========== INDIVIDUAL THRESHOLD CHECK ==========\n")

print("CPR >= 1.0            :", np.sum(cpr >= 1.0))
print("DoP <= 0.5            :", np.sum(dop <= 0.5))
print("Entropy >= 0.5        :", np.sum(entropy >= 0.5))
print("Alpha >= 40           :", np.sum(alpha >= 40))
print("Anisotropy >= 0.5     :", np.sum(anisotropy >= 0.5))

print("\n===============================================\n")

# -----------------------------
# Weighted Ice Confidence
# -----------------------------
ice_confidence = compute_ice_confidence(features)

print("DFSAR Ice Confidence Shape :", ice_confidence.shape)

# -----------------------------
# Resize for terrain map
# -----------------------------
terrain_shape = (5960, 5960)

rows = min(terrain_shape[0], ice_confidence.shape[0])
cols = min(terrain_shape[1], ice_confidence.shape[1])

final_map = ice_confidence[:rows, :cols]

print("Terrain Shape :", terrain_shape)

# -----------------------------
# Statistics
# -----------------------------
print("\n========== ICE CONFIDENCE ==========\n")

print("Minimum :", np.min(final_map))
print("Maximum :", np.max(final_map))
print("Mean    :", np.mean(final_map))
print("Median  :", np.median(final_map))
print("Std Dev :", np.std(final_map))

print("\n====================================")

# -----------------------------
# Visualization
# -----------------------------
plt.figure(figsize=(12, 8))

plt.imshow(
    final_map,
    cmap="inferno",
    vmin=0,
    vmax=1
)

plt.colorbar(label="Ice Confidence")

plt.title("Weighted Ice Confidence Map")

plt.tight_layout()

plt.show()