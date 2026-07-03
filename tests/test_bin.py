from src.feature_extraction.read_bin import read_bin
import numpy as np

BIN_PATH = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band\C2\C11.bin"
)

image = read_bin(BIN_PATH)

print("Shape :", image.shape)
print("Type :", image.dtype)

print("Minimum :", np.min(image))
print("Maximum :", np.max(image))
print("Mean :", np.mean(image))
print("Median :", np.median(image))
print("Std :", np.std(image))

print("NaN :", np.isnan(image).sum())
print("Inf :", np.isinf(image).sum())