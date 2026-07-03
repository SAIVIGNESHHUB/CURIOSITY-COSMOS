"""
Read ENVI header metadata.
"""

import re


def load_envi_header(hdr_file):

    metadata = {}

    with open(hdr_file, "r") as f:
        text = f.read()

    def find(key):

        m = re.search(
            rf"{key}\s*=\s*(.+)",
            text,
            re.IGNORECASE,
        )

        if m:
            return m.group(1).strip()

        return None

    metadata["samples"] = int(find("samples"))
    metadata["lines"] = int(find("lines"))

    metadata["bands"] = int(find("bands"))

    metadata["interleave"] = find("interleave")

    metadata["datatype"] = find("data type")

    metadata["map_info"] = find("map info")

    metadata["coordinate_system"] = find(
        "coordinate system string"
    )

    return metadata


def summary(meta):

    print("\n========== ENVI ==========\n")

    for k, v in meta.items():

        print(f"{k:20s}: {v}")

    print("\n==========================\n")