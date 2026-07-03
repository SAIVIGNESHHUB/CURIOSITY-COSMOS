from src.registration.lola_metadata import (
    load_lola_metadata,
    print_metadata,
)

LOLA_FILE = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data\lola"
    r"\Haworth_final_adj_5mpp_ldec.tif"
)

metadata = load_lola_metadata(LOLA_FILE)

print_metadata(metadata)