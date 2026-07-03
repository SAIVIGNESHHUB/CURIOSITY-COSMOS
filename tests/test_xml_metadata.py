from src.registration.geometry_parser import find_xml_files
from src.registration.xml_metadata import (
    parse_all_metadata,
    print_summary
)

ROOT = r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"

xmls = find_xml_files(ROOT)

metadata = parse_all_metadata(xmls)

print_summary(metadata)

print("\nFirst XML Metadata\n")

for key, value in metadata[0].items():

    print(f"{key:30s}: {value}")