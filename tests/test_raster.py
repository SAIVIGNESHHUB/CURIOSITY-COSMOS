from src.feature_extraction.read_hdr import read_hdr
from src.feature_extraction.read_bin import read_bin
from src.feature_extraction.raster import Raster

BIN_PATH = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band\C2\C11.bin"
)

HDR_PATH = BIN_PATH + ".hdr"

metadata = read_hdr(HDR_PATH)
image = read_bin(BIN_PATH)

raster = Raster(image, metadata)

raster.info()