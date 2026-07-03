"""
roi_loader.py

Load ROIs from a CSV file.
"""

import csv

from src.roi.roi import ROI


def load_rois(csv_file):
    """
    Load ROI definitions from a CSV file.

    CSV Format
    ----------
    name,row_start,row_end,col_start,col_end
    """

    rois = []

    with open(csv_file, newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            roi = ROI(

                name=row["name"],

                row_start=int(row["row_start"]),

                row_end=int(row["row_end"]),

                col_start=int(row["col_start"]),

                col_end=int(row["col_end"])

            )

            rois.append(roi)

    return rois