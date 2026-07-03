import matplotlib.pyplot as plt

from src.feature_extraction.feature_loader import load_features

from src.registration.dfsar_geometry import geometry_summary

from src.registration.lola_grid import (
    create_lola_grid,
    grid_summary,
)

from src.registration.align import (
    align_to_lola,
    alignment_summary,
)


FEATURE_FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band"
)


features = load_features(FEATURE_FOLDER)

geometry_summary(features)

shape = next(iter(features.values())).shape

grid = create_lola_grid(shape)

grid_summary(grid)

aligned = align_to_lola(features, grid)

alignment_summary(aligned)

sample = aligned["C2_mDelmChi_cpr"]

plt.figure(figsize=(8, 8))
plt.imshow(sample, cmap="gray")
plt.title("Aligned CPR")
plt.colorbar()
plt.tight_layout()
plt.show()