"""Q2. Basic statistical methods."""

import numpy as np


np.random.seed(14)

arr = np.random.randint(1, 51, size=20)

print("1D Array:")
print(arr)
print("\nMinimum value:", arr.min())
print("Index of minimum value:", arr.argmin())
print("Maximum value:", arr.max())
print("Index of maximum value:", arr.argmax())
print("Sum of all elements:", arr.sum())
print("Mean:", arr.mean())
print("Standard Deviation:", arr.std())
