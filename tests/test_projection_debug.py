import numpy as np

from src.registration.lola_metadata import load_lola_metadata

from src.registration.geometry_parser import find_xml_files

from src.registration.xml_metadata import parse_xml_metadata

from src.registration.coordinate_transform import build_latlon_grid

from src.registration.georegister import latlon_to_lola_xy


LOLA_FILE = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\lola\Haworth_final_adj_5mpp_ldec.tif"
)

ROOT = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
)

ROWS = 279415
COLS = 256

xml = None

for f in find_xml_files(ROOT):

    if "_d_sri_" in str(f) and "ncxl" in str(f):

        xml = f
        break

metadata = parse_xml_metadata(xml)

lat, lon = build_latlon_grid(
    metadata,
    (ROWS, COLS)
)

x, y = latlon_to_lola_xy(lat, lon)

lola = load_lola_metadata(LOLA_FILE)

print("\n========== DFSAR ==========\n")

print("Latitude")
print(lat.min(), lat.max())

print("\nLongitude")
print(lon.min(), lon.max())

print("\nProjected X")
print(np.nanmin(x), np.nanmax(x))

print("\nProjected Y")
print(np.nanmin(y), np.nanmax(y))

print("\n========== LOLA ==========\n")

print("Left   :", lola["bounds"].left)
print("Right  :", lola["bounds"].right)

print("Bottom :", lola["bounds"].bottom)
print("Top    :", lola["bounds"].top)

print("\n==========================\n")