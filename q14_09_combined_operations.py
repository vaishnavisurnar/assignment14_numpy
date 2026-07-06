"""Q9. Combined properties, operations, and indexing."""

import numpy as np


np.random.seed(14)

matrix = np.random.randn(6, 6)

print("Original 6x6 Matrix:")
print(np.round(matrix, 3))
print("\nShape:", matrix.shape)
print("Size:", matrix.size)
print("Data type:", matrix.dtype)

max_index = np.unravel_index(np.argmax(matrix), matrix.shape)
min_index = np.unravel_index(np.argmin(matrix), matrix.shape)

print("\nIndex of maximum value:", max_index)
print("Maximum value:", matrix[max_index])
print("Index of minimum value:", min_index)
print("Minimum value:", matrix[min_index])

top_left = matrix[:3, :3]
print("\nTop-left 3x3 submatrix:")
print(np.round(top_left, 3))

matrix[matrix < 0] = np.abs(matrix[matrix < 0])

print("\nModified matrix after replacing negative numbers with absolute values:")
print(np.round(matrix, 3))
print("\nMean of modified matrix:", matrix.mean())
