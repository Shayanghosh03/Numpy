import numpy as np
"""
vertically stack
horizontally stack

vstack() row wise
hstack() column wise
"""

arr1 = np.array([12,34,67,89,90])
arr2 = np.array([34,22,77,82,40])

print(np.vstack((arr1, arr2))) # vertically Stack
print(np.hstack((arr1, arr2))) # Horizontally Stack