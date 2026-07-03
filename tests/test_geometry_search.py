from pathlib import Path

from src.registration.geometry_parser import find_xml_files
from src.registration.xml_metadata import parse_xml_metadata


ROOT = r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"

KEYWORDS = [
    "lat",
    "lon",
    "coord",
    "projection",
    "map",
    "pixel",
    "tie",
    "east",
    "north",
    "geo",
    "cart",
    "orbit",
    "incidence",
    "look",
    "azimuth",
    "range",
    "spacing",
    "resolution"
]


xml_files = find_xml_files(ROOT)

print("\n========== GEOMETRY FIELD SEARCH ==========\n")

for xml in xml_files:

    metadata = parse_xml_metadata(xml)

    matches = []

    for key in metadata.keys():

        lower = key.lower()

        for word in KEYWORDS:

            if word in lower:
                matches.append(key)
                break

    if matches:

        print("=" * 70)
        print(Path(xml).name)

        for key in sorted(set(matches)):
            print(f"{key:35s} : {metadata[key]}")

print("\n===========================================\n")