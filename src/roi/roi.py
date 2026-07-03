"""
roi.py

Region of Interest (ROI) object.
"""


class ROI:

    def __init__(self, name, row_start, row_end, col_start, col_end):

        self.name = name

        self.row_start = row_start
        self.row_end = row_end

        self.col_start = col_start
        self.col_end = col_end

    @property
    def height(self):

        return self.row_end - self.row_start

    @property
    def width(self):

        return self.col_end - self.col_start

    def extract(self, image):

        return image[
            self.row_start:self.row_end,
            self.col_start:self.col_end
        ]

    def info(self):

        print("========== ROI ==========")
        print(f"Name   : {self.name}")
        print(f"Rows   : {self.row_start} -> {self.row_end}")
        print(f"Cols   : {self.col_start} -> {self.col_end}")
        print(f"Height : {self.height}")
        print(f"Width  : {self.width}")
        print("=========================")