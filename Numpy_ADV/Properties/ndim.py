# ndim- number of dimension
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
print(arr)
print(arr.ndim)

arr2 = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(arr2)
print(arr2.ndim)