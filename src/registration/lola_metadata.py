"""
lola_metadata.py

Read LOLA DEM metadata.
"""

import rasterio


def load_lola_metadata(tif_path):
    """
    Load metadata from a LOLA DEM GeoTIFF.
    """

    with rasterio.open(tif_path) as src:

        metadata = {
            "width": src.width,
            "height": src.height,
            "bands": src.count,
            "crs": src.crs,
            "transform": src.transform,
            "bounds": src.bounds,
            "resolution": src.res,
            "dtype": src.dtypes[0],
            "nodata": src.nodata,
        }

    return metadata


def print_metadata(metadata):

    print("\n========== LOLA Metadata ==========\n")

    print(f"Width       : {metadata['width']}")
    print(f"Height      : {metadata['height']}")
    print(f"Bands       : {metadata['bands']}")
    print(f"CRS         : {metadata['crs']}")
    print(f"Resolution  : {metadata['resolution']}")
    print(f"Transform   : {metadata['transform']}")
    print(f"Bounds      : {metadata['bounds']}")
    print(f"Data Type   : {metadata['dtype']}")
    print(f"NoData      : {metadata['nodata']}")

    print("\n===================================\n")