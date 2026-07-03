from src.registration.dfsar_metadata import (
    load_dfsar_metadata,
    print_metadata,
)

FEATURE_FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band"
)

metadata = load_dfsar_metadata(FEATURE_FOLDER)

print_metadata(metadata)