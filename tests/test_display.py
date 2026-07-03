from src.feature_extraction.read_bin import read_bin
from src.visualization.display import display
from src.visualization.normalize import percentile

BIN_PATH = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band\C2\C11.bin"
)

image = read_bin(BIN_PATH)

# Normalize for visualization
image = percentile(image)

display(image, title="C11 (Percentile Stretch)")