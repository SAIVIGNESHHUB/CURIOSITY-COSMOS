from src.registration.geometry_parser import find_xml_files
from src.registration.xml_metadata import parse_xml_metadata
from src.registration.coordinate_transform import (
    build_latlon_grid,
    coordinate_summary,
)

ROOT = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data\dfsar"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18"
)

ROWS = 279415
COLS = 256

xml_files = find_xml_files(ROOT)

# Use the L-band SRI geometry XML
geometry_xml = None

for xml in xml_files:

    if "_d_sri_" in str(xml) and "ncxl" in str(xml):

        geometry_xml = xml
        break

metadata = parse_xml_metadata(geometry_xml)

latitude, longitude = build_latlon_grid(
    metadata,
    (ROWS, COLS),
)

coordinate_summary(latitude, longitude)