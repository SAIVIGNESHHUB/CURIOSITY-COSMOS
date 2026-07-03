from src.feature_extraction.read_hdr import read_hdr


HDR_PATH = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band\C2\C11.bin.hdr"
)


metadata = read_hdr(HDR_PATH)

for key, value in metadata.items():
    print(f"{key}: {value}")