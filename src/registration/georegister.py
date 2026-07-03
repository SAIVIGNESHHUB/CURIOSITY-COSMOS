"""
georegister.py

Register DFSAR products onto the LOLA DEM grid.
"""

import numpy as np
from pyproj import CRS
from pyproj import Transformer


# -------------------------------
# Moon Geographic CRS
# -------------------------------

MOON_GEOGRAPHIC = CRS.from_proj4(
    "+proj=longlat +R=1737400 +no_defs"
)


# -------------------------------
# LOLA Polar Stereographic CRS
# -------------------------------

MOON_POLAR = CRS.from_proj4(
    "+proj=stere "
    "+lat_0=-90 "
    "+lon_0=0 "
    "+k=1 "
    "+x_0=0 "
    "+y_0=0 "
    "+R=1737400 "
    "+units=m "
    "+no_defs"
)


transformer = Transformer.from_crs(
    MOON_GEOGRAPHIC,
    MOON_POLAR,
    always_xy=True
)


def latlon_to_lola_xy(latitude, longitude):
    """
    Convert latitude/longitude to LOLA map coordinates.
    """

    x, y = transformer.transform(longitude, latitude)

    return x, y


def xy_to_pixel(x, y, transform):
    """
    Convert projected coordinates to LOLA pixels.
    """

    a = transform.a
    c = transform.c

    e = transform.e
    f = transform.f

    col = ((x - c) / a).astype(np.int32)

    row = ((y - f) / e).astype(np.int32)

    return row, col


def register_to_lola(
    image,
    latitude,
    longitude,
    lola_metadata
):
    """
    Register one DFSAR image onto LOLA.
    """

    rows = lola_metadata["height"]
    cols = lola_metadata["width"]

    registered = np.full(
        (rows, cols),
        np.nan,
        dtype=np.float32
    )

    x, y = latlon_to_lola_xy(
        latitude,
        longitude
    )

    r, c = xy_to_pixel(
        x,
        y,
        lola_metadata["transform"]
    )

    valid = (

        (r >= 0) &
        (r < rows) &
        (c >= 0) &
        (c < cols)

    )

    registered[
        r[valid],
        c[valid]
    ] = image[valid]

    return registered


def register_feature_stack(
    features,
    latitude,
    longitude,
    lola_metadata
):
    """
    Register all DFSAR features.
    """

    output = {}

    for name, image in features.items():

        output[name] = register_to_lola(

            image,

            latitude,

            longitude,

            lola_metadata

        )

        print("Registered :", name)

    return output


def registration_summary(feature):

    valid = np.isfinite(feature)

    print("\n========== Registration ==========\n")

    print("Shape :", feature.shape)

    print("Valid Pixels :", valid.sum())

    print("Coverage (%) :", 100 * valid.mean())

    print("\n==================================\n")