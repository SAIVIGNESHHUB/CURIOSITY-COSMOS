from src.feature_extraction.feature_loader import load_features

from src.registration.lola_metadata import load_lola_metadata

from src.registration.geometry_parser import find_xml_files

from src.registration.xml_metadata import parse_xml_metadata

from src.registration.coordinate_transform import build_latlon_grid

from src.registration.georegister import (
    register_to_lola,
    registration_summary
)

FEATURE_FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18_Process"
    r"\L_Band"
)

LOLA_FILE = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\lola\Haworth_final_adj_5mpp_ldec.tif"
)

ROOT = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar\ch2_sar_ncls_20200906t211646562_d_fp_d18"
)

features = load_features(FEATURE_FOLDER)

image = features["C2_mDelmChi_cpr"]

metadata = load_lola_metadata(LOLA_FILE)

xml = None

for f in find_xml_files(ROOT):

    if "_d_sri_" in str(f) and "ncxl" in str(f):

        xml = f

        break

xml_meta = parse_xml_metadata(xml)

lat, lon = build_latlon_grid(

    xml_meta,

    image.shape

)

registered = register_to_lola(

    image,

    lat,

    lon,

    metadata

)

registration_summary(registered)