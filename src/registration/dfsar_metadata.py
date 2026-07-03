"""
dfsar_metadata.py

Read DFSAR metadata for georegistration.
"""

from pathlib import Path

from src.feature_extraction.read_hdr import read_hdr


def load_dfsar_metadata(feature_folder):
    """
    Read metadata from the first available ENVI header.

    Parameters
    ----------
    feature_folder : str or Path

    Returns
    -------
    dict
    """

    feature_folder = Path(feature_folder)

    hdr_files = sorted(feature_folder.rglob("*.hdr"))

    if len(hdr_files) == 0:
        raise FileNotFoundError("No ENVI header files found.")

    hdr = read_hdr(hdr_files[0])

    metadata = {

        "hdr_file": str(hdr_files[0]),

        "samples": int(hdr["samples"]),

        "lines": int(hdr["lines"]),

        "bands": int(hdr.get("bands", 1)),

        "data_type": hdr.get("data type"),

        "interleave": hdr.get("interleave"),

        "byte_order": hdr.get("byte order"),

        "map_info": hdr.get("map info"),

        "coordinate_system": hdr.get("coordinate system string"),

        "projection_info": hdr.get("projection info"),

        "pixel_size": None,

        "incidence_angle": None,

        "orbit_direction": None,

    }

    # Try extracting pixel size if map info exists
    map_info = metadata["map_info"]

    if map_info is not None:

        try:

            if isinstance(map_info, str):
                values = map_info.split(",")

            else:
                values = map_info

            metadata["pixel_size"] = (
                float(values[5]),
                float(values[6])
            )

        except Exception:

            pass

    return metadata


def print_metadata(metadata):

    print("\n========== DFSAR Metadata ==========\n")

    print("Header File      :", metadata["hdr_file"])

    print("Lines            :", metadata["lines"])

    print("Samples          :", metadata["samples"])

    print("Bands            :", metadata["bands"])

    print("Data Type        :", metadata["data_type"])

    print("Interleave       :", metadata["interleave"])

    print("Byte Order       :", metadata["byte_order"])

    print("Pixel Size       :", metadata["pixel_size"])

    print("Coordinate Sys   :", metadata["coordinate_system"])

    print("Projection Info  :", metadata["projection_info"])

    print("\n====================================\n")