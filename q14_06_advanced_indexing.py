"""Q6. Advanced indexing."""

import numpy as np


np.random.seed(14)

matrix = np.random.randint(1, 101, size=(5, 5))

print("Original 5x5 Matrix:")
print(matrix)

print("\nDiagonal elements:")
print(np.diag(matrix))

print("\nElements greater than 50:")
print(matrix[matrix > 50])

matrix[matrix < 30] = 0

print("\nModified array after replacing elements less than 30 with 0:")
print(matrix)
