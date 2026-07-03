"""
roi_export.py

Export ROI statistics to CSV.
"""

import csv


def export_roi_statistics(results, output_csv):
    """
    Export ROI statistics.

    Parameters
    ----------
    results : list of dictionaries

    output_csv : str
    """

    if len(results) == 0:
        return

    with open(output_csv, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()

        writer.writerows(results)

    print(f"ROI statistics saved to {output_csv}")