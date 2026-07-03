"""
geometry_parser.py

Parse Chandrayaan-2 DFSAR geometry products and XML metadata.
"""

from pathlib import Path
import xml.etree.ElementTree as ET


def find_xml_files(root_folder):
    """
    Find all XML files.
    """

    root = Path(root_folder)

    return sorted(root.rglob("*.xml"))


def find_geometry_products(root_folder):
    """
    Locate GRI and SRI folders.
    """

    root = Path(root_folder)

    geometry = {}

    gri = root / "ch2_sar_ncls_20200906t211646562_d_fp_d18_Process" / "L_Band" / "GRI"
    sri = root / "ch2_sar_ncls_20200906t211646562_d_fp_d18_Process" / "L_Band" / "SRI"

    geometry["GRI"] = gri if gri.exists() else None
    geometry["SRI"] = sri if sri.exists() else None

    return geometry


def parse_xml(xml_file):
    """
    Parse a PDS4 XML file.
    """

    tree = ET.parse(xml_file)

    root = tree.getroot()

    info = {
        "file": str(xml_file),
        "root_tag": root.tag,
        "children": len(root)
    }

    return info


def geometry_summary(root_folder):
    """
    Print geometry summary.
    """

    print("\n========== DFSAR Geometry Parser ==========\n")

    xmls = find_xml_files(root_folder)

    print(f"XML Files : {len(xmls)}")

    for xml in xmls:
        print(xml.name)

    geometry = find_geometry_products(root_folder)

    print("\nGRI Folder :", geometry["GRI"])
    print("SRI Folder :", geometry["SRI"])

    if len(xmls):

        info = parse_xml(xmls[0])

        print("\nFirst XML")
        print("---------------------")

        for k, v in info.items():
            print(f"{k:12}: {v}")

    print("\n==========================================\n")