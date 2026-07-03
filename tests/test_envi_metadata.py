from src.registration.envi_metadata import (
    load_envi_header,
    summary,
)

HDR = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection"
    r"\data\dfsar"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band\SRI\HH.hdr"
)

meta = load_envi_header(HDR)

summary(meta)