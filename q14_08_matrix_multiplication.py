"""Q8. Matrix multiplication."""

import numpy as np


A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
B = np.array([[9, 8, 7], [6, 5, 4], [3, 2, 1]])

element_wise = A * B
matrix_product = A @ B

print("Matrix A:")
print(A)
print("\nMatrix B:")
print(B)

# Element-wise multiplication multiplies values at matching positions.
print("\nElement-wise multiplication:")
print(element_wise)

# Matrix multiplication uses row-by-column dot products.
print("\nMatrix multiplication:")
print(matrix_product)
