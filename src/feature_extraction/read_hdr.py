from pathlib import Path
import numpy as np


# ENVI data type -> NumPy data type
ENVI_DTYPES = {
    1: np.uint8,
    2: np.int16,
    3: np.int32,
    4: np.float32,
    5: np.float64,
    12: np.uint16,
    13: np.uint32,
    14: np.int64,
    15: np.uint64,
}


def read_hdr(hdr_path):
    """
    Reads an ENVI .hdr file and returns its metadata.

    Parameters
    ----------
    hdr_path : str or Path
        Path to the ENVI header file.

    Returns
    -------
    dict
        Dictionary containing image metadata.
    """

    hdr_path = Path(hdr_path)

    if not hdr_path.exists():
        raise FileNotFoundError(f"HDR file not found: {hdr_path}")

    metadata = {}

    with open(hdr_path, "r") as file:

        for line in file:

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            key = key.strip().lower()
            value = value.strip()

            metadata[key] = value

    metadata["samples"] = int(metadata["samples"])
    metadata["lines"] = int(metadata["lines"])
    metadata["bands"] = int(metadata.get("bands", 1))

    datatype = int(metadata["data type"])

    if datatype not in ENVI_DTYPES:
        raise ValueError(f"Unsupported ENVI data type: {datatype}")

    metadata["dtype"] = ENVI_DTYPES[datatype]

    metadata["interleave"] = metadata.get("interleave", "bsq").lower()
    metadata["byte_order"] = int(metadata.get("byte order", 0))

    return metadata