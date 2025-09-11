import numpy as np
"""
np.concatenate((arr1, arr2), axis=0)
"""

arr1 = np.array([10,20,30,40])
arr2 = np.array([23,45,67,89])

new_arr = np.concatenate((arr1, arr2), axis=0)
print(new_arr)