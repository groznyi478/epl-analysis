import numpy as np

from load_data import load_rows
from analysis import clean_rows

rows = clean_rows(load_rows())

values = np.array([int(r["FTHG"]) + int(r["FTAG"]) for r in rows])
print(values.shape)
print(values.mean(), values.max())

above_average = values[values > values.mean()]
print(len(above_average))


table = np.array([[int(r["FTHG"]), int(r["FTAG"]), int(r["FTHG"]) + int(r["FTAG"])] for r in rows])
print(table.shape)
print(table[:3, :2])