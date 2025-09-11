import numpy as np
# Multi dimensional array use -> 1d
"""
.revel() -> views
.flatten() -> copy
"""

arr = np.array([[1,2,3],[4,5,6]])
print(arr)
print("After...")
print(arr.ravel())
print(arr.flatten())