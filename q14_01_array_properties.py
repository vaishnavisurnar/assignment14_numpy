"""Q1. Array properties."""

import numpy as np


np.random.seed(14)

arr = np.random.randint(10, 101, size=(5, 6))

print("2D Array:")
print(arr)
print("\nShape of the array:", arr.shape)
print("Total number of elements:", arr.size)
print("Data type:", arr.dtype)
