import numpy as np
"""
np.delete(array, index, axis=None)
"""

arr = np.array([10,20,30,40,50,60,70,80,90,100])
print(arr)
new_arr = np.delete(arr, 3, axis=None) # axis=0
print(new_arr) 