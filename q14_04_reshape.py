"""Q4. Reshape arrays."""

import numpy as np


arr = np.arange(1, 25)

reshape_4x6 = arr.reshape(4, 6)
reshape_3x8 = arr.reshape(3, 8)
reshape_2x3x4 = arr.reshape(2, 3, 4)

print("Original 1D Array:")
print(arr)
print("Shape:", arr.shape)

print("\nReshaped into 4x6:")
print(reshape_4x6)
print("Shape:", reshape_4x6.shape)

print("\nReshaped into 3x8:")
print(reshape_3x8)
print("Shape:", reshape_3x8.shape)

print("\nReshaped into 2x3x4:")
print(reshape_2x3x4)
print("Shape:", reshape_2x3x4.shape)
