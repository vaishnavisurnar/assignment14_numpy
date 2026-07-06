"""Q5. NumPy indexing in 1D and 2D arrays."""

import numpy as np


arr = np.array(
    [
        [10, 20, 30, 40],
        [50, 60, 70, 80],
        [90, 100, 110, 120],
    ]
)

first_row = arr[0, :]
last_column = arr[:, -1]
center_submatrix = arr[:2, 1:3]
even_numbers = arr[arr % 2 == 0]

print("Array:")
print(arr)
print("\nFirst row:")
print(first_row)
print("\nLast column:")
print(last_column)
print("\nCenter 2x2 submatrix:")
print(center_submatrix)
print("\nEven numbers using boolean indexing:")
print(even_numbers)
