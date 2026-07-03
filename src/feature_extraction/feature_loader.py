from pathlib import Path

from src.feature_extraction.read_bin import read_bin


def load_features(folder, required_features=None):
    """
    Load ENVI feature files.

    Parameters
    ----------
    folder : str or Path
        Root L_Band folder.

    required_features : list or None
        List of feature names to load.
        If None, all features are loaded.

    Returns
    -------
    dict
        Dictionary of loaded feature images.
    """

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    if required_features is not None:
        required_features = set(required_features)

    features = {}

    for bin_file in sorted(folder.rglob("*.bin")):

        hdr_file = Path(str(bin_file) + ".hdr")

        if not hdr_file.exists():
            continue

        try:

            relative_path = bin_file.relative_to(folder)

            parts = relative_path.parts

            if "L_Band" in parts:
                parts = parts[parts.index("L_Band") + 1:]

            folders = list(parts[:-1])
            folders.append(bin_file.stem)

            feature_name = "_".join(folders)

            # ----------------------------
            # Load only requested features
            # ----------------------------
            if (
                required_features is not None
                and feature_name not in required_features
            ):
                continue

            image = read_bin(bin_file)

            features[feature_name] = image

            print(f"Loaded : {feature_name}")

        except Exception as e:

            print(f"Skipped : {bin_file.name}")
            print(f"Reason  : {e}")

    return features


def load_ice_features(folder):
    """
    Load only the features required for
    ice detection.
    """

    required = [

        "C2_mDelmChi_cpr",

        "C2_mDelmChi_dop",

        "T3_H_A_ALPHA_entropy",

        "T3_H_A_ALPHA_mean_alpha",

        "T3_H_A_ALPHA_anisotropy",

    ]

    return load_features(folder, required)


def load_terrain_features(folder):
    """
    Load terrain-related polarimetric features.
    """

    required = [

        "T3_H_A_ALPHA_entropy",

        "T3_H_A_ALPHA_mean_alpha",

        "T3_H_A_ALPHA_anisotropy",

        "C3_Freeman_Durden_FD_even",

        "C3_Freeman_Durden_FD_odd",

        "C3_Freeman_Durden_FD_vol",

        "C3_Pauli_even",

        "C3_Pauli_odd",

        "C3_Pauli_volume",

    ]

    return load_features(folder, required)


def load_all_features(folder):
    """
    Backward-compatible wrapper.
    """

    return load_features(folder)