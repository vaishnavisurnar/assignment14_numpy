"""Q3. Statistical methods on a 2D array."""

import numpy as np


np.random.seed(14)

matrix = np.random.randint(20, 81, size=(4, 5))

print("4x5 Matrix:")
print(matrix)
print("\nMinimum value:", matrix.min())
print("Maximum value:", matrix.max())
print("Sum of all elements:", matrix.sum())
print("Mean:", matrix.mean())
print("Standard Deviation:", matrix.std())
print("\nSum of each row:", matrix.sum(axis=1))
print("Sum of each column:", matrix.sum(axis=0))
