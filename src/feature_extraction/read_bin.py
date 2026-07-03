"""
read_bin.py

Reads an ENVI binary (.bin) raster using its corresponding .hdr file.
"""

from pathlib import Path
import numpy as np

from src.feature_extraction.read_hdr import read_hdr


def read_bin(bin_path):
    """
    Read an ENVI binary (.bin) image.

    Parameters
    ----------
    bin_path : str or Path
        Path to the .bin file.

    Returns
    -------
    numpy.ndarray
        Image as a NumPy array.
    """

    bin_path = Path(bin_path)

    if not bin_path.exists():
        raise FileNotFoundError(f"BIN file not found: {bin_path}")

    # Find the corresponding HDR file
    hdr_path = Path(str(bin_path) + ".hdr")

    if not hdr_path.exists():
        raise FileNotFoundError(f"HDR file not found: {hdr_path}")

    # Read metadata
    metadata = read_hdr(hdr_path)

    dtype = np.dtype(metadata["dtype"])

    # Handle byte order
    if metadata["byte_order"] == 0:
        dtype = dtype.newbyteorder("<")   # Little Endian
    else:
        dtype = dtype.newbyteorder(">")   # Big Endian

    # Read binary file
    image = np.fromfile(bin_path, dtype=dtype)

    expected_size = (
        metadata["lines"]
        * metadata["samples"]
        * metadata["bands"]
    )

    if image.size != expected_size:
        raise ValueError(
            f"Unexpected image size.\n"
            f"Expected {expected_size} pixels\n"
            f"Found {image.size} pixels"
        )

    # Reshape according to ENVI interleave
    if metadata["interleave"] == "bsq":

        image = image.reshape(
            metadata["bands"],
            metadata["lines"],
            metadata["samples"]
        )

        if metadata["bands"] == 1:
            image = image[0]

    elif metadata["interleave"] == "bil":

        image = image.reshape(
            metadata["lines"],
            metadata["bands"],
            metadata["samples"]
        )

    elif metadata["interleave"] == "bip":

        image = image.reshape(
            metadata["lines"],
            metadata["samples"],
            metadata["bands"]
        )

    else:
        raise ValueError(
            f"Unsupported interleave: {metadata['interleave']}"
        )

    return image